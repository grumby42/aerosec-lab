# AeroSec Lab — Defensibility Audit

Version-controlled, claim-by-claim verification audit of the app file, for ongoing tracking.
Everything here is **generated from the app's own data**, not hand-written judgments.

## Files
- `defensibility-matrix.csv` — one row per extractable claim (open in Excel/Sheets).
- `defensibility-matrix.json` — same data with summary totals (`byStatus`, `byType`).
- Generator: `../tools/defensibility-extract.js`.

## Regenerate (do this each build so the diff tracks over time)
```
node tools/defensibility-extract.js aerosec-lab.html > audit/defensibility-matrix.json
```
Then regenerate the CSV from that JSON (see the project's defensibility notes), and commit — the
git diff of this folder is the audit trail.

## Status snapshot — build AS-29.31
| Status | Count | Meaning / how to defend |
|---|---|---|
| executable | 83 | engine round-trips under `tools/playtest.js` (machine-proven) |
| primary-source | 308 | citation carries a URL you can open |
| tool-ref | 111 | hands-on entry links a real tool |
| framework-named | 193 | names a real framework/control (paired reference row carries the URL) |
| narrative | 118 | brief/debrief prose; defensible to the extent of the challenge's cited frameworks |
| partial | 48 | has a URL but not independently re-fetched this pass |
| uncited | 2 | no source URL on file |
| reference | 10 | offline/quiz challenge (not auto-graded) |

Total 873 claims across 93 challenges / 17 tracks.

## Verification method (why this is trustworthy)
Status comes from signals already in the file plus the harness: SPARTA `status`, hands-on
`fact_check_status`, presence of a citation URL, and the executable tier proven by `playtest.js`.
The page/CSV make no independent judgment of their own. Content tagged `SME-reviewed` in the
provenance column was independently fact-checked against primary sources in this session's build
reviews.

## Remediation log
- **AS-29.31** — worked down the Asserted/Uncited set: 14 of 16 uncited references given verified
  primary-source URLs; DO-229 scope corrected; CM0034 name drift fixed (official "Monitor Critical
  Telemetry Points"); 13 SPARTA rows upgraded partial→verified (IDs confirmed in build reviews).
  Result: uncited 16→2, partial 61→48, primary-source 281→308.

## Known residual (honest)
- **2 uncited**, left without a URL rather than given a fabricated one:
  - Bar-Itzhack, "New Method for Extracting the Quaternion from a Rotation Matrix" (JGCD, 2000) —
    real and well-known, but no stable free URL confirmed this pass. (DOI likely 10.2514/2.4654; verify before citing.)
  - Angelina Tsuboi, "Fly Catcher" ADS-B security research (2023) — not confirmable to a stable primary URL this pass.
- **48 partial** — almost all hands-on citations that already carry working URLs; they are defensible
  by opening the link, just not individually re-fetched this pass. Re-fetching to confirm each (and
  flipping to verified) is an optional further pass. Also includes SPARTA `CM0033`/`EXF-0010`, whose
  URLs are present but whose exact names were not re-confirmed (SPARTA pages were not fetchable this pass).
