#!/usr/bin/env python3
# Renders the framework coverage map as a self-contained HTML artifact from the coverage JSON.
import json,sys
d=json.load(open(sys.argv[1]))
DATA=json.dumps(d,separators=(',',':'))
html='''<meta name="claude:viewport-fit-sides" content="cover">
<title>Framework Coverage Map</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<style>
/* Layout: thesis header, framework scorecard cards, expandable dimension grids, reference tags. */
:root{--bg:#f6f8fa;--surface:#fff;--surface2:#f0f3f6;--fg:#171b21;--muted:#5a6472;--faint:#8a94a3;--border:#e2e7ee;--accent:#0e7490;
--ok:#15803d;--okbg:#dcfce7;--warn:#b45309;--warnbg:#fef3c7;--crit:#b91c1c;--critbg:#fee2e2;--bar:#e2e7ee;
--shadow:0 1px 2px rgba(16,22,30,.06),0 2px 8px rgba(16,22,30,.04);}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0d1117;--surface:#161b22;--surface2:#1b222b;--fg:#e6edf3;--muted:#9aa4b2;--faint:#6b7684;--border:#283039;--accent:#22d3ee;
--ok:#4ade80;--okbg:#0f2e1b;--warn:#fbbf24;--warnbg:#38280a;--crit:#f87171;--critbg:#3a1515;--bar:#283039;color-scheme:dark;--shadow:0 1px 2px rgba(0,0,0,.4),0 2px 10px rgba(0,0,0,.3);}}
:root[data-theme="dark"]{--bg:#0d1117;--surface:#161b22;--surface2:#1b222b;--fg:#e6edf3;--muted:#9aa4b2;--faint:#6b7684;--border:#283039;--accent:#22d3ee;
--ok:#4ade80;--okbg:#0f2e1b;--warn:#fbbf24;--warnbg:#38280a;--crit:#f87171;--critbg:#3a1515;--bar:#283039;color-scheme:dark;--shadow:0 1px 2px rgba(0,0,0,.4),0 2px 10px rgba(0,0,0,.3);}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--fg);font-family:Inter,system-ui,sans-serif;line-height:1.5}
.wrap{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:0;max-width:1080px;margin:0 auto}
h1{font-family:"Space Grotesk",sans-serif;font-weight:700;font-size:1.55rem;margin:0;letter-spacing:-.01em}
h2{font-family:"Space Grotesk",sans-serif;font-weight:600;font-size:1.05rem;margin:28px 0 10px}
.sub{color:var(--muted);font-size:.85rem;margin-top:4px}
header.top{padding-block:22px 6px}
.meta{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:10px;font-size:.8rem;color:var(--muted)}
.meta b{color:var(--fg);font-variant-numeric:tabular-nums}
.thesis{margin-top:16px;background:var(--surface);border:1px solid var(--border);border-left:4px solid var(--accent);border-radius:8px;padding:13px 15px;font-size:.88rem;box-shadow:var(--shadow)}
.thesis b{color:var(--accent)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px;margin-top:4px}
.card{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:14px 15px;box-shadow:var(--shadow)}
.card h3{font-family:"Space Grotesk",sans-serif;font-size:.95rem;margin:0 0 2px;font-weight:600}
.card .den{font-size:.72rem;color:var(--faint);font-family:"JetBrains Mono",monospace}
.pctrow{display:flex;align-items:center;gap:10px;margin:10px 0 4px}
.pct{font-family:"Space Grotesk",sans-serif;font-weight:700;font-size:1.5rem;font-variant-numeric:tabular-nums;min-width:52px}
.track{flex:1;height:9px;background:var(--bar);border-radius:999px;overflow:hidden}
.fill{height:100%;border-radius:999px}
.cpg{font-size:.72rem;color:var(--muted);margin-top:2px;font-variant-numeric:tabular-nums}
.cpg .c{color:var(--ok);font-weight:600}.cpg .p{color:var(--warn);font-weight:600}.cpg .g{color:var(--crit);font-weight:600}
details{margin-top:9px;border-top:1px solid var(--border);padding-top:8px}
summary{cursor:pointer;font-size:.78rem;color:var(--accent);font-weight:500;list-style:none}
summary::-webkit-details-marker{display:none}
summary::before{content:"▸ ";color:var(--faint)}
details[open] summary::before{content:"▾ "}
.dim{display:flex;gap:8px;align-items:baseline;padding:5px 0;border-bottom:1px solid var(--border);font-size:.8rem}
.dim:last-child{border-bottom:none}
.chip{flex:0 0 auto;font-size:.64rem;font-weight:700;padding:2px 7px;border-radius:999px;text-transform:uppercase;letter-spacing:.03em}
.chip.covered{color:var(--ok);background:var(--okbg)}.chip.partial{color:var(--warn);background:var(--warnbg)}.chip.gap{color:var(--crit);background:var(--critbg)}
.dim .nm{flex:0 0 auto;font-weight:500;min-width:120px}
.dim .nt{color:var(--muted);font-size:.74rem;min-width:0}
.ref{background:var(--surface);border:1px solid var(--border);border-radius:9px;padding:11px 14px;margin-top:10px;box-shadow:var(--shadow)}
.ref h4{font-size:.82rem;margin:0 0 6px;font-weight:600}
.tags{display:flex;flex-wrap:wrap;gap:5px}
.tag{font-family:"JetBrains Mono",monospace;font-size:.68rem;background:var(--surface2);color:var(--muted);border:1px solid var(--border);border-radius:5px;padding:1px 6px}
.foot{color:var(--muted);font-size:.74rem;line-height:1.55;border-top:1px solid var(--border);margin-top:26px;padding-block:14px 34px}
.mono{font-family:"JetBrains Mono",monospace}
</style>
<div class="wrap">
  <header class="top">
    <h1>AeroSec Lab — Framework Coverage Map</h1>
    <div class="sub">What the lab's exercises cover across each relevant framework — and where the gaps are. Derived from the file's own tags against each framework's canonical structure.</div>
    <div class="meta" id="meta"></div>
    <div class="thesis" id="thesis"></div>
  </header>
  <h2>Scored frameworks</h2>
  <div class="cards" id="cards"></div>
  <h2>Reference frameworks <span style="font-weight:400;color:var(--muted);font-size:.8rem">— breadth tags, not gap-scored</span></h2>
  <div id="refs"></div>
  <div class="foot" id="foot"></div>
</div>
<script>
const D=__DATA__;
const $=s=>document.querySelector(s);
const esc=s=>(s||"").replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function barColor(p){return p>=60?'var(--ok)':p>=30?'var(--warn)':'var(--crit)';}
$('#meta').innerHTML=`<span>Build <b>${esc(D.build)}</b></span><span><b>${D.frameworks.length}</b> scored frameworks</span><span>generated ${esc((D.generated||'').slice(0,10))}</span>`;
$('#thesis').innerHTML=`<b>The gaps converge.</b> Coverage is mixed — strong where the lab invested (NIST 800-53 families, CCSDS, aviation, crypto) and thin in a few places that recur across every framework. SPARTA <em>Impact</em>, CSF <em>Detect</em> & <em>Recover</em>, and ATT&CK <em>Impact</em> are the same blind spot seen through three lenses; the attacker mid-chain (Persistence, Lateral Movement) is the other. These aren't many separate gaps — they're ~2–3 real capability gaps (Detection; Impact/Respond-Recover; the attacker mid-game), so one depth push closes several frameworks at once. Where "massive" truly fits: MITRE ATT&CK (ground/OT side almost unmapped) and IEC 62443 (2 of 7 requirements).`;
$('#cards').innerHTML=D.frameworks.map(f=>{
  const rows=f.rows.map(r=>`<div class="dim"><span class="chip ${r.status}">${r.status}</span><span class="nm">${esc(r.dim)}</span><span class="nt">${esc(r.note)}</span></div>`).join('');
  return `<div class="card"><h3>${esc(f.label)}</h3><div class="den">${esc(f.denom)}</div>
    <div class="pctrow"><span class="pct" style="color:${barColor(f.pct)}">${f.pct}%</span><span class="track"><span class="fill" style="width:${f.pct}%;background:${barColor(f.pct)}"></span></span></div>
    <div class="cpg"><span class="c">${f.score.covered} covered</span> · <span class="p">${f.score.partial} partial</span> · <span class="g">${f.score.gap} gap</span></div>
    <details><summary>show ${f.rows.length} dimensions</summary>${rows}</details>
    <div style="margin-top:8px"><a class="mono" style="font-size:.7rem;color:var(--accent)" href="${esc(f.cite)}" target="_blank" rel="noopener">${esc(f.cite.replace('https://',''))} ↗</a></div></div>`;
}).join('');
$('#refs').innerHTML=Object.entries(D.reference).map(([k,v])=>`<div class="ref"><h4>${esc(k)} <span style="color:var(--faint);font-weight:400">(${v.length})</span></h4><div class="tags">${v.map(x=>`<span class="tag">${esc(x)}</span>`).join('')}</div></div>`).join('');
$('#foot').innerHTML=`<b>Method.</b> The lab's framework tags are extracted from its own data (<span class="mono">tools/coverage-extract.js</span>) and placed against each framework's canonical dimension list; "gap" = a dimension with no tag. Coverage % weights covered as 1 and partial as 0.5. The NIST CSF mapping is a <em>heuristic</em> from the challenges' <span class="mono">posture</span> field, not a hard tag — treat it as indicative. 800-53 is scored at the family level (not individual controls); its gaps are mostly organizational/programmatic families a technical lab wouldn't drill (CA is partial — CA-7/CA-8 are a real technical gap). A <em>partial</em> can reflect untagged narrative presence (e.g. SPARTA Lateral Movement runs through the capstone but carries no tag) — those ratings are editorial, not tag-derived, and are called out in each row's note. Regenerate: <span class="mono">node tools/coverage-extract.js aerosec-lab.html | python3 tools/coverage-map-build.py</span>. Build ${esc(D.build)}.`;
</script>'''
html=html.replace('__DATA__',DATA)
open(sys.argv[2],'w').write(html)
print("wrote",sys.argv[2],len(html),"bytes")
