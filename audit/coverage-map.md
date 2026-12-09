# AeroSec Lab — Framework Coverage Map

**Build:** AS-29.33 · generated 2026-12-09. Derived from the file's own tags vs each framework's canonical structure (`tools/coverage-extract.js` -> `tools/coverage-map-build.py`); SME-verified.

## Scored frameworks

| Framework | Scored at | Coverage | C / P / G |
|---|---|---|---|
| SPARTA (space adversary TTPs) | 9 tactics | **56%** | 5 / 0 / 4 |
| MITRE ATT&CK Enterprise | 14 tactics | **57%** | 8 / 0 / 6 |
| MITRE ATT&CK for ICS | 12 tactics | **17%** | 2 / 0 / 10 |
| NIST CSF 2.0 (explicit tags + posture) | 6 functions | **83%** | 4 / 2 / 0 |
| NIST SP 800-53 Rev 5 | 20 control families | **68%** | 13 / 1 / 6 |
| IEC 62443-3-3 | 7 foundational requirements | **29%** | 2 / 0 / 5 |

## Per-framework dimensions

### SPARTA (space adversary TTPs) — 56%
- ✅ **ST0001 Reconnaissance** — 10 techniques: REC-0001, REC-0001.02, REC-0001.03, REC-0001.06, REC-0002, REC-0002.02, REC-0003, REC-0003.02, REC-0003.04, REC-0008.03
- ❌ **ST0002 Resource Development** — low value for a defensive lab (adversary infrastructure)
- ✅ **ST0003 Initial Access** — 3 techniques: IA-0007, IA-0007.02, IA-0008.01
- ✅ **ST0004 Execution** — 9 techniques: EX-0001.01, EX-0003, EX-0009.01, EX-0009.02, EX-0011, EX-0012.09, EX-0014.04, EX-0015, EX-0016
- ❌ **ST0005 Persistence**
- ❌ **ST0006 Defense Evasion**
- ❌ **ST0007 Lateral Movement** — SPARTA Lateral Movement is spacecraft-internal (hosted-payload compromise, bus-segment traversal, crosslink hopping per LM-0001); the lab does not exercise on-orbit bus hopping. The ground-side IT→OT pivot it does teach is ATT&CK Lateral Movement, scored there — not a SPARTA LM fit. Honest gap.
- ✅ **ST0008 Exfiltration** — 1 techniques: EXF-0010
- ✅ **ST0009 Impact** — 3 techniques: IMP-0003, IMP-0004, IMP-0005

### MITRE ATT&CK Enterprise — 57%
- ✅ **Reconnaissance** — T1589.001, T1594
- ✅ **Resource Development** — T1588.006
- ✅ **Initial Access** — T1078, T1133, T1190
- ✅ **Execution** — T1072
- ❌ **Persistence** — not exercised — challenges stop at access/impact
- ❌ **Privilege Escalation** — not exercised as its own objective
- ❌ **Defense Evasion** — not exercised as its own objective (do not claim it from T1078/T1133 multi-tactic listings)
- ✅ **Credential Access** — T1110.003, T1552.001
- ✅ **Discovery** — T1083
- ✅ **Lateral Movement** — T1021
- ❌ **Collection** — link/telemetry collection is taught but modeled under SPARTA REC-0003, not ATT&CK Enterprise Collection
- ❌ **Command and Control** — no C2-channel exercise
- ❌ **Exfiltration** — credential/data theft is taught (security-005/006) as the access objective, not as a distinct ATT&CK exfil channel
- ✅ **Impact** — T1485

### MITRE ATT&CK for ICS — 17%
- ❌ **Initial Access** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Execution** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Persistence** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Privilege Escalation** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Evasion** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Discovery** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Lateral Movement** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Collection** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Command and Control** — one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge
- ❌ **Inhibit Response Function** — candidate for a future safety-instrumented-system / interlock-defeat drill
- ✅ **Impair Process Control** — T1692.001
- ✅ **Impact** — T0879

### NIST CSF 2.0 (explicit tags + posture) — 83%
- 🟡 **Govern** — risk-based tiering / control selection (controls-003) — anchored to CSF GV.RM (Risk Management Strategy); limited
- ✅ **Identify** — assessment/analysis postures (33 challenges)
- ✅ **Protect** — engineering/defense postures (31 challenges)
- ✅ **Detect** — det-001 (IoB) + det-002 (telemetry anomaly) explicitly tagged DE.AE/DE.CM (6 challenges)
- ✅ **Respond** — response/forensics postures + tabletop-010 (RS.AN/RS.MI) (19 challenges)
- 🟡 **Recover** — tabletop-010 Impact & Recovery explicitly tags RC.RP / CP-10 (3 challenge); one exercise so far

