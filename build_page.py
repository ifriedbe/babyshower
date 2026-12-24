#!/usr/bin/env python3
"""Build the baby-shower registry page (Variant B: reserve via wunschzettel)."""
import json, os
HERE=os.path.expanduser("~/babyshower")
WZ="https://www.wunschzettel.de/Babywunschlist-Anna-und-Ilya"
items=json.load(open(os.path.join(HERE,"items.json")))
data=[{"t":it["title"],"img":"images/"+it["local"],"url":it.get("url",""),
       "shop":it.get("shop",""),"small":bool(it.get("thumb_only")),
       "reserved":bool(it.get("reserved"))} for it in items if it.get("local")]
import datetime
updated=datetime.datetime.now().strftime("%d.%m.%Y, %H:%M")

tpl="""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Babywunschliste · Anna &amp; Ilya</title>
<meta property="og:title" content="Babywunschliste · Anna & Ilya">
<meta property="og:description" content="Zur Geburt am 18.3.2027 — sucht euch ein Geschenk aus.">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#fbf7f3;--card:#fff;--ink:#2e2724;--soft:#8a7d74;--line:#eadfd5;--accent:#c98a7a;--taken:#9db38f}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Figtree,system-ui,sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:0 18px}
header{text-align:center;padding:54px 18px 24px;background:radial-gradient(120% 90% at 50% -10%,#fff 0,var(--bg) 60%)}
.eyebrow{letter-spacing:.32em;text-transform:uppercase;font-size:13px;color:var(--accent);font-weight:700}
h1{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:clamp(34px,6vw,62px);margin:.18em 0 .1em;line-height:1.02}
.sub{color:var(--soft);font-size:18px}
.dove{font-size:40px}
.lead{max-width:600px;margin:14px auto 0;font-size:16px;color:var(--soft)}
.bar{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);padding:10px 0}
.bar .wrap{display:flex;gap:8px;align-items:center;flex-wrap:wrap;justify-content:center}
.chip{border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 15px Figtree;padding:8px 16px;border-radius:999px;cursor:pointer}
.chip[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.count{color:var(--soft);font-size:14px;margin-left:auto}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:26px;padding:26px 0 56px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 6px 22px -16px #00000040;transition:transform .2s,box-shadow .2s}
.card:hover{transform:translateY(-3px);box-shadow:0 16px 36px -20px #0000005a}
.ph{aspect-ratio:1/1.08;background:#f3ece6;position:relative}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph.small img{object-fit:contain;padding:22px;background:#f7f1ec}
.card.taken .ph img{opacity:.5;filter:grayscale(.5)}
.badge{position:absolute;top:12px;left:12px;background:var(--taken);color:#fff;font:700 13px Figtree;padding:5px 12px;border-radius:999px;box-shadow:0 2px 8px #0003}
.body{padding:15px 16px 17px;display:flex;flex-direction:column;gap:9px;flex:1}
.t{font-family:Fraunces,serif;font-weight:600;font-size:19px;line-height:1.22}
.meta{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:auto}
.shop{font-size:13px;color:var(--soft);background:#f4ece6;padding:3px 10px;border-radius:999px}
.row{display:flex;gap:8px;margin-top:4px}
.btn{flex:1;border:0;border-radius:11px;padding:11px;font:700 15px Figtree;cursor:pointer;text-decoration:none;text-align:center;display:flex;align-items:center;justify-content:center}
.res{background:var(--accent);color:#fff}.res:hover{filter:brightness(1.05)}
.look{background:#f1e8e2;color:var(--ink)}
.card.taken .res{background:var(--taken);pointer-events:none;opacity:.8}
footer{text-align:center;color:var(--soft);font-size:14px;padding:26px 18px 50px;line-height:1.7}
footer a{color:var(--accent)}
.note{max-width:660px;margin:0 auto 6px;color:var(--soft);font-size:14.5px;text-align:center}
</style></head><body>
<header>
<div class="dove">\U0001FD05\U0001F90D</div>
<div class="eyebrow">Zur Geburt &middot; 18.3.2027</div>
<h1>Babywunschliste</h1>
<div class="sub">Anna &amp; Ilya &middot; Berlin</div>
<p class="lead">Sucht euch ein Geschenk aus und klickt auf <b>Reservieren</b> &mdash; ihr landet auf unserer Wunschzettel-Liste und tragt euch dort ein. So sieht jeder, was schon vergeben ist. Danke von Herzen! \u2764\ufe0f</p>
</header>
<div class="bar"><div class="wrap">
<button class="chip" data-f="all" aria-pressed="true">Alle</button>
<button class="chip" data-f="free">Noch frei</button>
<button class="chip" data-f="taken">Schon vergeben</button>
<span class="count" id="count"></span>
</div></div>
<div class="wrap"><p class="note">Der Status &bdquo;vergeben&ldquo; wird regelmäßig vom Wunschzettel übernommen &mdash; Stand: __UPD__.</p><div class="grid" id="grid"></div></div>
<footer>Mit Liebe gemacht \u2764\ufe0f &middot; Reservieren &amp; Status laufen über <a href="__WZ__" target="_blank" rel="noopener">unseren Wunschzettel</a>.</footer>
<script>
const ITEMS=__ITEMS__;const WZ="__WZ__";
const grid=document.getElementById('grid');let filter="all";
function render(){let free=0,taken=0;grid.innerHTML="";
 ITEMS.forEach((it)=>{const tk=it.reserved;tk?taken++:free++;
  if(filter=="free"&&tk)return;if(filter=="taken"&&!tk)return;
  const c=document.createElement('div');c.className='card'+(tk?' taken':'');
  c.innerHTML=`<div class="ph${it.small?' small':''}">${tk?'<span class="badge">Vergeben</span>':''}<img loading="lazy" src="${it.img}" alt=""></div>
   <div class="body"><div class="t">${it.t}</div>
   <div class="meta"><span class="shop">${it.shop||'Shop'}</span></div>
   <div class="row">
     <a class="btn res" href="${tk?'#':WZ}" ${tk?'':'target="_blank" rel="noopener"'}>${tk?'Vergeben':'Reservieren'}</a>
     ${it.url?`<a class="btn look" href="${it.url}" target="_blank" rel="noopener">Ansehen</a>`:''}
   </div></div>`;
  grid.appendChild(c);});
 document.getElementById('count').textContent=`${free} frei \u00b7 ${taken} vergeben \u00b7 ${ITEMS.length} gesamt`;}
document.querySelectorAll('.chip').forEach(b=>b.onclick=()=>{filter=b.dataset.f;document.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x==b));render();});
render();
</script></body></html>"""
out=(tpl.replace("__ITEMS__", json.dumps(data, ensure_ascii=False))
        .replace("__WZ__", WZ).replace("__UPD__", updated))
open(os.path.join(HERE,"index.html"),"w").write(out)
print("wrote index.html,", len(data), "items,", sum(1 for d in data if d['reserved']), "reserved")
