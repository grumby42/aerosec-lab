#!/usr/bin/env python3
# Renders audit/coverage-map.md from the coverage JSON so the human-readable
# mirror never drifts from the scored data. Usage: coverage-map-md.py <json> <out.md>
import json,sys
d=json.load(open(sys.argv[1]))
ICON={'covered':'✅','partial':'\U0001f7e1','gap':'❌'}
L=[]
L.append('# AeroSec Lab — Framework Coverage Map\n')
gen=d.get('generated','').split('T')[0]
L.append(f"**Build:** {d['build']} · generated {gen}. Derived from the file's own tags vs each framework's canonical structure (`tools/coverage-extract.js` -> `tools/coverage-map-build.py`); SME-verified.\n")
L.append('## Scored frameworks\n')
L.append('| Framework | Scored at | Coverage | C / P / G |')
L.append('|---|---|---|---|')
for f in d['frameworks']:
    s=f['score']
    L.append(f"| {f['label']} | {f['denom']} | **{f['pct']}%** | {s['covered']} / {s['partial']} / {s['gap']} |")
L.append('\n## Per-framework dimensions\n')
for f in d['frameworks']:
    L.append(f"### {f['label']} — {f['pct']}%")
    for r in f['rows']:
        note=f" — {r['note']}" if r.get('note') else ''
        L.append(f"- {ICON[r['status']]} **{r['dim']}**{note}")
    L.append('')
L.append('## Reference frameworks (breadth tags, not gap-scored)')
for name,ids in d['reference'].items():
    L.append(f"- **{name}** ({len(ids)}): "+', '.join(ids))
L.append('')
L.append('## Method & caveats')
L.append('- Coverage % weights covered 1.0, partial 0.5; gap = canonical dimension with no tag.')
L.append('- MITRE ATT&CK (Enterprise + ICS) is scored from self-declaring `.attack` tags in the app, each SME-verified against live attack.mitre.org (v18). Only genuine fits are tagged — no aspirational mappings.')
L.append('- ATT&CK for ICS is tagged only for the lab’s one terrestrial ground-station OT asset (ot-001, a Modbus antenna PLC); spacecraft-bus effects are SPARTA territory and excluded from ICS.')
L.append('- SPARTA Lateral Movement is an honest **gap**, not a partial: SPARTA LM is spacecraft-internal (hosted payload / bus-segment / crosslink) and the lab does not exercise on-orbit bus hopping. The ground-side IT→OT pivot it does teach is scored under ATT&CK Lateral Movement (Enterprise T1021).')
L.append('- NIST CSF uses explicit CSF-function tags (DE./RS./RC./GV./ID./PR.) where present, falling back to the `posture` heuristic.')
L.append('- 800-53 at family level; CA partial (CA-7/CA-8 technical); MP a reasonable browser-lab exclusion.')
L.append('- Canonical structures SME-verified against SPARTA / MITRE / NIST / ISA primary sources.')
L.append('- Regenerate: `node tools/coverage-extract.js aerosec-lab.html > /tmp/c.json && python3 tools/coverage-map-build.py /tmp/c.json audit/coverage-map.json && python3 tools/coverage-map-md.py audit/coverage-map.json audit/coverage-map.md`')
open(sys.argv[2],'w').write('\n'.join(L)+'\n')
print(f"wrote {sys.argv[2]} ({d['build']})")
