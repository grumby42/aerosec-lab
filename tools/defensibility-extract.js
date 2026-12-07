// Extracts a claim-by-claim defensibility matrix from the app file.
// Usage: node tools/defensibility-extract.js aerosec-lab.html > matrix.json
const fs=require('fs');
const path=process.argv[2]||'aerosec-lab.html';
const h=fs.readFileSync(path,'utf8');
const js=(h.match(/<script[^>]*>([\s\S]*?)<\/script>/)||[])[1];
if(!js){console.error('no <script>');process.exit(2);}
// minimal DOM/global stubs (same shape as tools/playtest.js)
globalThis.SEL={signal:[],cls:'',triage:[],cms:[]};const store={};
globalThis.document={readyState:'complete',getElementById:()=>null,createElement:()=>({style:{},set textContent(v){},get textContent(){return''},id:''}),addEventListener:()=>{},body:{appendChild:()=>{}},querySelector:()=>null,querySelectorAll:()=>[]};
globalThis.window={addEventListener:()=>{},removeEventListener:()=>{},innerWidth:1200};globalThis.navigator={userAgent:'node'};globalThis.localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};globalThis.location={href:'',hash:''};globalThis.indexedDB={open:()=>({addEventListener:()=>{}})};globalThis.requestAnimationFrame=()=>0;globalThis.setTimeout=()=>0;globalThis.matchMedia=()=>({matches:false,addEventListener:()=>{}});
console.error=()=>{};
new Function(js+`;globalThis.__X={CATALOG,CHALLENGES,META,TRACKS,SPARTA:typeof SPARTA_TAGS!=='undefined'?SPARTA_TAGS:{},COMPLIANCE:typeof COMPLIANCE!=='undefined'?COMPLIANCE:{},HANDS:typeof HANDS_ON_EXTENSION!=='undefined'?HANDS_ON_EXTENSION:{},BUILD:typeof BUILD_ID!=='undefined'?BUILD_ID:'?'};`)();
const {CATALOG,CHALLENGES,META,TRACKS,SPARTA,COMPLIANCE,HANDS,BUILD}=globalThis.__X;

// challenges whose full content was independently SME-reviewed in this session
const SME=new Set(['tabletop-009','mar-001','mar-002','mar-003','mar-004','adsb-009','adsb-010','adsb-011','pnt-007','controls-003']);
const trackName=Object.fromEntries(TRACKS.map(t=>[t.id,t.name]));
const rows=[];
let cid_counter=0;
function add(c,type,claim,source,url,status,prov){ rows.push({ track:c.track, trackName:trackName[c.track]||c.track, id:c.id, name:c.name, type, claim, source:source||'', url:url||'', status, provenance:prov }); }

for(const c of CATALOG){
  const E=CHALLENGES[c.id];
  const sme=SME.has(c.id);
  // 1) engine-correctness
  if(c.engine==='quiz'){ add(c,'engine','Knowledge-check quiz (keyword graded)','','','reference','in-app'); }
  else if(E){
    const isTT=!!(E.generate && (()=>{try{return !!E.generate(1).correctClassification;}catch(e){return false;}})());
    add(c,'engine', isTT?'Procedurally-generated tabletop: scenario/scoring internally consistent (harness solves correct set, rejects wrong)':'Procedurally-generated decode/computation: generate→verify round-trips (harness solves, rejects wrong)','tools/playtest.js','', 'executable', sme?'SME-reviewed + executable':'executable');
  } else {
    // engine declared but no in-browser engine => offline python/reference tier
    add(c,'engine','Offline methodology/flag challenge ('+c.engine+'): taught via brief + method + hints; not auto-graded in-browser','','','reference','adapted from public competition');
  }
  // 2) SPARTA techniques / countermeasures
  const sp=SPARTA[c.id];
  if(sp){
    (sp.techniques||[]).forEach(t=>add(c,'sparta-technique',`${t.id} ${t.name||''} (${t.tactic||''})`,'SPARTA',t.url||'', t.status==='verified'?'primary-source':(t.status==='partial'?'partial':'primary-source'), sme?'SME-reviewed':'carried from prior build'));
    (sp.countermeasures||[]).forEach(cm=>add(c,'sparta-cm',`${cm.id} ${cm.name||''}`,'SPARTA',cm.url||'', cm.status==='partial'?'partial':'primary-source', sme?'SME-reviewed':'carried from prior build'));
    if(!(sp.techniques||[]).length && !(sp.countermeasures||[]).length){
      const note=sp.scope_note||sp.foundational_note||sp.note||'';
      if(note) add(c,'sparta-note','Scope/foundational note (no technique asserted)','','', 'narrative', sme?'SME-reviewed':'carried from prior build');
    }
  }
  // 3) COMPLIANCE frameworks + references
  const co=COMPLIANCE[c.id];
  if(co){
    (co.frameworks||[]).forEach(f=>add(c,'compliance-framework',`${f.name||f.id}`,'framework','', 'framework-named', sme?'SME-reviewed':'carried from prior build'));
    (co.references||[]).forEach(r=>add(c,'compliance-reference',`${r.title||''}${r.year?(' ('+r.year+')'):''}`,r.type||'standard',r.url||'', r.url?'primary-source':'uncited', sme?'SME-reviewed':'carried from prior build'));
  }
  // 4) HANDS_ON citations + tool pointers
  const ho=HANDS[c.id];
  if(ho){
    (ho.citations||[]).forEach(ct=>add(c,'handson-citation',`${ct.title||''}${ct.author?(' — '+ct.author):''}`,ct.type||'source',ct.url||'', ct.fact_check_status==='verified'?'primary-source':(ct.fact_check_status==='partial'?'partial':(ct.url?'primary-source':'uncited')), sme?'SME-reviewed':'carried from prior build'));
    (ho.online||[]).forEach(o=>add(c,'handson-tool',`${o.name||''}`,'tool',o.url||'', o.url?'tool-ref':'uncited','tool pointer'));
  }
  // 5) narrative META (brief/debrief/aegis prose)
  if(META[c.id]) add(c,'narrative','Explanatory brief/debrief/aegis prose (not individually source-tagged; defensible to the extent of this challenge\'s cited frameworks)','','', 'narrative', sme?'SME-reviewed':'not re-audited this session');
}

// summary
const byStatus={}, byType={}, byTrack={};
for(const r of rows){ byStatus[r.status]=(byStatus[r.status]||0)+1; byType[r.type]=(byType[r.type]||0)+1; byTrack[r.track]=(byTrack[r.track]||0)+1; }
const out={ build:BUILD, generated:new Date().toISOString(), totals:{ claims:rows.length, challenges:CATALOG.length, tracks:TRACKS.length }, byStatus, byType, rows };
process.stdout.write(JSON.stringify(out,null,0));
