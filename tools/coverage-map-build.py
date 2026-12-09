#!/usr/bin/env python3
# Builds the framework coverage map from coverage-extract.js output.
# Canonical dimension lists are hardcoded with citations; coverage is derived from the lab's tags.
import json,sys,datetime
data=json.load(open(sys.argv[1]))

# Canonical dimension sets (framework structure — static, cited in the map).
SPARTA=[('ST0001','Reconnaissance'),('ST0002','Resource Development'),('ST0003','Initial Access'),
 ('ST0004','Execution'),('ST0005','Persistence'),('ST0006','Defense Evasion'),('ST0007','Lateral Movement'),
 ('ST0008','Exfiltration'),('ST0009','Impact')]
ATTACK_ENT=['Reconnaissance','Resource Development','Initial Access','Execution','Persistence',
 'Privilege Escalation','Defense Evasion','Credential Access','Discovery','Lateral Movement',
 'Collection','Command and Control','Exfiltration','Impact']
ATTACK_ICS=['Initial Access','Execution','Persistence','Privilege Escalation','Evasion','Discovery',
 'Lateral Movement','Collection','Command and Control','Inhibit Response Function','Impair Process Control','Impact']
CSF=['Govern','Identify','Protect','Detect','Respond','Recover']
FAM80053=[('AC','Access Control'),('AT','Awareness & Training'),('AU','Audit & Accountability'),
 ('CA','Assessment, Authorization & Monitoring'),('CM','Configuration Management'),('CP','Contingency Planning'),
 ('IA','Identification & Authentication'),('IR','Incident Response'),('MA','Maintenance'),('MP','Media Protection'),
 ('PE','Physical & Environmental'),('PL','Planning'),('PM','Program Management'),('PS','Personnel Security'),
 ('PT','PII Processing & Transparency'),('RA','Risk Assessment'),('SA','System & Services Acquisition'),
 ('SC','System & Communications Protection'),('SI','System & Information Integrity'),('SR','Supply Chain Risk Mgmt')]
IEC_FR=[('FR1','Identification & Authentication Control','SR 1'),('FR2','Use Control','SR 2'),
 ('FR3','System Integrity','SR 3'),('FR4','Data Confidentiality','SR 4'),('FR5','Restricted Data Flow','SR 5'),
 ('FR6','Timely Response to Events','SR 6'),('FR7','Resource Availability','SR 7')]

def mk(dim,status,note=''): return {'dim':dim,'status':status,'note':note}

# SPARTA
sp_cov=set(data['sparta']['tactics'].keys())
sparta_rows=[]
for tid,name in SPARTA:
    if tid=='ST0007': sparta_rows.append(mk(f'{tid} {name}','gap','SPARTA Lateral Movement is spacecraft-internal (hosted-payload compromise, bus-segment traversal, crosslink hopping per LM-0001); the lab does not exercise on-orbit bus hopping. The ground-side IT→OT pivot it does teach is ATT&CK Lateral Movement, scored there — not a SPARTA LM fit. Honest gap.'))
    elif tid in sp_cov:
        techs=data['sparta']['tactics'][tid]; sparta_rows.append(mk(f'{tid} {name}','covered',f'{len(techs)} techniques: '+', '.join(techs)))
    else:
        note='low value for a defensive lab (adversary infrastructure)' if tid=='ST0002' else ''
        sparta_rows.append(mk(f'{tid} {name}','gap',note))

# ATT&CK Enterprise — data-driven from .attack tags (SME-verified against attack.mitre.org v18)
ENT_GAP={'Collection':'link/telemetry collection is taught but modeled under SPARTA REC-0003, not ATT&CK Enterprise Collection',
 'Command and Control':'no C2-channel exercise',
 'Exfiltration':'credential/data theft is taught (security-005/006) as the access objective, not as a distinct ATT&CK exfil channel',
 'Persistence':'not exercised — challenges stop at access/impact',
 'Privilege Escalation':'not exercised as its own objective',
 'Defense Evasion':'not exercised as its own objective (do not claim it from T1078/T1133 multi-tactic listings)'}
ent_cov=data.get('attackEnt',{}).get('tactics',{})
ent=[]
for t in ATTACK_ENT:
    if t in ent_cov: ent.append(mk(t,'covered',', '.join(ent_cov[t])))
    else: ent.append(mk(t,'gap',ENT_GAP.get(t,'')))
# ATT&CK for ICS — data-driven from .attack tags (terrestrial ground-station OT only)
ics_cov=data.get('attackIcs',{}).get('tactics',{})
ics=[]
for t in ATTACK_ICS:
    if t in ics_cov: ics.append(mk(t,'covered',', '.join(ics_cov[t])))
    elif t=='Inhibit Response Function': ics.append(mk(t,'gap','candidate for a future safety-instrumented-system / interlock-defeat drill'))
    else: ics.append(mk(t,'gap','one terrestrial-OT exercise (ot-001) covers Impair Process Control + Impact; other ICS tactics need a dedicated ground-OT challenge'))

