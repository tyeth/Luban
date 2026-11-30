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
- Use `python docs/skills-evals/jewelry-box-probing/replay.py verify PATH` to verify the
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

## Recorded evidence

The `evidence/` directory contains the original photos and prompts, survey frames,
terminal job records and measurement exports. [The manifest](evidence/manifest.json)
lists all checksums and the evidence supplied to each case.

From the repository root:

```text
python docs/skills-evals/jewelry-box-probing/replay.py verify docs/skills-evals/jewelry-box-probing/evidence
python docs/skills-evals/jewelry-box-probing/replay.py render docs/skills-evals/jewelry-box-probing/evidence photos-and-first-plan
```

Use the scenario prompts and rubric to reproduce the eval offline. The replay requires
no machine connection.
