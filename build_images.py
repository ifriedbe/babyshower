import json, re, html, subprocess, urllib.request, os, sys
HERE=os.path.expanduser("~/babyshower"); IMG=os.path.join(HERE,"images")
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
items=json.load(open("/tmp/wz_items.json"))

def dom(url):
    try:
        p=subprocess.run([CH,"--headless=new","--disable-gpu","--no-sandbox","--user-agent="+UA,
                          "--virtual-time-budget=11000","--dump-dom",url],
                         capture_output=True,text=True,timeout=45)
        return p.stdout or ""
    except Exception: return ""

def pick_image(d):
    # 1) og:image / twitter:image
    for prop in ('property="og:image"','name="og:image"','name="twitter:image"','property="twitter:image"'):
        m=re.search(r'<meta[^>]+'+re.escape(prop)+r'[^>]*>', d, re.I)
        if m:
            c=re.search(r'content="([^"]+)"', m.group(0))
            if c and c.group(1).startswith("http"): return html.unescape(c.group(1))
    # 2) amazon dynamic image
    m=re.search(r'data-a-dynamic-image="(\{[^"]+\})"', d)
    if m:
        blob=html.unescape(m.group(1))
        keys=re.findall(r'(https://[^"]+?\.(?:jpg|png|webp))"?\s*:\s*\[(\d+),', blob)
        if keys:
            # largest by width
            best=max(keys,key=lambda k:int(k[1]))[0]
            return re.sub(r'\._[^./]*(\.(?:jpg|png|webp))$', r'._AC_SL1200_\1', best)
    # 3) biggest amazon media image anywhere
    allm=re.findall(r'https://m\.media-amazon\.com/images/I/[A-Za-z0-9._-]+\.(?:jpg|png)', d)
    if allm:
        base=re.sub(r'\._[^./]*(\.(?:jpg|png))$', r'._AC_SL1200_\1', allm[0])
        return base
    return ""

def download(url, path):
    try:
        req=urllib.request.Request(url, headers={"User-Agent":UA})
        with urllib.request.urlopen(req, timeout=30) as r: data=r.read()
        if len(data)<1500: return False
        open(path,"wb").write(data); return True
    except Exception: return False

for i,it in enumerate(items):
    url=html.unescape(it["url"]) if it["url"] else ""
    it["url"]=url
    imgurl=""; ok=False
    if url:
        imgurl=pick_image(dom(url))
    if imgurl:
        ext=".jpg" if ".png" not in imgurl.lower() else ".png"
        fn=f"{i:02d}{ext}"; ok=download(imgurl,os.path.join(IMG,fn))
        if ok: it["local"]=fn
    if not ok:  # fallback to wunschzettel thumb
        fn=f"{i:02d}.jpg"
        if download(it["img"],os.path.join(IMG,fn)): it["local"]=fn; it["thumb_only"]=True
        else: it["local"]=""
    it["bigimg"]=imgurl
    print(f"{i:02d} {'OK ' if it.get('local') and not it.get('thumb_only') else ('thumb' if it.get('thumb_only') else 'MISS')} {it['title'][:40]}")
    sys.stdout.flush()

json.dump(items, open(os.path.join(HERE,"items.json"),"w"), ensure_ascii=False, indent=1)
print("done:", sum(1 for it in items if it.get('local') and not it.get('thumb_only')), "big /", len(items))
