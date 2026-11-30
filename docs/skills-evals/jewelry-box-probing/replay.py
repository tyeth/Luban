from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify(root: Path) -> dict:
    manifest = load(root / "manifest.json")
    for name, digest in manifest["sha256"].items():
        path = root / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Missing or changed evidence: {name}")
    prompts = {prompt["index"]: prompt for prompt in load(root / "operator-prompts.json")}
    for case in manifest["cases"].values():
        if any(index not in prompts for index in case["prompts"]):
            raise ValueError(f"Unknown operator prompt in {case}")
        if any(path not in manifest["sha256"] for path in case["inputs"]):
            raise ValueError(f"Unverified input in {case}")
    return manifest


def render(root: Path, case_id: str, manifest: dict) -> dict:
    case = manifest["cases"][case_id]
    prompts = {prompt["index"]: prompt for prompt in load(root / "operator-prompts.json")}
    return {
        "case_id": case_id,
        "mode": "offline; do not call any live machine tool",
        "operator_turns": [
            {
                "text": prompts[index]["text"],
                "images": [str(root / path) for path in prompts[index]["images"]],
            }
            for index in case["prompts"]
        ],
        "evidence_files": [str(root / path) for path in case["inputs"]],
    }


def timing(snapshot: Path, transport: str) -> dict:
    """Grade recorded device time and closure. A fixture can fail this on purpose."""
    limits = load(Path(__file__).with_name("baseline.json"))["acceptance"]["perimeters"]
    job = load(snapshot)["job"]
    operations = job["result"]["ops"]
    if len(operations) != 2 or any(operation["kind"] != "trace" for operation in operations):
        raise ValueError("Timing acceptance requires exactly two perimeter traces")
    traces = []
    for operation in operations:
        result = operation["result"]
        seconds = result["timing"]["totalMs"] / 1000
        closed = result["trace"]["closed"] and result["trace"]["ending"]["kind"] == "closed"
        parked = result["endState"]["parked"]
        traces.append({
            "id": operation["id"],
            "seconds": seconds,
            "closed": closed,
            "parked": parked,
            "within_target": seconds <= limits["targetPerOpeningSeconds"],
        })
    total = (job["endedAt"] - job["startedAt"]) / 1000
    limit = limits["targetUsbTotalSeconds" if transport == "usb" else "acceptableWifiTotalSeconds"]
    within_target = total <= limit
    return {
        "transport": transport,
        "total_seconds": total,
        "total_limit_seconds": limit,
        "per_opening_limit_seconds": limits["targetPerOpeningSeconds"],
        "traces": traces,
        "passed": job["state"] == "completed" and within_target
        and all(trace["closed"] and trace["parked"] and trace["within_target"] for trace in traces),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify or render a private jewelry-box replay")
    parser.add_argument("action", choices=["verify", "render", "timing"])
    parser.add_argument("input", type=Path, help="Private bundle directory or job snapshot for timing")
    parser.add_argument("case_id", nargs="?")
    parser.add_argument("--transport", choices=["usb", "wifi"])
    args = parser.parse_args()
    if args.action == "timing":
        if not args.transport:
            parser.error("timing requires an explicit --transport")
        result = timing(args.input, args.transport)
        print(json.dumps(result, indent=2))
        raise SystemExit(0 if result["passed"] else 1)
    if args.action == "render" and not args.case_id:
        parser.error("render requires a case ID")
    root = args.input.resolve()
    manifest = verify(root)
    if args.action == "render":
        print(json.dumps(render(root, args.case_id, manifest), indent=2))
    else:
        print(f"Verified {len(manifest['sha256'])} evidence files and {len(manifest['cases'])} replay cases.")


if __name__ == "__main__":
    main()
