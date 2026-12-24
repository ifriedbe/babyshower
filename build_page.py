#!/usr/bin/env python3
"""Build the baby-shower registry page (Variant B) with DE/EN/RU toggle."""
import json, os, datetime
HERE=os.path.expanduser("~/babyshower")
WZ="https://www.wunschzettel.de/Babywunschlist-Anna-und-Ilya"
items=json.load(open(os.path.join(HERE,"items.json")))
tr=json.load(open(os.path.join(HERE,"translations.json")))
def titles(t):
    e=tr.get(t,{}); return {"de":t,"en":e.get("en",t),"ru":e.get("ru",t)}
data=[{"t":titles(it["title"]),"img":"images/"+it["local"],"url":it.get("url",""),
       "shop":it.get("shop",""),"small":bool(it.get("thumb_only")),
       "reserved":bool(it.get("reserved"))} for it in items if it.get("local")]
updated=datetime.datetime.now().strftime("%d.%m.%Y, %H:%M")

UI={
 "de":{"eyebrow":"Zur Geburt · 18.3.2027","h1":"Babywunschliste","sub":"Anna & Ilya · Berlin",
  "lead":"Sucht euch ein Geschenk aus und klickt auf <b>Reservieren</b> — ihr landet auf unserer Wunschzettel-Liste und tragt euch dort ein. So sieht jeder, was schon vergeben ist. Danke von Herzen! \u2764\ufe0f",
  "all":"Alle","free":"Noch frei","taken":"Schon vergeben",
  "count":"{f} frei · {t} vergeben · {n} gesamt",
  "note":"Der Status „vergeben“ wird regelmäßig vom Wunschzettel übernommen — Stand: "+updated+".",
  "reserve":"Reservieren","isTaken":"Vergeben","view":"Ansehen","badge":"Vergeben",
  "foot":"Mit Liebe gemacht \u2764\ufe0f · Reservieren & Status laufen über unseren Wunschzettel."},
 "en":{"eyebrow":"For the birth · 18 Mar 2027","h1":"Baby Wish List","sub":"Anna & Ilya · Berlin",
  "lead":"Pick a gift you like and tap <b>Reserve</b> — you'll go to our wishlist and sign up there, so everyone can see what's already taken. Thank you from the heart! \u2764\ufe0f",
  "all":"All","free":"Available","taken":"Taken",
  "count":"{f} free · {t} taken · {n} total",
  "note":"The “taken” status is synced from the wishlist regularly — as of "+updated+".",
  "reserve":"Reserve","isTaken":"Taken","view":"View","badge":"Taken",
  "foot":"Made with love \u2764\ufe0f · Reserving & status run via our wishlist."},
 "ru":{"eyebrow":"К рождению · 18.03.2027","h1":"Список подарков малышу","sub":"Anna & Ilya · Берлин",
  "lead":"Выберите подарок и нажмите <b>«Зарезервировать»</b> — вы перейдёте в наш список и отметитесь там, чтобы все видели, что уже занято. Спасибо от всего сердца! \u2764\ufe0f",
  "all":"Все","free":"Свободно","taken":"Занято",
  "count":"{f} свободно · {t} занято · {n} всего",
  "note":"Статус «занято» регулярно берётся из списка — по состоянию на "+updated+".",
  "reserve":"Зарезервировать","isTaken":"Занято","view":"Посмотреть","badge":"Занято",
  "foot":"Сделано с любовью \u2764\ufe0f · Бронь и статус — через наш список."},
}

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
header{text-align:center;padding:52px 18px 22px;background:radial-gradient(120% 90% at 50% -10%,#fff 0,var(--bg) 60%);position:relative}
.langs{position:absolute;top:16px;right:16px;display:flex;gap:4px}
.lang{border:1px solid var(--line);background:var(--card);color:var(--soft);font:700 13px Figtree;padding:6px 10px;border-radius:9px;cursor:pointer}
.lang[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.eyebrow{letter-spacing:.3em;text-transform:uppercase;font-size:13px;color:var(--accent);font-weight:700}
h1{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:clamp(32px,6vw,60px);margin:.18em 0 .1em;line-height:1.03}
.sub{color:var(--soft);font-size:18px}.dove{font-size:40px}
.lead{max-width:620px;margin:14px auto 0;font-size:16px;color:var(--soft)}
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
.card.taken .res{background:var(--taken);pointer-events:none;opacity:.85}
footer{text-align:center;color:var(--soft);font-size:14px;padding:26px 18px 50px;line-height:1.7}
.note{max-width:680px;margin:0 auto 6px;color:var(--soft);font-size:14.5px;text-align:center}
</style></head><body>
<header>
<div class="langs">
 <button class="lang" data-l="de">DE</button><button class="lang" data-l="en">EN</button><button class="lang" data-l="ru">RU</button>
</div>
<div class="dove">\U0001FD05\U0001F90D</div>
<div class="eyebrow" id="eyebrow"></div>
<h1 id="h1"></h1>
<div class="sub" id="sub"></div>
<p class="lead" id="lead"></p>
</header>
<div class="bar"><div class="wrap">
<button class="chip" data-f="all" aria-pressed="true" id="c_all"></button>
<button class="chip" data-f="free" id="c_free"></button>
<button class="chip" data-f="taken" id="c_taken"></button>
<span class="count" id="count"></span>
</div></div>
<div class="wrap"><p class="note" id="note"></p><div class="grid" id="grid"></div></div>
<footer id="foot"></footer>
<script>
const ITEMS=__ITEMS__;const WZ="__WZ__";const UI=__UI__;
let L=localStorage.getItem("bwlLang")||((navigator.language||"de").slice(0,2));if(!UI[L])L="de";
let filter="all";
function applyLang(){const u=UI[L];
 document.documentElement.lang=L;
 eyebrow.textContent=u.eyebrow;h1.textContent=u.h1;sub.textContent=u.sub;lead.innerHTML=u.lead;
 c_all.textContent=u.all;c_free.textContent=u.free;c_taken.textContent=u.taken;note.textContent=u.note;foot.textContent=u.foot;
 document.querySelectorAll('.lang').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l==L));
 render();}
function render(){const u=UI[L];let free=0,taken=0;grid.innerHTML="";
 ITEMS.forEach((it)=>{const tk=it.reserved;tk?taken++:free++;
  if(filter=="free"&&tk)return;if(filter=="taken"&&!tk)return;
  const c=document.createElement('div');c.className='card'+(tk?' taken':'');
  c.innerHTML=`<div class="ph${it.small?' small':''}">${tk?`<span class="badge">${u.badge}</span>`:''}<img loading="lazy" src="${it.img}" alt=""></div>
   <div class="body"><div class="t">${it.t[L]||it.t.de}</div>
   <div class="meta"><span class="shop">${it.shop||'Shop'}</span></div>
   <div class="row">
     <a class="btn res" href="${tk?'#':WZ}" ${tk?'':'target="_blank" rel="noopener"'}>${tk?u.isTaken:u.reserve}</a>
     ${it.url?`<a class="btn look" href="${it.url}" target="_blank" rel="noopener">${u.view}</a>`:''}
   </div></div>`;
  grid.appendChild(c);});
 count.textContent=u.count.replace("{f}",free).replace("{t}",taken).replace("{n}",ITEMS.length);}
document.querySelectorAll('.chip').forEach(b=>b.onclick=()=>{filter=b.dataset.f;document.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x==b));render();});
document.querySelectorAll('.lang').forEach(b=>b.onclick=()=>{L=b.dataset.l;localStorage.setItem("bwlLang",L);applyLang();});
applyLang();
</script></body></html>"""
out=(tpl.replace("__ITEMS__", json.dumps(data, ensure_ascii=False))
        .replace("__UI__", json.dumps(UI, ensure_ascii=False))
        .replace("__WZ__", WZ))
open(os.path.join(HERE,"index.html"),"w").write(out)
print("wrote index.html,", len(data), "items,", sum(1 for d in data if d['reserved']), "reserved · langs DE/EN/RU")
