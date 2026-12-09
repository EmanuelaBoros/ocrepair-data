"""Builds the read-only data browser for GitHub Pages: docs/units.html and docs/site_data/<collection>.js, TRAIN units only.
For every train unit: the OCR text and the reference of v1.0 (the official one, with the mark ¬ written as -), v1.1 (LLM and rules) and v1.2 (no line breaks, strict hyphens).
Dev and test units are not written. The three versions must hold the same units in the same order.
  python3 scripts/build_site.py       then, in Settings > Pages, choose branch main and folder /docs"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / "docs"; (OUT / "site_data").mkdir(parents=True, exist_ok=True)
NAME = re.compile(r"^hipe-ocrepair-bench_v[\d.]+_(.+?)_v[\d.]+_train_([a-z]{2})\.jsonl$")
VERS = ["v1.0", "v1.1", "v1.2"]
rd = lambda p: [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
index = []
for f in sorted((ROOT / "data/real/v1.0").glob("*/*/*_train_*.jsonl")):
    m = NAME.match(f.name)
    if not m: continue
    ds, lang = m.groups(); coll = f"{ds.replace('-combined', '')}-{lang}"
    per = {}
    for v in VERS:
        g = list((ROOT / f"data/real/{v}").glob(f"*/{lang}/*_{ds}_*_train_{lang}.jsonl")); assert len(g) == 1, (v, ds, lang, g); per[v] = rd(g[0])
    n = len(per["v1.0"]); assert all(len(per[v]) == n for v in VERS), coll
    units = []
    for i in range(n):
        r = per["v1.0"][i]; md = r["document_metadata"]
        assert all(per[v][i]["document_metadata"]["document_id"] == md["document_id"] for v in VERS), (coll, i)
        units.append({"id": md["document_id"], "date": md.get("date") or "", "ocr": (r.get("ocr_hypothesis") or {}).get("transcription_unit", ""), **{v: per[v][i]["ground_truth"]["transcription_unit"] for v in VERS}})
    (OUT / "site_data" / f"{coll}.js").write_text("window.SITE_DATA=window.SITE_DATA||{};window.SITE_DATA[%s]=%s;\n" % (json.dumps(coll), json.dumps(units, ensure_ascii=False, separators=(",", ":"))), encoding="utf-8")
    index.append({"coll": coll, "n": n, "license": per["v1.0"][0]["document_metadata"].get("primary_dataset_license", "")}); print(coll, n)
(OUT / "units.html").write_text(PAGE := r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>OCR post-correction data: training units</title>
<style>
body{font:15px/1.5 -apple-system,Helvetica,Arial,sans-serif;margin:0;color:#111;background:#fafafa;display:flex;flex-direction:column;height:100vh}
header{background:#fff;border-bottom:1px solid #ddd;padding:8px 16px;display:flex;flex-wrap:wrap;gap:12px;align-items:center}
header h1{font-size:16px;margin:0}header small{color:#666}select,input{font:14px inherit;padding:3px 6px}
#wrap{flex:1;display:grid;grid-template-columns:260px 1fr;min-height:0}
#list{overflow:auto;background:#fff;border-right:1px solid #ddd}
#list div{padding:5px 10px;border-bottom:1px solid #f0f0f0;cursor:pointer;font-size:13px}#list div:hover{background:#f3f7ff}#list div.on{background:#dbe8ff}
#main{overflow:auto;padding:14px 20px}
.box{background:#fff;border:1px solid #ddd;border-radius:6px;padding:10px 14px;margin-bottom:12px;white-space:pre-wrap;word-break:break-word;font:14px/1.6 Georgia,serif}
.lab{font:600 12px -apple-system,Helvetica,sans-serif;text-transform:uppercase;letter-spacing:.04em;color:#555;margin-bottom:4px}
.del{background:#ffd7d7;text-decoration:line-through}.ins{background:#cdeccd}.nl{color:#999}
.meta{color:#666;font-size:13px;margin-bottom:10px}
</style></head><body>
<header><a href="./">&larr; all pages</a><h1>OCR post-correction data: training units</h1><select id="coll"></select><input id="q" placeholder="filter by id or date"><small id="info"></small>
<small>Only the <b>train</b> split is shown. OCR text and references of v1.0 (official, with &not; written as -), v1.1 and v1.2; differences from the OCR are marked: <span class="del">in the OCR only</span> <span class="ins">in the reference only</span>. Line breaks are shown as &para;.</small></header>
<div id="wrap"><div id="list"></div><div id="main"></div></div>
<script>
const COLLS=__INDEX__, VERS=["v1.0","v1.1","v1.2"];
let cur=null, units=[], sel=0;
const $=id=>document.getElementById(id), esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
const tok=s=>s.match(/\s+|[^\s]+/g)||[];
function diff(a,b){ // word-level LCS; returns [html of a, html of b]
  const A=tok(a).filter(t=>!/^\s+$/.test(t)||t.includes("\n")),B=tok(b).filter(t=>!/^\s+$/.test(t)||t.includes("\n"));
  const n=A.length,m=B.length; if(n*m>4e6) return [esc(a),esc(b)];
  const L=Array.from({length:n+1},()=>new Uint16Array(m+1));
  for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)L[i][j]=A[i]===B[j]?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);
  let i=0,j=0,ha="",hb=""; const show=t=>esc(t).replace(/\n/g,'<span class="nl">&para;</span>\n');
  while(i<n&&j<m){ if(A[i]===B[j]){ha+=show(A[i])+" ";hb+=show(B[j])+" ";i++;j++} else if(L[i+1][j]>=L[i][j+1]){ha+='<span class="del">'+show(A[i++])+"</span> "} else {hb+='<span class="ins">'+show(B[j++])+"</span> "} }
  while(i<n)ha+='<span class="del">'+show(A[i++])+"</span> "; while(j<m)hb+='<span class="ins">'+show(B[j++])+"</span> ";
  return [ha,hb];
}
function render(){ const u=units[sel]; if(!u){$("main").innerHTML="";return}
  let h='<div class="meta"><b>'+esc(u.id)+"</b>"+(u.date?" &middot; "+esc(u.date):"")+" &middot; unit "+(sel+1)+" of "+units.length+"</div>";
  const shown=new Set(); let first=true;
  for(const v of VERS){ const [a,b]=diff(u.ocr,u[v]);
    if(first){h+='<div class="lab">OCR text (against '+v+')</div><div class="box">'+a+"</div>";first=false}
    h+='<div class="lab">Reference '+v+(v==="v1.0"?" (official, &not; written as -)":v==="v1.1"?" (LLM and rules)":" (no line breaks, strict hyphens)")+'</div><div class="box">'+b+"</div>"; }
  $("main").innerHTML=h; }
function list(){ const q=$("q").value.toLowerCase(), el=$("list"); el.innerHTML="";
  units.forEach((u,i)=>{ if(q&&!(u.id.toLowerCase().includes(q)||u.date.includes(q)))return; const d=document.createElement("div"); d.textContent=(i+1)+". "+u.id; if(i===sel)d.className="on"; d.onclick=()=>{sel=i;list();render()}; el.appendChild(d); }); }
function load(c){ $("info").textContent="loading..."; const s=document.createElement("script"); s.src="site_data/"+c+".js"; s.onload=()=>{units=window.SITE_DATA[c];sel=0;const k=COLLS.find(x=>x.coll===c);$("info").textContent=units.length+" train units, license: "+k.license;list();render()}; document.head.appendChild(s); }
COLLS.forEach(k=>{const o=document.createElement("option");o.value=k.coll;o.textContent=k.coll+" ("+k.n+")";$("coll").appendChild(o)});
$("coll").onchange=()=>load($("coll").value); $("q").oninput=list; load(COLLS[0].coll);
</script></body></html>
'''.replace("__INDEX__", json.dumps(index)), encoding="utf-8")
print("wrote docs/units.html")
