"""Send changed page URLs to IndexNow after a deploy. Usage: python tools/indexnow.py 2026-12-16  (sitemap pages changed on or after this date)"""
import json, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "www.alarbabtravel.com"
key = re.search(r'INDEXNOW_KEY = "(\w+)"', open(os.path.join(ROOT, "src", "build.py"), encoding="utf-8").read()).group(1)
sm = open(os.path.join(ROOT, "dist", "sitemap.xml"), encoding="utf-8").read()
urls = []
for u in re.findall(r"<url>.*?</url>", sm, re.S):
    loc, mod = re.search(r"<loc>(.*?)</loc>", u), re.search(r"<lastmod>(.*?)</lastmod>", u)
    if loc and mod and mod.group(1)[:10] >= sys.argv[1]: urls.append(loc.group(1))
assert urls and all(x.startswith(f"https://{HOST}") for x in urls), urls[:3]
loc = f"https://{HOST}/{key}.txt"
live = urllib.request.urlopen(urllib.request.Request(loc, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode().strip()
assert live == key, "key file is not live yet"
req = urllib.request.Request("https://api.indexnow.org/indexnow", json.dumps({"host": HOST, "key": key, "keyLocation": loc, "urlList": urls}).encode(), {"Content-Type": "application/json; charset=utf-8"})
try:
    r = urllib.request.urlopen(req, timeout=60); print(len(urls), "URLs sent, status", r.status)
except urllib.error.HTTPError as x: print("refused", x.code, x.read()[:300])
print("\n".join(urls))