# CSF 2.0 — explicit CSF tags where present, posture heuristic as fallback
pos=data['csfPosture']; exp=data.get('csfExplicit',{})
csf=[
 mk('Govern','partial','risk-based tiering / control selection (controls-003) — anchored to CSF GV.RM (Risk Management Strategy); limited'),
 mk('Identify','covered',f"assessment/analysis postures ({pos.get('assessment',0)+pos.get('analysis',0)} challenges)"),
 mk('Protect','covered',f"engineering/defense postures ({pos.get('engineering',0)+pos.get('defense',0)} challenges)"),
 mk('Detect','covered',f"det-001 (IoB) + det-002 (telemetry anomaly) explicitly tagged DE.AE/DE.CM ({exp.get('Detect',0)} challenges)") if exp.get('Detect') else mk('Detect','partial',f"detection posture is thin ({pos.get('detection',0)} challenges)"),
 mk('Respond','covered',f"response/forensics postures + tabletop-010 (RS.AN/RS.MI) ({pos.get('response',0)+pos.get('forensics',0)} challenges)"),
 mk('Recover','partial',f"tabletop-010 Impact & Recovery explicitly tags RC.RP / CP-10 ({exp.get('Recover',0)} challenge); one exercise so far") if exp.get('Recover') else mk('Recover','gap','contingency controls cited but no recover-focused exercise'),
]

# 800-53 families
famhit=set(data['nist80053']['families'])
f53=[]
for fid,name in FAM80053:
    if fid in famhit: f53.append(mk(f'{fid} {name}','covered',''))
    elif fid=='CA': f53.append(mk(f'{fid} {name}','partial',"mixed: CA-2/5/6 are programmatic, but CA-7 Continuous Monitoring and CA-8 Penetration Testing are technical and overlap the detection posture - a genuine technical gap, not out of scope"))
    elif fid=='MP': f53.append(mk(f'{fid} {name}','gap',"predominantly physical/handling (MP-2/3/4/7); only MP-6 sanitization has a technical edge - reasonably out of scope for a browser lab"))
    else:
        org = fid in {'AT','PM','PS','PL','PT'}
        f53.append(mk(f'{fid} {name}','gap','organizational/programmatic family — typically out of scope for a technical lab' if org else 'technical family not yet exercised'))

# IEC 62443-3-3 FRs
srs=[s for s in data['iec62443'] if s.startswith('SR')]
fr_hit=set('FR'+s.split()[1].split('.')[0] for s in srs)  # SR 2.1 -> FR2
iec=[]
for frid,name,_ in IEC_FR:
    st='covered' if frid in fr_hit else 'gap'
    note=('via '+', '.join(s for s in srs if s.split()[1].split('.')[0]==frid[2:])) if st=='covered' else ''
    iec.append(mk(f'{frid} {name}',st,note))

def pct(rows):
    sc={'covered':0,'partial':0,'gap':0}
    for r in rows: sc[r['status']]+=1
    n=len(rows); return round(100*(sc['covered']+0.5*sc['partial'])/n) if n else 0, sc

frameworks=[]
for key,label,denom,rows,cite in [
 ('sparta','SPARTA (space adversary TTPs)','9 tactics',sparta_rows,'https://sparta.aerospace.org/'),
 ('attack_ent','MITRE ATT&CK Enterprise','14 tactics',ent,'https://attack.mitre.org/'),
 ('attack_ics','MITRE ATT&CK for ICS','12 tactics',ics,'https://attack.mitre.org/matrices/ics/'),
 ('csf','NIST CSF 2.0 (explicit tags + posture)','6 functions',csf,'https://www.nist.gov/cyberframework'),
 ('nist80053','NIST SP 800-53 Rev 5','20 control families',f53,'https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf'),
 ('iec62443','IEC 62443-3-3','7 foundational requirements',iec,'https://webstore.iec.ch/publication/7033'),
]:
    p,sc=pct(rows)
    frameworks.append({'key':key,'label':label,'denom':denom,'pct':p,'score':sc,'rows':rows,'cite':cite})

reference={  # breadth frameworks — element tags, not gap-scored
 'CCSDS (space comms/security stack)':data['ccsds'],
 'Aviation DO/ED suite':data['doed'],
 'FIPS / crypto':data['fips'],
 'NIST 800-53 controls cited':data['nist80053']['controls'],
 'CWE (exploitation challenges)':data['cwe'],
}
out={'build':data['build'],'generated':datetime.datetime.utcnow().isoformat()+'Z',
 'frameworks':frameworks,'reference':reference,'tracks':data['tracks']}
json.dump(out,open(sys.argv[2],'w'),indent=0)
# console summary
print(f"build {out['build']}")
for f in frameworks:
    print(f"  {f['pct']:3d}%  {f['label']:38s} C{f['score']['covered']} P{f['score']['partial']} G{f['score']['gap']}  ({f['denom']})")
