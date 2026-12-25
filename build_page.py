#!/usr/bin/env python3
"""Baby-shower registry page: on-site reservations via Apps Script (JSONP), DE/EN/RU/UK.
If API_URL is empty, the page still works and 'Reservieren' falls back to the wunschzettel."""
import json, os, datetime
HERE=os.path.expanduser("~/babyshower")
WZ="https://www.wunschzettel.de/Babywunschlist-Anna-und-Ilya"
API_URL="https://script.google.com/macros/s/AKfycbxfVd6X35cED2Kx5Fl5-RARMe2mLQeAQ3HHKnqpfWsPsdT9vE0I0rmOFg4HQ8E9qTb7FA/exec"  # <-- paste the Apps Script /exec URL here (then rebuild) to turn on on-site reservations
items=json.load(open(os.path.join(HERE,"items.json")))
tr=json.load(open(os.path.join(HERE,"translations.json")))
def ttl(t):
    e=tr.get(t,{}); return {"de":t,"en":e.get("en",t),"ru":e.get("ru",t),"uk":e.get("uk",t)}
data=[{"id":str(i),"t":ttl(it["title"]),"img":"images/"+it["local"],"url":it.get("url",""),
       "shop":it.get("shop",""),"small":bool(it.get("thumb_only"))}
      for i,it in enumerate(it for it in items if it.get("local"))]

U={
 "de":{"eyebrow":"Zur Geburt · 18.3.2027","h1":"Babywunschliste","sub":"Anna & Ilya · Berlin",
  "lead":"Sucht euch ein Geschenk aus und reserviert es direkt hier. So sieht jeder, was schon vergeben ist. Danke von Herzen! \u2764\ufe0f",
  "all":"Alle","free":"Noch frei","taken":"Schon vergeben","count":"{f} frei · {t} vergeben · {n} gesamt",
  "reserve":"Reservieren","isTaken":"Vergeben","view":"Ansehen","badge":"Vergeben","by":"reserviert von",
  "mTitle":"Geschenk reservieren","mName":"Dein Name","mMail":"Deine E-Mail","mLang":"Sprache der Bestätigung","mSend":"Reservieren","mCancel":"Abbrechen",
  "mHint":"Anna bekommt eine Benachrichtigung, du eine kurze Bestätigung per E-Mail.",
  "okMsg":"Danke! Reservierung bestätigt \u2764\ufe0f","takenMsg":"Oje, gerade eben reserviert.","mailBad":"Bitte eine gültige E-Mail eingeben.",
  "release":"Doch freigeben?","releaseAsk":"E-Mail, mit der du reserviert hast:","foot":"Mit Liebe gemacht \u2764\ufe0f"},
 "en":{"eyebrow":"For the birth · 18 Mar 2027","h1":"Baby Wish List","sub":"Anna & Ilya · Berlin",
  "lead":"Pick a gift and reserve it right here. Everyone can see what's already taken. Thank you from the heart! \u2764\ufe0f",
  "all":"All","free":"Available","taken":"Taken","count":"{f} free · {t} taken · {n} total",
  "reserve":"Reserve","isTaken":"Taken","view":"View","badge":"Taken","by":"reserved by",
  "mTitle":"Reserve a gift","mName":"Your name","mMail":"Your email","mLang":"Confirmation email language","mSend":"Reserve","mCancel":"Cancel",
  "mHint":"Anna gets a notification, you get a short confirmation by email.",
  "okMsg":"Thank you! Reservation confirmed \u2764\ufe0f","takenMsg":"Oh no, just reserved by someone else.","mailBad":"Please enter a valid email.",
  "release":"Release it?","releaseAsk":"The email you reserved with:","foot":"Made with love \u2764\ufe0f"},
 "ru":{"eyebrow":"К рождению · 18.03.2027","h1":"Список подарков малышу","sub":"Anna & Ilya · Берлин",
  "lead":"Выберите подарок и зарезервируйте прямо здесь. Все видят, что уже занято. Спасибо от всего сердца! \u2764\ufe0f",
  "all":"Все","free":"Свободно","taken":"Занято","count":"{f} свободно · {t} занято · {n} всего",
  "reserve":"Зарезервировать","isTaken":"Занято","view":"Посмотреть","badge":"Занято","by":"зарезервировал(а)",
  "mTitle":"Зарезервировать подарок","mName":"Ваше имя","mMail":"Ваша почта","mLang":"Язык письма-подтверждения","mSend":"Зарезервировать","mCancel":"Отмена",
  "mHint":"Анне придёт уведомление, вам — короткое подтверждение на почту.",
  "okMsg":"Спасибо! Бронь подтверждена \u2764\ufe0f","takenMsg":"Увы, только что заняли.","mailBad":"Введите корректную почту.",
  "release":"Снять бронь?","releaseAsk":"Почта, с которой вы бронировали:","foot":"Сделано с любовью \u2764\ufe0f"},
 "uk":{"eyebrow":"До народження · 18.03.2027","h1":"Список подарунків для малюка","sub":"Anna & Ilya · Берлін",
  "lead":"Оберіть подарунок і зарезервуйте його просто тут. Усі бачать, що вже зайнято. Дякуємо від щирого серця! \u2764\ufe0f",
  "all":"Усі","free":"Вільно","taken":"Зайнято","count":"{f} вільно · {t} зайнято · {n} усього",
  "reserve":"Зарезервувати","isTaken":"Зайнято","view":"Переглянути","badge":"Зайнято","by":"зарезервовано:",
  "mTitle":"Зарезервувати подарунок","mName":"Ваше ім’я","mMail":"Ваша ел. пошта","mLang":"Мова листа-підтвердження","mSend":"Зарезервувати","mCancel":"Скасувати",
  "mHint":"Анна отримає сповіщення, а ви — коротке підтвердження на пошту.",
  "okMsg":"Дякуємо! Бронювання підтверджено \u2764\ufe0f","takenMsg":"На жаль, це щойно зарезервували.","mailBad":"Введіть коректну адресу пошти.",
  "release":"Скасувати бронювання?","releaseAsk":"Пошта, з якою ви бронювали:","foot":"Зроблено з любов’ю \u2764\ufe0f"},
}

