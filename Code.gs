/**
 * Babywunschliste backend (Google Apps Script, bound to a Google Sheet).
 * - Items live in sheet "Items"  -> add/remove gifts by editing that sheet (your account).
 * - Reservations live in sheet "Reservations".
 * - Guests reserve on the website; you (ADMIN_EMAIL) get name+email, the guest gets a short confirm.
 * Everything goes through doGet + JSONP so the GitHub Pages site can talk to it without CORS issues.
 *
 * SETUP (one time, ~5 min):
 *  1. Create a Google Sheet (any name) while logged in as gromadchuka@gmail.com.
 *  2. Extensions -> Apps Script. Delete the sample, paste THIS file. Save.
 *  3. Deploy -> New deployment -> type "Web app".
 *       Execute as: Me (gromadchuka@gmail.com)
 *       Who has access: Anyone
 *     Deploy -> Authorize access -> allow (Gmail + Sheets).
 *  4. Copy the Web app URL (ends with /exec) and send it to Claude.
 * To add/remove gifts later: just edit the "Items" sheet (leave "id" blank for new rows).
 */
var ADMIN_EMAIL = "gromadchuka@gmail.com";
var SITE_URL = "https://ifriedbe.github.io/babyshower/";
var SEED = [{"title_de": "Babydecke Baumwolle", "title_en": "Cotton baby blanket", "title_ru": "Хлопковое детское одеяло", "image": "https://ifriedbe.github.io/babyshower/images/00.jpg", "link": "https://amzn.eu/d/00YgtpX6", "shop": "amzn.eu"}, {"title_de": "Langarmbodys Gr.56", "title_en": "Long-sleeve bodysuits, size 56", "title_ru": "Боди с длинным рукавом, р. 56", "image": "https://ifriedbe.github.io/babyshower/images/01.jpg", "link": "https://www.c-and-a.com/de/de/shop/multipack-5er-teddybaer-baby-wickelbody-2265231/1", "shop": "www.c-and-a.com"}, {"title_de": "Langarmbodys Gr. 62", "title_en": "Long-sleeve bodysuits, size 62", "title_ru": "Боди с длинным рукавом, р. 62", "image": "https://ifriedbe.github.io/babyshower/images/02.jpg", "link": "https://www.c-and-a.com/de/de/shop/multipack-5er-dino-baby-body-2263682/1", "shop": "www.c-and-a.com"}, {"title_de": "Strampler Gr. 56/62", "title_en": "Rompers, size 56/62", "title_ru": "Ромперы (слипы), р. 56/62", "image": "https://ifriedbe.github.io/babyshower/images/03.jpg", "link": "https://amzn.eu/d/0iq8tZ40", "shop": "amzn.eu"}, {"title_de": "Strampler Gr. 56", "title_en": "Rompers, size 56", "title_ru": "Ромперы (слипы), р. 56", "image": "https://ifriedbe.github.io/babyshower/images/04.jpg", "link": "https://click.linksynergy.com/deeplink?id=9NsFwmltLRI&mid=53085&murl=https://www.next.de/de/style/su949536/w08626&u1=de", "shop": "www.next.de"}, {"title_de": "Babyhose Gr. 62", "title_en": "Baby trousers, size 62", "title_ru": "Детские штанишки, р. 62", "image": "https://ifriedbe.github.io/babyshower/images/05.jpg", "link": "https://amzn.eu/d/0bTzdwbf", "shop": "amzn.eu"}, {"title_de": "Babyhose Gr. 56", "title_en": "Baby trousers, size 56", "title_ru": "Детские штанишки, р. 56", "image": "https://ifriedbe.github.io/babyshower/images/06.jpg", "link": "https://amzn.eu/d/0aJdKoJ0", "shop": "amzn.eu"}, {"title_de": "Söckchen Gr. 14-15", "title_en": "Socks, size 14-15", "title_ru": "Носочки, р. 14–15", "image": "https://ifriedbe.github.io/babyshower/images/07.jpg", "link": "https://www.c-and-a.com/de/de/shop/multipack-3er-baerchen-erstlings-socken-mit-motiv-2265416/1", "shop": "www.c-and-a.com"}, {"title_de": "Söckchen Gr. 12-13", "title_en": "Socks, size 12-13", "title_ru": "Носочки, р. 12–13", "image": "https://ifriedbe.github.io/babyshower/images/08.jpg", "link": "https://www.c-and-a.com/de/de/shop/multipack-3er-dino-erstlings-socken-mit-motiv-2265417/1", "shop": "www.c-and-a.com"}, {"title_de": "Mütze aus Bio-Wolle und Seide, grün, Gr. 38/39", "title_en": "Organic wool & silk hat, green, size 38/39", "title_ru": "Шапочка из органической шерсти и шёлка, зелёная, р. 38/39", "image": "https://ifriedbe.github.io/babyshower/images/09.jpg", "link": "https://www.dm.de/p/d/1611685/alana-muetze-aus-bio-wolle-und-seide-gruen-gr-38-39?appPageType=productdetails&appProductId=1611685&utm_medium=app&utm_source=dm&utm_campaign=pdsteilen&utm_content=laufend", "shop": "www.dm.de"}, {"title_de": "Mütze Gr. 56", "title_en": "Hat, size 56", "title_ru": "Шапочка, р. 56", "image": "https://ifriedbe.github.io/babyshower/images/10.jpg", "link": "https://www.c-and-a.com/de/de/shop/multipack-2er-igel-baby-muetze-2264935/1?utm_source=google&utm_medium=psm&utm_campaign=de-psm-pmax&utm_term={}&utm_content=psm-pmax&gad_source=1&gad_campaignid=20104855669&gbraid=0AAAAAD8hDUfD1cyY7vW7724J6fM86Xrd8&gclid=Cj0KCQiAorPZBhDGARIsALE1dIa-oL7fGKkm3544TVy8f9FeV09OXNL2ANRPM5Hm-NxiGmxgF73PRLMaAmMyEALw_wcB", "shop": "www.c-and-a.com"}, {"title_de": "Fleeceoverall Gr. 62", "title_en": "Fleece overall, size 62", "title_ru": "Флисовый комбинезон, р. 62", "image": "https://ifriedbe.github.io/babyshower/images/11.jpg", "link": "https://www2.hm.com/de_de/productpage.1131072010.html?utm_source=google&utm_medium=cpc&utm_campaign=mkt_de|mpl_google|lng_ger|atc_activity|ity_competitors|obj_omni-sales|cpt_shopping|dct_kids|mi_degu06gp3aa5|ftx_all&utm_term=&gad_source=1&gad_campaignid=13463819933&gbraid=0AAAAADvrmzQ9MXPKevXbNrHDMckHtbC9f&gclid=Cj0KCQiAorPZBhDGARIsALE1dIbv33qXIYChKbYzXJH81Hh9ZeGgyjlvEGbT9ti54oRSzKNiFrO8CpQaAowvEALw_wcB", "shop": "www2.hm.com"}, {"title_de": "Strickjacke Gr. 56", "title_en": "Knit cardigan, size 56", "title_ru": "Вязаная кофточка, р. 56", "image": "https://ifriedbe.github.io/babyshower/images/12.jpg", "link": "https://www.c-and-a.com/de/de/shop/pilz-baby-strickjacke-2259714/1", "shop": "www.c-and-a.com"}, {"title_de": "Schlafsack 2.5 TOG", "title_en": "Sleeping bag, 2.5 TOG", "title_ru": "Спальный мешок, 2.5 TOG", "image": "https://ifriedbe.github.io/babyshower/images/13.jpg", "link": "https://amzn.eu/d/04tLuCzD", "shop": "amzn.eu"}, {"title_de": "Schlafsack Baby 1.5 TOG", "title_en": "Baby sleeping bag, 1.5 TOG", "title_ru": "Детский спальный мешок, 1.5 TOG", "image": "https://ifriedbe.github.io/babyshower/images/14.jpg", "link": "https://amzn.eu/d/0gYAnAA1", "shop": "amzn.eu"}, {"title_de": "Kuscheldecke", "title_en": "Cuddle blanket", "title_ru": "Плед-обнимашка", "image": "https://ifriedbe.github.io/babyshower/images/15.jpg", "link": "https://www.c-and-a.com/de/de/shop/robbe-und-eisbaer-baby-decke-85-x-100-cm-2261972/1", "shop": "www.c-and-a.com"}, {"title_de": "Musselin-Tuch", "title_en": "Muslin cloth", "title_ru": "Муслиновая пелёнка", "image": "https://ifriedbe.github.io/babyshower/images/16.jpg", "link": "https://www.c-and-a.com/de/de/shop/multipack-3er-waldtiere-baby-musselin-tuch-2257389/1", "shop": "www.c-and-a.com"}, {"title_de": "Mullwindelntuch", "title_en": "Muslin nappy cloth", "title_ru": "Марлевые пелёнки", "image": "https://ifriedbe.github.io/babyshower/images/17.jpg", "link": "https://www.dm.de/applink/p/d/3117725/babylove-mulltuecher-creme-rot?appPageType=productdetails&appProductId=3117725&utm_medium=app&utm_source=dm&utm_campaign=pdsteilen&utm_content=laufend", "shop": "www.dm.de"}, {"title_de": "Wasserdichte Wickelunterlagen", "title_en": "Waterproof changing pads", "title_ru": "Непромокаемые пелёнки-подкладки", "image": "https://ifriedbe.github.io/babyshower/images/18.jpg", "link": "https://amzn.eu/d/00rmBLpB", "shop": "amzn.eu"}, {"title_de": "Wickelauflage", "title_en": "Changing mat", "title_ru": "Пеленальный матрасик", "image": "https://ifriedbe.github.io/babyshower/images/19.jpg", "link": "https://amzn.eu/d/01SUltbF", "shop": "amzn.eu"}, {"title_de": "Matratzenschoner", "title_en": "Mattress protector", "title_ru": "Защитный наматрасник", "image": "https://ifriedbe.github.io/babyshower/images/20.jpg", "link": "https://amzn.eu/d/0jifSyNc", "shop": "amzn.eu"}, {"title_de": "Spannbettlaken 50×90", "title_en": "Fitted sheet 50×90", "title_ru": "Простыня на резинке 50×90", "image": "https://ifriedbe.github.io/babyshower/images/21.jpg", "link": "https://amzn.eu/d/01TK4s9J", "shop": "amzn.eu"}, {"title_de": "Badewanne", "title_en": "Baby bathtub", "title_ru": "Ванночка для купания", "image": "https://ifriedbe.github.io/babyshower/images/22.jpg", "link": "https://amzn.eu/d/0fY1v3PH", "shop": "amzn.eu"}, {"title_de": "Babyhandtuch", "title_en": "Baby towel", "title_ru": "Детское полотенце", "image": "https://ifriedbe.github.io/babyshower/images/23.jpg", "link": "https://amzn.eu/d/026U5qeC", "shop": "amzn.eu"}, {"title_de": "Philips AVENT DECT-Audio-Babyphone, Gegensprechfunktion, störungsfrei, 330 Meter Reichweite, 24 Stunden Akkulaufzeit, Smart ECO-Modus, Nachtlicht, SCD503/26", "title_en": "Philips AVENT audio baby monitor (SCD503/26)", "title_ru": "Радионяня Philips AVENT (аудио, SCD503/26)", "image": "https://ifriedbe.github.io/babyshower/images/24.jpg", "link": "https://amzn.eu/d/0cYCIlu7", "shop": "amzn.eu"}, {"title_de": "KIDUKU® 3 in 1 Kinderwagen XXL Set inkl. Babywanne Buggy Auto-Babyschale | Kombikinderwagen Komplettset mit Sportsitz Fußsack Vollgummireifen Wickeltasche Handwärmer Regenschutz Kindertisch ECE R129", "title_en": "KIDUKU 3-in-1 pram set (carrycot + buggy + car seat)", "title_ru": "Коляска KIDUKU 3-в-1 (люлька + прогулка + автокресло)", "image": "https://ifriedbe.github.io/babyshower/images/25.jpg", "link": "https://amzn.eu/d/08TrsfZP", "shop": "amzn.eu"}, {"title_de": "Laleni Tragetuch Baby neugeboren bis 15 kg aus weicher Baumwolle - Babytrage Neugeborene ab Geburt - OEKO-TEX zertifiziertes Tragetuch Kleinkind - Wickeltuch Baby 5,10 m Länge - Baby Wrap in Rose.", "title_en": "Laleni baby wrap carrier (cotton, rose)", "title_ru": "Слинг-шарф Laleni (хлопок, розовый)", "image": "https://ifriedbe.github.io/babyshower/images/26.jpg", "link": "https://amzn.eu/d/03VxvRlQ", "shop": "amzn.eu"}, {"title_de": "Flaschenwärmer", "title_en": "Bottle warmer", "title_ru": "Подогреватель бутылочек", "image": "https://ifriedbe.github.io/babyshower/images/27.jpg", "link": "https://amzn.eu/d/072YmzED", "shop": "amzn.eu"}, {"title_de": "Fleeceoverall Gr. 56", "title_en": "Fleece overall, size 56", "title_ru": "Флисовый комбинезон, р. 56", "image": "https://ifriedbe.github.io/babyshower/images/28.jpg", "link": "https://www2.hm.com/de_de/productpage.1354914002.html", "shop": "www2.hm.com"}];