### NIST SP 800-53 Rev 5 — 68%
- ✅ **AC Access Control**
- ❌ **AT Awareness & Training** — organizational/programmatic family — typically out of scope for a technical lab
- ✅ **AU Audit & Accountability**
- 🟡 **CA Assessment, Authorization & Monitoring** — mixed: CA-2/5/6 are programmatic, but CA-7 Continuous Monitoring and CA-8 Penetration Testing are technical and overlap the detection posture - a genuine technical gap, not out of scope
- ✅ **CM Configuration Management**
- ✅ **CP Contingency Planning**
- ✅ **IA Identification & Authentication**
- ✅ **IR Incident Response**
- ✅ **MA Maintenance**
- ❌ **MP Media Protection** — predominantly physical/handling (MP-2/3/4/7); only MP-6 sanitization has a technical edge - reasonably out of scope for a browser lab
- ✅ **PE Physical & Environmental**
- ❌ **PL Planning** — organizational/programmatic family — typically out of scope for a technical lab
- ❌ **PM Program Management** — organizational/programmatic family — typically out of scope for a technical lab
- ❌ **PS Personnel Security** — organizational/programmatic family — typically out of scope for a technical lab
- ❌ **PT PII Processing & Transparency** — organizational/programmatic family — typically out of scope for a technical lab
- ✅ **RA Risk Assessment**
- ✅ **SA System & Services Acquisition**
- ✅ **SC System & Communications Protection**
- ✅ **SI System & Information Integrity**
- ✅ **SR Supply Chain Risk Mgmt**

### IEC 62443-3-3 — 29%
- ❌ **FR1 Identification & Authentication Control**
- ✅ **FR2 Use Control** — via SR 2.1
- ❌ **FR3 System Integrity**
- ❌ **FR4 Data Confidentiality**
- ✅ **FR5 Restricted Data Flow** — via SR 5.1
- ❌ **FR6 Timely Response to Events**
- ❌ **FR7 Resource Availability**

## Reference frameworks (breadth tags, not gap-scored)
- **CCSDS (space comms/security stack)** (18): CCSDS 130.0-G-4, CCSDS 131.0-B, CCSDS 131.0-B-3, CCSDS 131.0-B-3., CCSDS 131.0-B-5, CCSDS 131.0-B-5., CCSDS 132.0-B, CCSDS 132.0-B-3, CCSDS 132.0-B-3., CCSDS 133.0-B, CCSDS 133.0-B-2, CCSDS 232.0-B, CCSDS 232.0-B-4, CCSDS 232.1-B, CCSDS 350.0-G, CCSDS 355.0-B, CCSDS 401.0-B, CCSDS 508.0-B-1
- **Aviation DO/ED suite** (10): DO-208, DO-229, DO-260B, DO-316, DO-326A, DO-355, DO-356A, ED-129, ED-202A, ED-203A
- **FIPS / crypto** (11): FIPS 112, FIPS 140-3, FIPS 180-4, FIPS 198-1, FIPS 199, FIPS 200, FIPS-112, FIPS-140-3, FIPS-198-1, FIPS-199, FIPS-200
- **NIST 800-53 controls cited** (32): AC-2, AC-3, AC-4, AU-6, AU-8, AU-9, CM-3, CP-10, CP-2, CP-9, IA-2, IA-3, IA-5, IR-4, IR-5, MA-2, PE-20, PE-3, RA-5, SA-11, SA-15, SC-12, SC-13, SC-28, SC-40, SC-7, SC-8, SI-2, SI-3, SI-4, SI-7, SR-2
- **CWE (exploitation challenges)** (8): CWE-121, CWE-190, CWE-208, CWE-22, CWE-457, CWE-521, CWE-526, CWE-787

## Method & caveats
- Coverage % weights covered 1.0, partial 0.5; gap = canonical dimension with no tag.
- MITRE ATT&CK (Enterprise + ICS) is scored from self-declaring `.attack` tags in the app, each SME-verified against live attack.mitre.org (v18). Only genuine fits are tagged — no aspirational mappings.
- ATT&CK for ICS is tagged only for the lab’s one terrestrial ground-station OT asset (ot-001, a Modbus antenna PLC); spacecraft-bus effects are SPARTA territory and excluded from ICS.
- SPARTA Lateral Movement is an honest **gap**, not a partial: SPARTA LM is spacecraft-internal (hosted payload / bus-segment / crosslink) and the lab does not exercise on-orbit bus hopping. The ground-side IT→OT pivot it does teach is scored under ATT&CK Lateral Movement (Enterprise T1021).
- NIST CSF uses explicit CSF-function tags (DE./RS./RC./GV./ID./PR.) where present, falling back to the `posture` heuristic.
- 800-53 at family level; CA partial (CA-7/CA-8 technical); MP a reasonable browser-lab exclusion.
- Canonical structures SME-verified against SPARTA / MITRE / NIST / ISA primary sources.
- Regenerate: `node tools/coverage-extract.js aerosec-lab.html > /tmp/c.json && python3 tools/coverage-map-build.py /tmp/c.json audit/coverage-map.json && python3 tools/coverage-map-md.py audit/coverage-map.json audit/coverage-map.md`
