# Jewelry box probing replay

This case covers an A350 session that measured a wooden blank and two irregular openings
mounted at B0. It separates observed results, agent decisions, and hardware acceptance.

- Run `npm run test:mcp` for the CAM link, perimeter and recovery regressions. The two
  faceted pocket fixtures are rounded, translated approximations derived from the measured
  tip-centre contours. The traced path tests exercise the production crawler with a fake
  probe. They do not certify physical accuracy or cycle time.
- Use `skill-evals.json` for an offline forward test. Give a fresh respondent only its
  prompt and listed evidence available at that moment. Require a chronological plan or a
  report with closure evidence. Grade against the withheld assertions. A future
  result can grade a decision and cannot inform the earlier plan.
- Use `python docs/skills-evals/jewelry-box-probing/replay.py verify PATH` to verify a private
  evidence bundle, and `... replay.py render PATH CASE_ID` to assemble a replay packet.
  The packet references the original photo files and includes the exact selected operator
  turns. Give the respondent only its prompt and declared input attachments. Job snapshots
  include terminal results and incident event excerpts.
- `baseline.json` records observed outcomes and timed hardware acceptance criteria.
  The performance and adaptive four-direction behaviour in
  [#343](https://github.com/tyeth/Luban/issues/343) remain hardware or implementation checks. Check a saved two-trace device job with
  `... replay.py timing JOB.json --transport wifi` or `--transport usb`. The command exits
  nonzero if either lap is open, the head is unparked, or a time target is missed. The
  recorded Wi-Fi baseline passes closure and deliberately fails timing.

## Private evidence archive

The repository tracks the encrypted `private-evidence.zip.gpg` archive in this directory.
It contains the original photos, operator prompts, survey frames, full terminal results and
measurement exports. The passphrase is held separately and is required to replay the
original evidence. The public fixtures use redacted prompts, normalised geometry and outcome
summaries.

After obtaining the passphrase privately, run these commands from the repository root with
GnuPG available. The decrypted files stay under the ignored `local/` directory.

```powershell
New-Item -ItemType Directory -Force local | Out-Null
gpg --output local/jewelry-box-probing-evidence.zip --decrypt docs/skills-evals/jewelry-box-probing/private-evidence.zip.gpg
Expand-Archive local/jewelry-box-probing-evidence.zip local/jewelry-box-probing-evidence
python docs/skills-evals/jewelry-box-probing/replay.py verify local/jewelry-box-probing-evidence
```

Enter the passphrase in GnuPG's prompt. The replay runs offline and requires no machine
connection.