function sheet_(name, headers) {
  var ss = SpreadsheetApp.getActive();
  var sh = ss.getSheetByName(name);
  if (!sh) { sh = ss.insertSheet(name); sh.appendRow(headers); }
  return sh;
}
function itemsSheet_() {
  var sh = sheet_("Items", ["id","title_de","title_en","title_ru","image","link","shop","active"]);
  if (sh.getLastRow() < 2) {  // seed once
    SEED.forEach(function(it, i) {
      sh.appendRow([i+1, it.title_de, it.title_en||"", it.title_ru||"", it.image||"", it.link||"", it.shop||"", "yes"]);
    });
  }
  return sh;
}
function resSheet_() { return sheet_("Reservations", ["id","name","email","at"]); }

function readItems_() {
  var sh = itemsSheet_(), v = sh.getDataRange().getValues(), out = [], maxid = 0, dirty = false;
  for (var r = 1; r < v.length; r++) {
    var row = v[r]; if (!row[1]) continue;                 // no title -> skip
    if (String(row[7]).toLowerCase() === "no") continue;   // active = no -> hidden
    var id = row[0];
    if (!id) { maxid = Math.max(maxid, nextId_(v)); id = ++maxid; sh.getRange(r+1,1).setValue(id); dirty = true; }
    else maxid = Math.max(maxid, Number(id));
    out.push({id:String(id), de:row[1], en:row[2]||row[1], ru:row[3]||row[1], image:row[4], link:row[5], shop:row[6]});
  }
  return out;
}
function nextId_(v){ var m=0; for(var r=1;r<v.length;r++){var n=Number(v[r][0]); if(n>m)m=n;} return m; }

