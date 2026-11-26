# -*- coding: utf-8 -*-
"""Assemble the private Set 19 Collab notebook (db-backed tracker)."""
import json
DATA = open('collab_page.json', encoding='utf-8').read()

HEAD = '''<meta name="claude:viewport-fit-sides" content="cover">
<title>Collab Notebook</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">
<style>
/* Layout: private lab notebook — sticky header with progress + filters over a grid of 40 Collab-group cards */
:root{
  --bg:#f5f4f8; --panel:#ffffff; --panel2:#eef0f5; --ink:#1a1b22; --muted:#5c6072;
  --line:#e0e2ea; --accent:#7c4dff; --accent2:#e0b23f; --core:#0f93a6;
  --untested:#8b90a2; --testing:#d9971f; --solved:#2fa360;
  --ring:rgba(124,77,255,.2); --shadow:0 1px 2px rgba(20,22,34,.05),0 5px 16px rgba(20,22,34,.06);
  --c1:#8a9a8d;--c2:#3fae6a;--c3:#2f8fd4;--c4:#a06fe0;--c5:#e0b23f;--c6:#e07b53;--c7:#e0556f;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --bg:#0e0f16; --panel:#171922; --panel2:#1e212d; --ink:#eceef5; --muted:#99a0b4;
  --line:#282c3a; --accent:#a98bff; --accent2:#e6c05a; --core:#3bc4d6;
  --untested:#767c90; --testing:#e3a73a; --solved:#49bd7e;
  --ring:rgba(169,139,255,.26); --shadow:0 1px 2px rgba(0,0,0,.4),0 8px 22px rgba(0,0,0,.34);
  color-scheme:dark;
}}
:root[data-theme="dark"]{
  --bg:#0e0f16; --panel:#171922; --panel2:#1e212d; --ink:#eceef5; --muted:#99a0b4;
  --line:#282c3a; --accent:#a98bff; --accent2:#e6c05a; --core:#3bc4d6;
  --untested:#767c90; --testing:#e3a73a; --solved:#49bd7e;
  --ring:rgba(169,139,255,.26); --shadow:0 1px 2px rgba(0,0,0,.4),0 8px 22px rgba(0,0,0,.34);
  color-scheme:dark;
}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.45;margin:0}
h1,h2,h3,.dsp{font-family:"Space Grotesk",Inter,sans-serif}
.wrap{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.shell{max-width:1200px;margin:0 auto}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:30;background:var(--panel)}

header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;background:var(--panel);
  border-bottom:1px solid var(--line);padding-block:13px}
.brand{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.brand h1{font-size:clamp(19px,3.3vw,25px);margin:0;letter-spacing:-.4px}
.priv{font-size:11px;font-weight:700;color:var(--accent);background:var(--ring);padding:3px 9px;border-radius:999px;letter-spacing:.3px}
.lede{color:var(--muted);font-size:13px;margin:6px 0 0;max-width:74ch}
.lede b{color:var(--ink);font-weight:600}

.prog{display:flex;align-items:center;gap:10px;margin-top:11px;flex-wrap:wrap}
.pbar{flex:1;min-width:140px;height:8px;border-radius:5px;background:var(--panel2);overflow:hidden;position:relative}
.pbar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--solved),var(--accent2));transition:width .3s}
.pstat{font-size:12.5px;color:var(--muted);font-variant-numeric:tabular-nums}
.pstat b{color:var(--ink)}
.pseg{font-size:11px;color:var(--muted);display:inline-flex;gap:3px;align-items:center}
.dot{width:8px;height:8px;border-radius:50%}

.controls{display:flex;gap:9px;flex-wrap:wrap;align-items:center;margin-top:12px}
.search{flex:1;min-width:170px;display:flex;align-items:center;gap:7px;background:var(--panel2);border:1px solid var(--line);
  border-radius:10px;padding:8px 11px}
.search input{border:0;background:transparent;color:var(--ink);font:inherit;font-size:13.5px;width:100%;outline:none}
.search svg{width:15px;height:15px;color:var(--muted);flex:none}
.seg{display:inline-flex;background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:3px}
.seg button{font:inherit;font-weight:600;font-size:12.5px;border:0;background:transparent;color:var(--muted);
  padding:6px 11px;border-radius:7px;cursor:pointer}
.seg button[aria-pressed="true"]{background:var(--panel);color:var(--ink);box-shadow:var(--shadow)}
.selwrap{display:inline-flex;align-items:center;gap:6px;font-size:11px;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:.4px}
.selwrap select{font:inherit;font-weight:600;font-size:13px;text-transform:none;letter-spacing:0;color:var(--ink);
  background:var(--panel2);border:1px solid var(--line);border-radius:9px;padding:7px 9px;cursor:pointer}
.btn{font:inherit;font-weight:600;font-size:12.5px;border:1px solid var(--line);background:var(--panel);color:var(--ink);
  border-radius:9px;padding:7px 12px;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.btn:hover{border-color:var(--accent)}

main{padding-block:18px 56px}
.banner{background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:10px 13px;font-size:13px;
  color:var(--muted);margin-bottom:14px;display:none}
.banner.show{display:block}
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(360px,1fr))}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);
  padding:14px;display:flex;flex-direction:column;gap:11px;min-width:0}
.card.hide{display:none}
.card[data-status="solved"]{border-color:color-mix(in srgb,var(--solved) 45%,var(--line))}
.card[data-status="testing"]{border-color:color-mix(in srgb,var(--testing) 42%,var(--line))}
.chead{display:flex;align-items:center;gap:9px}
.gnum{font-family:"Space Grotesk";font-weight:700;font-size:15px}
.gnum span{color:var(--muted);font-weight:600;font-size:12px}
.spill{font-size:11px;font-weight:700;padding:3px 9px;border-radius:999px;color:#fff;letter-spacing:.2px}
.rate{margin-left:auto;display:flex;align-items:center;gap:4px}
.rate .rbtn{width:24px;height:24px;border-radius:6px;border:1px solid var(--line);background:var(--panel2);
  color:var(--muted);font-weight:700;font-size:12px;font-family:"Space Grotesk";cursor:pointer;display:grid;place-items:center}
.rate .rbtn[aria-pressed="true"]{color:#fff;border-color:transparent}
.rate .rbtn[data-r="S"][aria-pressed="true"]{background:linear-gradient(135deg,#e0556f,#e0b23f)}
.rate .rbtn[data-r="A"][aria-pressed="true"]{background:#a06fe0}
.rate .rbtn[data-r="B"][aria-pressed="true"]{background:#2f8fd4}
.rate .rbtn[data-r="C"][aria-pressed="true"]{background:#5aa36f}
.rate .rbtn[data-r="D"][aria-pressed="true"]{background:#6b7180}

.units{display:flex;gap:6px;flex-wrap:wrap}
.unit{width:52px;text-align:center;position:relative}
.unit .pf{width:46px;height:46px;border-radius:9px;object-fit:cover;border:2px solid var(--uc,#888);background:var(--panel2);display:block;margin:0 auto}
.unit .fb{width:46px;height:46px;border-radius:9px;display:grid;place-items:center;font-weight:700;font-size:16px;color:#fff;
  border:2px solid var(--uc,#888);background:var(--uc,#888);margin:0 auto;font-family:"Space Grotesk"}
.unit .nm{font-size:9.5px;color:var(--muted);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:500}
.unit .gem{position:absolute;top:-4px;left:50%;transform:translateX(-50%);font-size:8.5px;font-weight:700;color:#fff;background:var(--uc,#888);border-radius:999px;padding:0 5px;line-height:1.6}
.unit .star{position:absolute;top:-5px;right:2px;color:var(--accent2);font-size:11px;filter:drop-shadow(0 1px 1px rgba(0,0,0,.5))}
.unit.core3 .pf,.unit.core3 .fb{box-shadow:0 0 0 2px var(--panel),0 0 0 3px var(--core)}
.unit.core3 .nm{color:var(--core);font-weight:700}
.unit .c3b{position:absolute;bottom:17px;left:2px;font-size:8px;font-weight:800;color:#06222a;background:var(--core);border-radius:999px;padding:0 4px;line-height:1.6;font-family:"Space Grotesk"}

.hints{display:flex;gap:5px;flex-wrap:wrap}
.hint{font-size:11px;font-weight:600;background:var(--panel2);border:1px solid var(--line);border-radius:6px;padding:2px 7px;color:var(--muted)}
.hint b{color:var(--accent);font-variant-numeric:tabular-nums}

.metabox{background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:9px 10px;display:flex;flex-direction:column;gap:8px}
.mhead{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.mtier{font-family:"Space Grotesk";font-weight:700;font-size:12px;width:22px;height:22px;border-radius:6px;display:grid;place-items:center;color:#fff;flex:none}
.mtier.S{background:linear-gradient(135deg,#e0556f,#e0b23f)}.mtier.A{background:#a06fe0}.mtier.B{background:#2f8fd4}.mtier.C{background:#5aa36f}.mtier.D,.mtier.Q{background:#6b7180}
.mavp{font-size:12.5px;color:var(--muted)} .mavp b{font-size:15px;font-variant-numeric:tabular-nums;font-family:"Space Grotesk"}
.mavp b.g{color:var(--solved)} .mavp b.y{color:var(--testing)} .mavp b.r{color:#e0556f}
.mavp i{font-style:normal;font-size:11px;opacity:.7}
.msplit{font-size:11px;color:var(--muted);margin-left:auto;font-variant-numeric:tabular-nums;text-align:right}
.mu-lab{font-size:10px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.4px;display:flex;align-items:center;gap:6px}
.mu-lab .pre{margin-left:auto;font:inherit;font-size:10px;font-weight:600;color:var(--accent);background:none;border:0;cursor:pointer;text-transform:none;letter-spacing:0}
.munits{display:flex;gap:5px;flex-wrap:wrap;margin-top:4px}
.mu{display:inline-flex;align-items:center;gap:4px;font-size:11px;background:var(--panel);border:1px solid var(--line);border-radius:7px;padding:2px 7px 2px 2px}
.mu img,.mu .mfb{width:18px;height:18px;border-radius:5px;flex:none}
.mu .mfb{display:grid;place-items:center;font-size:9px;font-weight:700;color:#fff;background:var(--untested);font-family:"Space Grotesk"}
.mu b{font-variant-numeric:tabular-nums;color:var(--ink)} .mu span{color:var(--muted);font-variant-numeric:tabular-nums}
.mu.core{border-color:var(--core);background:color-mix(in srgb,var(--core) 10%,var(--panel))}
.mu.core b{color:var(--core)}
.mu-lab .ct{margin-left:auto;font-size:10px;color:var(--muted);text-transform:none;letter-spacing:0;font-weight:500}
.nometa{font-size:11.5px;color:var(--muted)}
.datasrc{color:var(--muted);font-size:11.5px;margin:9px 0 0}

.statrow{display:flex;gap:6px}
.statrow button{flex:1;font:inherit;font-weight:600;font-size:12px;border:1px solid var(--line);background:var(--panel2);
  color:var(--muted);border-radius:8px;padding:6px 4px;cursor:pointer}
.statrow button[aria-pressed="true"]{color:#fff;border-color:transparent}
.statrow button[data-s="untested"][aria-pressed="true"]{background:var(--untested)}
.statrow button[data-s="testing"][aria-pressed="true"]{background:var(--testing)}
.statrow button[data-s="solved"][aria-pressed="true"]{background:var(--solved)}

.fld{display:flex;flex-direction:column;gap:4px}
.fld label{font-size:10px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.5px}
.fld input,.fld textarea{font:inherit;font-size:13px;color:var(--ink);background:var(--panel2);border:1px solid var(--line);
  border-radius:9px;padding:8px 10px;outline:none;resize:vertical;width:100%}
.fld input:focus,.fld textarea:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--ring)}
.fld textarea{min-height:58px;line-height:1.5}
.cfoot{display:flex;align-items:center;gap:8px;font-size:10.5px;color:var(--muted);min-height:15px}
.saved{color:var(--solved);font-weight:600;opacity:0;transition:opacity .2s}
.saved.on{opacity:1}
.upd{margin-left:auto;font-variant-numeric:tabular-nums}

.empty{grid-column:1/-1;text-align:center;color:var(--muted);padding:40px 0}
#toast{position:fixed;bottom:18px;left:50%;transform:translateX(-50%) translateY(20px);background:var(--ink);color:var(--bg);
  font-size:13px;font-weight:600;padding:9px 15px;border-radius:10px;box-shadow:var(--shadow);opacity:0;pointer-events:none;
  transition:opacity .2s,transform .2s;z-index:50}
#toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
footer{color:var(--muted);font-size:12px;padding-block:20px 34px;border-top:1px solid var(--line)}
@media (max-width:440px){.grid{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>'''

