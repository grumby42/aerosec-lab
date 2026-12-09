// Extracts framework-coverage signals from the app file (companion to defensibility-extract.js).
// Emits, per framework, the elements the lab actually tags, for diffing against canonical dimension lists.
const fs=require('fs');
const path=process.argv[2]||'aerosec-lab.html';
const h=fs.readFileSync(path,'utf8');
const js=(h.match(/<script[^>]*>([\s\S]*?)<\/script>/)||[])[1];
globalThis.SEL={signal:[],cls:'',triage:[],cms:[]};
globalThis.document={readyState:'complete',getElementById:()=>null,createElement:()=>({style:{},textContent:'',id:''}),addEventListener:()=>{},body:{appendChild:()=>{}},querySelector:()=>null,querySelectorAll:()=>[]};
globalThis.window={addEventListener:()=>{},innerWidth:1200};globalThis.navigator={userAgent:'node'};globalThis.localStorage={getItem:()=>null,setItem:()=>{}};globalThis.location={href:'',hash:''};globalThis.indexedDB={open:()=>({addEventListener:()=>{}})};globalThis.requestAnimationFrame=()=>0;globalThis.setTimeout=()=>0;globalThis.matchMedia=()=>({matches:false,addEventListener:()=>{}});console.error=()=>{};
new Function(js+`;globalThis.__X={CATALOG,TRACKS,SPARTA:typeof SPARTA_TAGS!=='undefined'?SPARTA_TAGS:{},COMPLIANCE:typeof COMPLIANCE!=='undefined'?COMPLIANCE:{},BUILD:typeof BUILD_ID!=='undefined'?BUILD_ID:'?'};`)();
const {CATALOG,TRACKS,SPARTA,COMPLIANCE,BUILD}=globalThis.__X;
const U=a=>[...new Set(a)].sort();
const reall=p=>U((h.match(p)||[]));

// SPARTA tactics -> techniques; ATT&CK Enterprise/ICS tactics from .attack tags
const spTac={}; const spTech=new Set(); const spCM=new Set();
const entTac={}; const icsTac={};  // tactic name -> Set of technique ids
for(const id in SPARTA){const s=SPARTA[id];
  (s.techniques||[]).forEach(t=>{spTech.add(t.id);const k=t.tactic_id||'?';(spTac[k]=spTac[k]||new Set()).add(t.id);});
  (s.countermeasures||[]).forEach(c=>spCM.add(c.id));
  if(s.attack){
    (s.attack.enterprise||[]).forEach(t=>{(entTac[t.tactic]=entTac[t.tactic]||new Set()).add(t.id);});
    (s.attack.ics||[]).forEach(t=>{(icsTac[t.tactic]=icsTac[t.tactic]||new Set()).add(t.id);});
  }}
const sparta={tactics:Object.fromEntries(Object.entries(spTac).map(([k,v])=>[k,[...v].sort()])),techniques:[...spTech].sort(),countermeasures:[...spCM].sort()};
const tacMap=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,[...v].sort()]));
const attackEnt={tactics:tacMap(entTac)};
const attackIcs={tactics:tacMap(icsTac)};

// NIST 800-53 control IDs + families (from any text)
const fams=new Set(['AC','AT','AU','CA','CM','CP','IA','IR','MA','MP','PE','PL','PM','PS','PT','RA','SA','SC','SI','SR']);
const ctrls=U((h.match(/\b[A-Z]{2}-\d{1,2}(?:\(\d+\))?\b/g)||[]).filter(c=>fams.has(c.split('-')[0])));
const famHit=U(ctrls.map(c=>c.split('-')[0]));

// posture distribution (CSF heuristic fallback)
const pos={}; for(const id in COMPLIANCE){const p=COMPLIANCE[id].posture||'(none)';pos[p]=(pos[p]||0)+1;}
// explicit CSF 2.0 function tags from COMPLIANCE frameworks (preferred over posture heuristic)
const csfExp={};
for(const id in COMPLIANCE){(COMPLIANCE[id].frameworks||[]).forEach(f=>{const t=((f.id||'')+' '+(f.name||'')).toUpperCase();
  if(/DETECT|DE\.AE|DE\.CM/.test(t))csfExp.Detect=(csfExp.Detect||0)+1;
  if(/RESPOND|RS\./.test(t))csfExp.Respond=(csfExp.Respond||0)+1;
  if(/RECOVER|RC\./.test(t))csfExp.Recover=(csfExp.Recover||0)+1;
  if(/GOVERN|GV\./.test(t))csfExp.Govern=(csfExp.Govern||0)+1;
  if(/IDENTIFY|ID\.RA|ID\.AM/.test(t))csfExp.Identify=(csfExp.Identify||0)+1;
  if(/PROTECT|PR\./.test(t))csfExp.Protect=(csfExp.Protect||0)+1;
});}

const out={
  build:BUILD, generated:new Date().toISOString(),
  tracks:TRACKS.map(t=>({id:t.id,name:t.name,count:CATALOG.filter(c=>c.track===t.id).length})),
  sparta,
  nist80053:{controls:ctrls, families:famHit},
  attack:reall(/\bT\d{4}(?:\.\d{3})?\b/g),
  attackEnt, attackIcs,
  iec62443:reall(/\bSR \d\.\d{1,2}\b/g).concat(/zones?[- ]and[- ]conduits?/i.test(h)?['zones-and-conduits']:[]),
  cwe:reall(/\bCWE-\d+\b/g),
  ccsds:reall(/CCSDS \d{3}\.\d[A-Za-z0-9.\-]*/g),
  doed:reall(/\b(?:DO|ED)-\d{3}[A-Z]?\b/g),
  fips:reall(/\bFIPS[- ]?\d{3}[-\d]*\b/g),
  csfPosture:pos, csfExplicit:csfExp,
};
process.stdout.write(JSON.stringify(out,null,0));