tpl=r"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Babywunschliste · Anna &amp; Ilya</title>
<meta property="og:title" content="Babywunschliste · Anna & Ilya">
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
.body{padding:15px 16px 17px;display:flex;flex-direction:column;gap:8px;flex:1}
.t{font-family:Fraunces,serif;font-weight:600;font-size:19px;line-height:1.22}
.who{font-size:14px;color:var(--taken);font-weight:600}
.meta{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:auto}
.shop{font-size:13px;color:var(--soft);background:#f4ece6;padding:3px 10px;border-radius:999px}
.row{display:flex;gap:8px;margin-top:4px}
.btn{flex:1;border:0;border-radius:11px;padding:11px;font:700 15px Figtree;cursor:pointer;text-decoration:none;text-align:center;display:flex;align-items:center;justify-content:center}
.res{background:var(--accent);color:#fff}.res:hover{filter:brightness(1.05)}
.look{background:#f1e8e2;color:var(--ink)}
.card.taken .res{background:var(--taken)}
.rel{font-size:12.5px;color:var(--soft);background:none;border:0;cursor:pointer;text-decoration:underline;padding:2px}
footer{text-align:center;color:var(--soft);font-size:14px;padding:26px 18px 50px}
.ov{position:fixed;inset:0;background:#2e272488;display:none;align-items:center;justify-content:center;z-index:20;padding:18px}
.ov.on{display:flex}
.modal{background:var(--card);border-radius:18px;max-width:380px;width:100%;padding:24px;box-shadow:0 30px 60px -20px #0007}
.modal h3{font-family:Fraunces,serif;margin:0 0 4px;font-size:22px}.modal .it{color:var(--accent);font-weight:700;margin-bottom:14px}
.modal label{display:block;font-size:14px;color:var(--soft);margin:10px 0 4px}
.modal input{width:100%;padding:11px;border:1px solid var(--line);border-radius:10px;font:16px Figtree;background:var(--bg)}
.mlang{display:flex;gap:6px;margin-top:4px}.mlbtn{flex:1;border:1px solid var(--line);background:var(--bg);color:var(--soft);font:700 14px Figtree;padding:8px;border-radius:9px;cursor:pointer}.mlbtn[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.modal .hint{font-size:13px;color:var(--soft);margin:12px 0 4px}
.mrow{display:flex;gap:8px;margin-top:16px}
.toast{position:fixed;left:50%;bottom:26px;transform:translateX(-50%);background:var(--ink);color:#fff;padding:12px 20px;border-radius:12px;z-index:30;opacity:0;transition:.3s;font-weight:600}
.toast.on{opacity:1}
</style></head><body>
<header>
<div class="langs"><button class="lang" data-l="de">DE</button><button class="lang" data-l="en">EN</button><button class="lang" data-l="ru">RU</button><button class="lang" data-l="uk">UA</button></div>
<div class="dove">🕊️🤍</div>
<div class="eyebrow" id="eyebrow"></div><h1 id="h1"></h1><div class="sub" id="sub"></div><p class="lead" id="lead"></p>
</header>
<div class="bar"><div class="wrap">
<button class="chip" data-f="all" aria-pressed="true" id="c_all"></button>
<button class="chip" data-f="free" id="c_free"></button>
<button class="chip" data-f="taken" id="c_taken"></button>
<span class="count" id="count"></span></div></div>
<div class="wrap"><div class="grid" id="grid"></div></div>
<footer id="foot"></footer>
<div class="ov" id="ov"><div class="modal">
 <h3 id="mTitle"></h3><div class="it" id="mItem"></div>
 <label id="lName"></label><input id="iName" autocomplete="name">
 <label id="lMail"></label><input id="iMail" type="email" autocomplete="email">
 <label id="lLang"></label>
 <div class="mlang" id="mLang"><button type="button" class="mlbtn" data-ml="de">DE</button><button type="button" class="mlbtn" data-ml="en">EN</button><button type="button" class="mlbtn" data-ml="ru">RU</button><button type="button" class="mlbtn" data-ml="uk">UA</button></div>
 <div class="hint" id="mHint"></div>
 <div class="mrow"><button class="btn look" id="mCancel"></button><button class="btn res" id="mSend"></button></div>
</div></div>
<div class="toast" id="toast"></div>
<script>
const UI=__UI__, API="__API__", WZ="__WZ__";
const UKT=__UKT__;             // German title -> Ukrainian (the Sheet's optional title_uk column wins)
let ITEMS=__ITEMS__;           // initial/fallback items (id,t,img,url,shop,small)
let RES={};                    // {id:{name}}
let L=localStorage.getItem("bwlLang")||((navigator.language||"de").slice(0,2)); if(!UI[L])L="de";
let filter="all", modalId=null, mailLang=L;
const $=id=>document.getElementById(id);
function setMailLang(x){mailLang=x;document.querySelectorAll(".mlbtn").forEach(b=>b.setAttribute("aria-pressed",b.dataset.ml==mailLang));}
function toast(m){const t=$("toast");t.textContent=m;t.classList.add("on");setTimeout(()=>t.classList.remove("on"),2600);}
function jsonp(params){return new Promise((res,rej)=>{if(!API){rej("noapi");return;}
 const cb="cb"+Math.random().toString(36).slice(2);const s=document.createElement("script");
 window[cb]=d=>{delete window[cb];s.remove();res(d);};
 s.onerror=()=>{delete window[cb];s.remove();rej("neterr");};
 s.src=API+"?callback="+cb+"&"+params+"&_="+Date.now();document.body.appendChild(s);});}
async function load(){ if(!API){applyLang();return;}
 try{const d=await jsonp("action=list");
  if(d&&d.ok){ if(d.items&&d.items.length) ITEMS=d.items.map(x=>({id:x.id,t:{de:x.de,en:x.en,ru:x.ru,uk:x.uk||UKT[x.de.trim()]||x.de},img:x.image,url:x.link,shop:x.shop,small:false}));
   RES=d.reservations||{}; } }catch(e){}
 applyLang();}
function applyLang(){const u=UI[L];document.documentElement.lang=L;
 ["eyebrow","h1","sub"].forEach(k=>$(k).textContent=u[k]);$("lead").innerHTML=u.lead;
 $("c_all").textContent=u.all;$("c_free").textContent=u.free;$("c_taken").textContent=u.taken;$("foot").innerHTML=u.foot;
 $("mTitle").textContent=u.mTitle;$("lName").textContent=u.mName;$("lMail").textContent=u.mMail;$("lLang").textContent=u.mLang;
 $("mHint").textContent=u.mHint;$("mCancel").textContent=u.mCancel;$("mSend").textContent=u.mSend;
 document.querySelectorAll(".lang").forEach(b=>b.setAttribute("aria-pressed",b.dataset.l==L));
 render();}
function render(){const u=UI[L];let free=0,taken=0;const g=$("grid");g.innerHTML="";
 ITEMS.forEach(it=>{const rv=RES[it.id];const tk=!!rv;tk?taken++:free++;
  if(filter=="free"&&tk)return;if(filter=="taken"&&!tk)return;
  const c=document.createElement("div");c.className="card"+(tk?" taken":"");
  let reserveBtn;
  if(tk) reserveBtn=`<span class="btn res">${u.isTaken}</span>`;
  else if(API) reserveBtn=`<button class="btn res" onclick="openModal('${it.id}')">${u.reserve}</button>`;
  else reserveBtn=`<a class="btn res" href="${WZ}" target="_blank" rel="noopener">${u.reserve}</a>`;
  c.innerHTML=`<div class="ph${it.small?' small':''}">${tk?`<span class="badge">${u.badge}</span>`:''}<img loading="lazy" src="${it.img}" alt=""></div>
   <div class="body"><div class="t">${it.t[L]||it.t.de}</div>
   ${tk?`<div class="who">✓ ${u.by} ${rv.name}</div>`:''}
   <div class="meta"><span class="shop">${it.shop||'Shop'}</span></div>
   <div class="row">${reserveBtn}${it.url?`<a class="btn look" href="${it.url}" target="_blank" rel="noopener">${u.view}</a>`:''}</div>
   ${tk&&API?`<button class="rel" onclick="release('${it.id}')">${u.release}</button>`:''}</div>`;
  g.appendChild(c);});
 $("count").textContent=u.count.replace("{f}",free).replace("{t}",taken).replace("{n}",ITEMS.length);}
function openModal(id){modalId=id;const it=ITEMS.find(x=>x.id==id);$("mItem").textContent=it?it.t[L]:"";$("iName").value="";$("iMail").value="";setMailLang(L);$("ov").classList.add("on");$("iName").focus();}
function closeModal(){$("ov").classList.remove("on");modalId=null;}
async function send(){const u=UI[L];const n=$("iName").value.trim(),e=$("iMail").value.trim();
 if(!n){$("iName").focus();return;} if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)){toast(u.mailBad);$("iMail").focus();return;}
 $("mSend").disabled=true;
 try{const d=await jsonp("action=reserve&id="+encodeURIComponent(modalId)+"&name="+encodeURIComponent(n)+"&email="+encodeURIComponent(e)+"&lang="+mailLang);
  if(d&&d.ok){closeModal();toast(u.okMsg);await load();}
  else if(d&&d.reason=="taken"){closeModal();toast(u.takenMsg);await load();}
  else toast("—");}catch(err){toast("—");}finally{$("mSend").disabled=false;}}
async function release(id){const u=UI[L];const e=prompt(u.releaseAsk);if(e===null)return;
 try{const d=await jsonp("action=unreserve&id="+encodeURIComponent(id)+"&email="+encodeURIComponent(e.trim()));await load();}catch(err){}}
document.querySelectorAll(".chip").forEach(b=>b.onclick=()=>{filter=b.dataset.f;document.querySelectorAll(".chip").forEach(x=>x.setAttribute("aria-pressed",x==b));render();});
document.querySelectorAll(".lang").forEach(b=>b.onclick=()=>{L=b.dataset.l;localStorage.setItem("bwlLang",L);applyLang();});
document.querySelectorAll(".mlbtn").forEach(b=>b.onclick=()=>setMailLang(b.dataset.ml));
$("mCancel").onclick=closeModal;$("mSend").onclick=send;$("ov").onclick=e=>{if(e.target==$("ov"))closeModal();};
load(); if(API) setInterval(load,25000);
</script></body></html>"""
out=(tpl.replace("__ITEMS__",json.dumps(data,ensure_ascii=False))
        .replace("__UKT__",json.dumps({k:v["uk"] for k,v in tr.items() if v.get("uk")},ensure_ascii=False))
        .replace("__UI__",json.dumps(U,ensure_ascii=False))
        .replace("__API__",API_URL).replace("__WZ__",WZ))
open(os.path.join(HERE,"index.html"),"w").write(out)
print("wrote index.html,",len(data),"items · API:",("set" if API_URL else "NOT set (wunschzettel fallback)"))
