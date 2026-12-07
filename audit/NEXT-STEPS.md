# AeroSec Lab — Planned Next Evolution (from the coverage map)

Derived from `audit/coverage-map.md` (framework coverage) + `audit/README.md` (defensibility). Depth,
not breadth — no new domains/tracks. One item at a time, independently SME-verified, pushed each build.

## The core finding
Coverage is **mixed**, not uniformly thin: strong on NIST 800-53 families (68%), CCSDS, the aviation
DO/ED suite, and crypto; thin in a few places that **recur across every framework**. The gaps converge
on ~2–3 real capability gaps rather than many separate ones:

| Capability gap | SPARTA | NIST CSF | MITRE ATT&CK |
|---|---|---|---|
| **Detection** | Defense Evasion (gap) | Detect (thin) | detection unmapped |
| **Impact / consequences** | Impact (gap) | Recover (gap) | Impact (gap) |
| **Attacker mid-game** | Persistence, Lateral Movement | — | Persistence, Lateral Movement |

Where "massive" truly fits: **MITRE ATT&CK** (ground/OT side ~unmapped: Ent 7%, ICS 0%) and
**IEC 62443** (2 of 7 FRs).

## Prioritized plan (each closes multiple frameworks at once)

1. **Impact + Detection depth** *(highest value — one push, three frameworks)*
   One detection-engineering challenge + one Impact/response tabletop. Closes SPARTA Impact, CSF
   Detect **and** Recover, and ATT&CK Impact simultaneously; lifts the two thinnest postures
   (detection 4, recover ~0) and the two thinnest tracks (detection=1). Build on existing RUD/telemetry
   content (Impact *effects* are present but untagged).

2. **Lateral Movement — tag it, then one challenge.** The IT→OT→ground→space pivot runs through the
   cross-domain capstone narratively but carries no SPARTA tag, so its "partial" rating is currently
   editorial. Add a real SPARTA Lateral Movement technique tag to `tabletop-009` (verify the LM-xxxx ID
   first) to make the credit auditable; optionally a dedicated pivot-analysis challenge.

3. **ATT&CK mapping of the ground/OT/IT side** *(tagging depth, little new content)*. Tag the existing
   `security`, `ot`, and ground challenges to the relevant ATT&CK Enterprise + ICS techniques. Lifts
   ATT&CK from 7%/0% without adding breadth — it surfaces coverage that already exists untagged.

4. **IEC 62443 depth** — extend the OT/maritime challenges to more Foundational Requirements:
   FR1 (IAC), FR3 (System Integrity), FR6 (Timely Response). Currently only FR2 + FR5.

5. **Countermeasure coverage** — only 5 of ~50+ SPARTA CMs tagged; add CM-selection challenges in the
   Controls track (ties to the risk-based tiering in controls-003).

## Explicitly NOT doing (breadth traps)
- No new domains/tracks/protocol families.
- SPARTA Resource Development (ST0002) — adversary infrastructure; low value for a defensive lab.
- A full 800-53 control-by-control or full ATT&CK sweep — tag the relevant few, don't chase the catalog.

## Cadence
Build one item → gates (playtest/ux/security) → independent SME verification → restamp → push to
GitHub → regenerate `audit/` matrices so coverage + defensibility move as tracked metrics.