function readRes_() {
  var v = resSheet_().getDataRange().getValues(), map = {};
  for (var r = 1; r < v.length; r++) if (v[r][0] !== "") map[String(v[r][0])] = {name:v[r][1], email:v[r][2], at:v[r][3]};
  return map;
}

function out_(cb, obj) {
  var body = JSON.stringify(obj);
  if (cb) return ContentService.createTextOutput(cb + "(" + body + ")").setMimeType(ContentService.MimeType.JAVASCRIPT);
  return ContentService.createTextOutput(body).setMimeType(ContentService.MimeType.JSON);
}

function doGet(e) {
  var p = e.parameter, cb = p.callback, action = p.action || "list";
  var lock = LockService.getScriptLock();
  try {
    if (action === "list") {
      var items = readItems_(), res = readRes_(), pub = {};
      Object.keys(res).forEach(function(k){ pub[k] = {name: res[k].name}; });   // hide emails publicly
      return out_(cb, {ok:true, items: items, reservations: pub});
    }
    lock.waitLock(8000);
    if (action === "reserve") {
      var id = String(p.id||""), name=(p.name||"").trim(), email=(p.email||"").trim();
      if (!id || !name || !email) return out_(cb, {ok:false, reason:"missing"});
      var res = readRes_();
      if (res[id]) return out_(cb, {ok:false, reason:"taken", by: res[id].name});
      var item = readItems_().filter(function(x){return x.id===id;})[0];
      var title = item ? item.de : ("#"+id);
      resSheet_().appendRow([id, name, email, new Date()]);
      sendMails_(name, email, title, item);
      return out_(cb, {ok:true});
    }
    if (action === "unreserve") {
      var id2=String(p.id||""), email2=(p.email||"").trim().toLowerCase();
      var sh=resSheet_(), v=sh.getDataRange().getValues();
      for (var r=v.length-1; r>=1; r--) {
        if (String(v[r][0])===id2 && (!email2 || String(v[r][2]).trim().toLowerCase()===email2)) { sh.deleteRow(r+1); return out_(cb,{ok:true}); }
      }
      return out_(cb, {ok:false, reason:"notfound"});
    }
    return out_(cb, {ok:false, reason:"unknown"});
  } catch (err) {
    return out_(cb, {ok:false, reason:String(err)});
  } finally { try{lock.releaseLock();}catch(e2){} }
}

function sendMails_(name, email, title, item) {
  var link = SITE_URL;
  try {
    MailApp.sendEmail({to: ADMIN_EMAIL,
      subject: "🎁 Reserviert: " + title,
      htmlBody: "<p><b>" + esc_(name) + "</b> (" + esc_(email) + ") hat reserviert:</p>" +
                "<p style='font-size:17px'><b>" + esc_(title) + "</b></p>" +
                (item && item.link ? "<p><a href='" + item.link + "'>Zum Artikel</a></p>" : "") +
                "<p><a href='" + link + "'>Zur Wunschliste</a></p>"});
  } catch (e) {}
  try {
    MailApp.sendEmail({to: email,
      subject: "Danke! Deine Reservierung ist bestätigt 🎁 / Reservation confirmed",
      htmlBody: "<p>Hallo " + esc_(name) + ",</p>" +
                "<p>du hast reserviert / you reserved: <b>" + esc_(title) + "</b>.</p>" +
                "<p>Vielen Dank von Anna &amp; Ilya! ❤️<br><span style='color:#888'>Thank you so much — Anna &amp; Ilya.</span></p>" +
                "<p><a href='" + link + "'>Babywunschliste</a></p>"});
  } catch (e) {}
}
function esc_(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;"); }