BODY = r'''
<header class="top"><div class="wrap shell">
  <div class="brand"><h1>Collab Notebook</h1><span class="priv">PRIVATE · SET 19</span></div>
  <p class="lede">Each game, <b>Collab</b> turns one of 40 fixed champion groups into the trait. Log the <b>best comp &amp; playstyle</b>
    for each as you test on PBE. Everything saves automatically to this page.</p>
  <div class="prog">
    <div class="pbar"><i id="pfill"></i></div>
    <div class="pstat"><b id="pSolved">0</b>/40 solved · <span id="pTesting">0</span> testing</div>
  </div>
  <div class="controls">
    <div class="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4-4"/></svg>
      <input id="q" type="text" placeholder="Find a group by champion — e.g. Jinx, Karthus…" autocomplete="off"></div>
    <div class="seg" id="statusFilter" role="group" aria-label="Filter by status">
      <button data-f="all" aria-pressed="true">All</button>
      <button data-f="untested">Untested</button>
      <button data-f="testing">Testing</button>
      <button data-f="solved">Solved</button>
    </div>
    <label class="selwrap">Sort<select id="sort">
      <option value="num">Group #</option>
      <option value="avp">AVP (best first)</option>
      <option value="rating">My rating</option>
      <option value="status">Status</option>
      <option value="updated">Recently edited</option>
    </select></label>
    <button class="btn" id="exportBtn" title="Download all notes as JSON backup">Export</button>
  </div>
  <p class="datasrc" id="datasrc"></p>
</div></header>
<main class="wrap shell">
  <div class="banner" id="banner"></div>
  <div class="grid" id="grid"></div>
</main>
<footer class="wrap shell">Private Collab testing notebook · champion data from MetaTFT snapshot · not affiliated with Riot Games.</footer>
<div id="toast" role="status"></div>
<script id="d" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('d').textContent);
const {groups,portraits,costColors}=D;
const vcss=['','--c1','--c2','--c3','--c4','--c5','--c6','--c7'];
const esc=s=>(s||'').replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const RORDER={S:0,A:1,B:2,C:3,D:4,'':9};
const SORDER={solved:0,testing:1,untested:2};
let NOTES={};              // "g12" -> {status,rating,comp,notes,updated}
let dbCol=null, writable=true;
let filt={q:'',status:'all',sort:'num'};
try{const s=JSON.parse(localStorage.getItem('collab_filt')||'{}');Object.assign(filt,s);}catch(e){}
const saveFilt=()=>{try{localStorage.setItem('collab_filt',JSON.stringify(filt))}catch(e){}};
const key=id=>'g'+id;
const note=id=>NOTES[key(id)]||{status:'untested',rating:'',comp:'',notes:'',updated:0};

let toastT;
function toast(msg){const t=document.getElementById('toast');t.textContent=msg;t.classList.add('on');
  clearTimeout(toastT);toastT=setTimeout(()=>t.classList.remove('on'),2200);}

// ---- build the 40 cards once ----
const cards={};
function unitTile(u,coreSet){
  const col=`var(${vcss[u.cost||0]||'--untested'})`;
  const img=portraits[u.name];
  const isCore=coreSet&&coreSet.has(u.name);
  const pf=img?`<img class="pf" style="--uc:${col}" src="${img}" alt="${esc(u.name)}" loading="lazy">`
    :`<div class="fb" style="--uc:${col}">${esc(u.name[0])}</div>`;
  const tip=esc(u.name)+(u.cost?(' · '+u.cost+'-cost'):'')+(u.traits&&u.traits.length?(' · '+u.traits.join(', ')):'')+(isCore?' · common 3-Collab pick':'');
  return `<div class="unit ${isCore?'core3':''}" title="${tip}">
    ${u.cost?`<span class="gem" style="--uc:${col}">${u.cost}</span>`:''}
    ${u.carry?'<span class="star">★</span>':''}${isCore?'<span class="c3b">3</span>':''}${pf}<div class="nm">${esc(u.name)}</div></div>`;
}
function hintChips(g){
  if(!g.topTraits||!g.topTraits.length)return '';
  return `<div class="hints">`+g.topTraits.slice(0,5).map(t=>`<span class="hint">${esc(t.name)} <b>${t.n}</b></span>`).join('')+`</div>`;
}
const pct=f=>f==null?'':Math.round(f*100)+'%';
function avpClass(a){return a==null?'':a<=4.2?'g':a<=4.55?'y':'r';}
function muTile(u){
  const img=portraits[u.name];
  const ic=img?`<img src="${img}" alt="">`:`<span class="mfb">${esc(u.name[0])}</span>`;
  return `<span class="mu" title="${esc(u.name)} · ${pct(u.freq)} played · ${u.avg} avg place">${ic}${esc(u.name)} <b>${pct(u.freq)}</b> <span>${u.avg}</span></span>`;
}
function coreTile(u){
  const img=portraits[u.name];
  const ic=img?`<img src="${img}" alt="">`:`<span class="mfb">${esc(u.name[0])}</span>`;
  const f=u.freq3!=null?Math.round(u.freq3*100)+'%':'';
  return `<span class="mu core" title="${esc(u.name)} — in ${f} of this group's 3-Collab games · ${u.avg3!=null?u.avg3:'?'} avg place">${ic}${esc(u.name)} <b>${f}</b> <span>${u.avg3!=null?u.avg3:''}</span></span>`;
}
function metaBox(g){
  const m=g.meta;
  if(!m||m.avp==null)return '<div class="metabox"><span class="nometa">No PBE games recorded for this group yet.</span></div>';
  const split=[m.bp3?('3▸'+m.bp3.avg):'', m.bp5?('5▸'+m.bp5.avg):''].filter(Boolean).join(' · ');
  const core=(m.core3||[]);
  const sup=(m.support||[]).slice(0,6);
  return `<div class="metabox">
    <div class="mhead">
      <span class="mtier ${m.tier||'Q'}" title="MetaTFT data tier">${m.tier||'?'}</span>
      <span class="mavp">AVP <b class="${avpClass(m.avp)}">${m.avp}</b> <i>${m.games||0} games</i></span>
      <span class="msplit" title="Avg place at 3 vs 5 Collab">${split}</span>
    </div>
    ${core.length?`<div><div class="mu-lab">Most-played 3-Collab <span class="ct">share of 3-Collab games</span></div>
      <div class="munits">${core.map(coreTile).join('')}</div></div>`:''}
    ${sup.length?`<div><div class="mu-lab">Winning boards add<button class="pre" data-pre="${g.id}" type="button">prefill notes ↓</button></div>
      <div class="munits">${sup.map(muTile).join('')}</div></div>`:''}
  </div>`;
}
function buildCard(g){
  const el=document.createElement('div');el.className='card';el.dataset.gid=g.id;el.dataset.status='untested';
  const coreSet=new Set((g.meta&&g.meta.core3||[]).map(u=>u.name));
  el.innerHTML=`
    <div class="chead">
      <div class="gnum">Group ${g.id} <span>/ 40</span></div>
      <span class="spill" data-spill style="background:var(--untested)">Untested</span>
      <div class="rate" role="group" aria-label="Rating">
        ${['S','A','B','C','D'].map(r=>`<button class="rbtn" data-r="${r}" aria-pressed="false">${r}</button>`).join('')}
      </div>
    </div>
    <div class="units">${g.units.map(u=>unitTile(u,coreSet)).join('')}</div>
    ${hintChips(g)}
    ${metaBox(g)}
    <div class="statrow" role="group" aria-label="Status">
      <button data-s="untested" aria-pressed="true">Untested</button>
      <button data-s="testing" aria-pressed="false">Testing</button>
      <button data-s="solved" aria-pressed="false">Solved</button>
    </div>
    <div class="fld"><label>Best comp / line</label><input data-f="comp" type="text" placeholder="e.g. Pentakill reroll around Karthus 3" autocomplete="off"></div>
    <div class="fld"><label>Playstyle notes</label><textarea data-f="notes" placeholder="Opener, item priority, positioning, when to pivot…"></textarea></div>
    <div class="cfoot"><span class="saved" data-saved>saved ✓</span><span class="upd" data-upd></span></div>`;
  // wire controls
  el.querySelectorAll('.statrow button').forEach(b=>b.onclick=()=>setField(g.id,'status',b.dataset.s));
  el.querySelectorAll('.rate .rbtn').forEach(b=>b.onclick=()=>{
    const cur=note(g.id).rating; setField(g.id,'rating',cur===b.dataset.r?'':b.dataset.r);});
  el.querySelectorAll('[data-f]').forEach(inp=>{
    inp.addEventListener('input',()=>{NOTES[key(g.id)]=Object.assign(note(g.id),{[inp.dataset.f]:inp.value});scheduleSave(g.id);});
  });
  el.querySelectorAll('.pre').forEach(b=>b.onclick=()=>prefill(g.id));
  cards[g.id]=el; return el;
}

// ---- sync a card's display from NOTES (skip the field being edited) ----
function syncCard(id){
  const el=cards[id]; if(!el)return; const n=note(id);
  el.dataset.status=n.status;
  const sp=el.querySelector('[data-spill]');
  sp.textContent=n.status[0].toUpperCase()+n.status.slice(1);
  sp.style.background=`var(--${n.status})`;
  el.querySelectorAll('.statrow button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===n.status));
  el.querySelectorAll('.rate .rbtn').forEach(b=>b.setAttribute('aria-pressed',b.dataset.r===n.rating));
  el.querySelectorAll('[data-f]').forEach(inp=>{if(document.activeElement!==inp)inp.value=n[inp.dataset.f]||'';});
  const upd=el.querySelector('[data-upd]');
  upd.textContent=n.updated?('edited '+rel(n.updated)):'';
}
function rel(ms){const s=(Date.now()-ms)/1000;if(s<60)return'just now';if(s<3600)return Math.floor(s/60)+'m ago';
  if(s<86400)return Math.floor(s/3600)+'h ago';const d=Math.floor(s/86400);return d+'d ago';}

// ---- write ----
const pending={}, timers={};
function setField(id,f,v){
  NOTES[key(id)]=Object.assign(note(id),{[f]:v}); syncCard(id); renderProgress();
  commit(id);
  if(f==='status'||f==='rating')maybeReorder();
}
function scheduleSave(id){clearTimeout(timers[id]);timers[id]=setTimeout(()=>commit(id),700);}
function prefill(id){
  const g=groups.find(x=>x.id===id); const m=g&&g.meta;
  if(!m){toast('No PBE data for this group.');return;}
  const c3=(m.core3||[]).map(u=>u.name);
  const sup=(m.support||[]).slice(0,4).map(u=>u.name);
  if(!c3.length&&!sup.length){toast('No PBE data to prefill.');return;}
  const txt=(c3.length?('3-Collab: '+c3.join(', ')):'')+(c3.length&&sup.length?' + ':'')+(sup.length?sup.join(', '):'');
  const inp=cards[id].querySelector('[data-f="comp"]');
  inp.value=inp.value?(inp.value+' · '+txt):txt;
  NOTES[key(id)]=Object.assign(note(id),{comp:inp.value}); commit(id); toast('Prefilled from PBE data.');
}
function commit(id){
  const n=note(id);
  const body={status:n.status||'untested',rating:n.rating||'',comp:n.comp||'',notes:n.notes||'',updated:Date.now()};
  NOTES[key(id)]=body;
  if(!dbCol){flashSaved(id,'local');return;}
  if(pending[id]){pending[id]=body;return;}          // coalesce; write latest after current
  pending[id]=body; writeNow(id);
}
function writeNow(id){
  const body=pending[id];
  dbCol.doc(key(id)).set(body).then(()=>{
    flashSaved(id); const q=pending[id];
    if(q&&q!==body){writeNow(id);}else{delete pending[id];}
  }).catch(e=>{
    delete pending[id];
    if(e&&e.code==='invalid_argument'){writable=false;setReadOnly();toast('This copy is read-only — notes not saved.');}
    else if(e&&(e.code==='unavailable')){toast('Offline — will retry on next edit.');}
    else toast('Couldn’t save ('+(e&&e.code||'error')+').');
  });
}
function flashSaved(id,mode){const el=cards[id];if(!el)return;const s=el.querySelector('[data-saved]');
  s.textContent=mode==='local'?'saved on this device ✓':'saved ✓';s.classList.add('on');
  setTimeout(()=>s.classList.remove('on'),1400); syncCard(id);}
function setReadOnly(){Object.values(cards).forEach(el=>{el.querySelectorAll('input,textarea,button').forEach(x=>{if(!x.closest('.controls'))x.disabled=true;});});}

// ---- filter / sort / render ----
function visible(g){
  const n=note(g.id);
  if(filt.status!=='all'&&n.status!==filt.status)return false;
  if(filt.q){const q=filt.q.toLowerCase();
    if(!g.units.some(u=>u.name.toLowerCase().includes(q)) && !('group '+g.id).includes(q) && String(g.id)!==q)return false;}
  return true;
}
function sortedGroups(){
  const arr=groups.slice();
  arr.sort((a,b)=>{
    const na=note(a.id),nb=note(b.id);
    if(filt.sort==='avp'){const av=x=>(x.meta&&x.meta.avp!=null)?x.meta.avp:99;return av(a)-av(b)||a.id-b.id;}
    if(filt.sort==='rating')return (RORDER[na.rating]-RORDER[nb.rating])||a.id-b.id;
    if(filt.sort==='status')return (SORDER[na.status]-SORDER[nb.status])||a.id-b.id;
    if(filt.sort==='updated')return (nb.updated||0)-(na.updated||0)||a.id-b.id;
    return a.id-b.id;
  });
  return arr;
}
function renderList(){
  const grid=document.getElementById('grid');
  const order=sortedGroups(); let shown=0;
  order.forEach(g=>{const el=cards[g.id]; const show=visible(g);
    el.classList.toggle('hide',!show); if(show)shown++; grid.appendChild(el);});
  let em=grid.querySelector('.empty');
  if(!shown){if(!em){em=document.createElement('div');em.className='empty';em.textContent='No groups match.';grid.appendChild(em);}}
  else if(em)em.remove();
}
function anyEditing(){const a=document.activeElement;return a&&(a.tagName==='INPUT'||a.tagName==='TEXTAREA')&&a.closest('.card');}
function maybeReorder(){if(filt.sort!=='num'&&!anyEditing())renderList();}
function renderProgress(){
  let sv=0,ts=0; groups.forEach(g=>{const s=note(g.id).status;if(s==='solved')sv++;else if(s==='testing')ts++;});
  document.getElementById('pSolved').textContent=sv;
  document.getElementById('pTesting').textContent=ts;
  document.getElementById('pfill').style.width=(sv/40*100)+'%';
}

// build everything
groups.forEach(g=>document.getElementById('grid').appendChild(buildCard(g)));
groups.forEach(g=>syncCard(g.id));
renderList(); renderProgress();
if(D.metaInfo){const mi=D.metaInfo;
  document.getElementById('datasrc').innerHTML='AVP &amp; pairings from <b>MetaTFT Collab Variations</b> · '+esc(String(mi.queue||'PBE'))+' patch '+esc(String(mi.patch||''))+esc(String(mi.bpatch||''))+' · last 3 days. Lower AVP is better; <b>3▸/5▸</b> are avg place at 3 vs 5 Collab. Early PBE — will shift.';}

// controls
document.getElementById('q').value=filt.q;
document.getElementById('q').addEventListener('input',e=>{filt.q=e.target.value.trim();saveFilt();renderList();});
document.getElementById('sort').value=filt.sort;
document.getElementById('sort').addEventListener('change',e=>{filt.sort=e.target.value;saveFilt();renderList();});
document.querySelectorAll('#statusFilter button').forEach(b=>b.onclick=()=>{
  filt.status=b.dataset.f;saveFilt();
  document.querySelectorAll('#statusFilter button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.f===filt.status));
  renderList();});
document.querySelectorAll('#statusFilter button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.f===filt.status));

// export
document.getElementById('exportBtn').onclick=async()=>{
  const dump={set:19,exported:new Date().toISOString(),notes:{}};
  groups.forEach(g=>{const n=note(g.id);if(n.status!=='untested'||n.rating||n.comp||n.notes)dump.notes['group'+g.id]=n;});
  const data=JSON.stringify(dump,null,2);
  try{const dl=await claude.use('downloads');
    if(dl){await dl.save({filename:'collab-notes-set19.json',data});toast('Exported notes.');return;}}catch(e){}
  toast('Export unavailable here.');
};

// ---- db wiring ----
const banner=document.getElementById('banner');
function showBanner(msg){banner.textContent=msg;banner.classList.add('show');}
(async()=>{
  let db=null; try{db=await claude.use('db');}catch(e){}
  if(!db){showBanner('Notes can’t sync here (open it signed in, in the Claude app). Your 40 groups are shown as reference; edits won’t be saved.');writable=false;setReadOnly();return;}
  dbCol=db.collection('collab');
  let loaded=false;
  const timer=setTimeout(()=>{if(!loaded)showBanner('Still reaching your saved notes… anything shown may be out of date.');},10000);
  dbCol.onSnapshot(snap=>{
    loaded=true;clearTimeout(timer);banner.classList.remove('show');
    snap.docChanges().forEach(ch=>{
      const id=parseInt(ch.doc.id.replace('g',''),10); if(!id)return;
      if(ch.type==='removed'){NOTES[key(id)]={status:'untested',rating:'',comp:'',notes:'',updated:0};}
      else{const data=ch.doc.data()||{};NOTES[key(id)]={status:data.status||'untested',rating:data.rating||'',comp:data.comp||'',notes:data.notes||'',updated:data.updated||0};}
      syncCard(id);
    });
    renderProgress(); if(!anyEditing())maybeReorder();
  },err=>{
    clearTimeout(timer);
    if(err&&err.code==='revoked')showBanner('Lost access to saved notes in this view.');
    else showBanner('Couldn’t load saved notes ('+(err&&err.code||'error')+'). Edits may not save.');
  });
})();
</script>'''

html = HEAD + BODY.replace('__DATA__', DATA)
open('collab_notebook.html','w',encoding='utf-8').write(html)
print('wrote collab_notebook.html  %.2f MB'%(len(html.encode('utf-8'))/1e6))
