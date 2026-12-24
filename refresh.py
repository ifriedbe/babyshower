#!/usr/bin/env python3
"""Re-scrape the wunschzettel, update reserved flags + any new items, rebuild, push.
Run by launchd periodically. Uses real Chrome (passes Cloudflare)."""
import json, re, html, subprocess, urllib.request, os, sys, datetime
HERE=os.path.expanduser("~/babyshower"); IMG=os.path.join(HERE,"images")
WZ="https://www.wunschzettel.de/Babywunschlist-Anna-und-Ilya"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
def log(*a): print(datetime.datetime.now().strftime("%F %T"),*a); sys.stdout.flush()

def dom(url,budget=12000):
    try:
        p=subprocess.run([CH,"--headless=new","--disable-gpu","--no-sandbox","--user-agent="+UA,
                          "--virtual-time-budget=%d"%budget,"--dump-dom",url],capture_output=True,text=True,timeout=60)
        return p.stdout or ""
    except Exception as e: log("dom err",e); return ""

def scrape_wz():
    t=dom(WZ)
    if "item-list-item" not in t: log("WZ scrape failed / empty"); return None
    out=[]
    for b in re.split(r'item-list-item', t)[1:]:
        title=re.search(r'font-medium break-words[^>]*>([^<]+)</span>', b)
        if not title: continue
        img=re.search(r'<img src="(/api/gift/[^"]+)"', b)
        link=re.search(r'<a href="(https?://[^"]+)"[^>]*rel="nofollow', b)
        shop=re.search(r'rounded \*:hover:underline[^>]*>.*?<span>([^<]+)</span>', b, re.S)
        head=b[:1800].lower()
        reserved = ('reserviert' in head) or ('line-through' in head) or ('strike' in head and 'strikable' not in head)
        out.append({"title":html.unescape(title.group(1)).strip(),
                    "img":"https://www.wunschzettel.de"+img.group(1) if img else "",
                    "url":html.unescape(link.group(1)) if link else "",
                    "shop":shop.group(1) if shop else "","reserved":reserved})
    # dedupe
    seen=set(); d=[]
    for it in out:
        k=(it["title"],it["url"])
        if k in seen: continue
        seen.add(k); d.append(it)
    return d

def pick_image(d):
    for prop in ('property="og:image"','name="og:image"','name="twitter:image"'):
        m=re.search(r'<meta[^>]+'+re.escape(prop)+r'[^>]*>', d, re.I)
        if m:
            c=re.search(r'content="([^"]+)"', m.group(0))
            if c and c.group(1).startswith("http"): return html.unescape(c.group(1))
    m=re.search(r'data-a-dynamic-image="(\{[^"]+\})"', d)
    if m:
        keys=re.findall(r'(https://[^"]+?\.(?:jpg|png|webp))"?\s*:\s*\[(\d+),', html.unescape(m.group(1)))
        if keys: return re.sub(r'\._[^./]*(\.(?:jpg|png|webp))$', r'._AC_SL1200_\1', max(keys,key=lambda k:int(k[1]))[0])
    return ""

def download(url,path):
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=30) as r: data=r.read()
        if len(data)<1500: return False
        open(path,"wb").write(data); return True
    except Exception: return False

def main():
    scraped=scrape_wz()
    if scraped is None: log("abort"); return 1
    items=json.load(open(os.path.join(HERE,"items.json")))
    by_title={it["title"]:it for it in items}
    changed=0
    # update reserved on existing; add new
    for i,s in enumerate(scraped):
        ex=by_title.get(s["title"])
        if ex:
            if bool(ex.get("reserved"))!=s["reserved"]: ex["reserved"]=s["reserved"]; changed+=1
        else:
            log("new item:",s["title"]); idx=len(items)
            imgurl=pick_image(dom(s["url"])) if s["url"] else ""
            local=""
            if imgurl:
                fn=f"{idx:02d}.jpg"
                if download(imgurl,os.path.join(IMG,fn)): local=fn
            if not local and s["img"]:
                fn=f"{idx:02d}.jpg"
                if download(s["img"],os.path.join(IMG,fn)): local=fn; s["thumb_only"]=True
            s["local"]=local; items.append(s); by_title[s["title"]]=s; changed+=1
    # mark removed
    titles={s["title"] for s in scraped}
    items=[it for it in items if it["title"] in titles] or items
    json.dump(items, open(os.path.join(HERE,"items.json"),"w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(HERE,"build_page.py")], check=True)
    log("reserved now:", sum(1 for it in items if it.get("reserved")), "changed:", changed)
    # git push if repo
    if os.path.isdir(os.path.join(HERE,".git")):
        subprocess.run(["git","-C",HERE,"add","-A"])
        r=subprocess.run(["git","-C",HERE,"commit","-m","refresh "+datetime.datetime.now().strftime("%F %T")],capture_output=True,text=True)
        if r.returncode==0:
            subprocess.run(["git","-C",HERE,"push","-q","origin","HEAD"]); log("pushed")
        else: log("nothing to commit")
    return 0

if __name__=="__main__": sys.exit(main())
