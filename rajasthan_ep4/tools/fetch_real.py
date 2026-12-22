#!/usr/bin/env python3
"""Fetch real, freely licensed photos of monuments from Wikimedia Commons (slowly, one at a time).

  python3 fetch_real.py <out_dir>

Writes <out_dir>/<key>.jpg and <out_dir>/credits.json (title, author, licence, source page).
Skips files whose licence is not free (CC0 / PD / CC BY / CC BY-SA).
"""
import json, pathlib, re, sys, time, urllib.parse, urllib.request

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
UA = "delhi-film-documentary/1.0 (educational film; python-urllib)"
API = "https://commons.wikimedia.org/w/api.php"
WANT = {
    "mahabodhi": "Mahabodhi Temple Bodh Gaya",
    "nalanda": "Nalanda University ruins",
    "golghar": "Golghar Patna",
    "shershah_tomb": "Sher Shah Suri Tomb Sasaram",
    "vaishali_pillar": "Ashoka pillar Vaishali",
    "vikramshila": "Vikramshila ruins",
    "patna_sahib": "Takht Sri Patna Sahib",
    "shanti_stupa": "Vishwa Shanti Stupa Rajgir",
    "lion_capital": "Lion Capital of Ashoka Sarnath museum",
    "kosi": "Kosi river Bihar",
}
FREE = re.compile(r"^(cc0|pd|public domain|cc[- ]by(-sa)?[- ]?\d|cc by(-sa)? \d)", re.I)


def get(params):
    q = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": UA}), timeout=60) as r:
                return json.load(r)
        except Exception as e:
            print("  retry", i, e); time.sleep(10 * (i + 1))
    return {}


credits = json.load(open(OUT / "credits.json")) if (OUT / "credits.json").exists() else {}
for key, query in WANT.items():
    if (OUT / f"{key}.jpg").exists():
        continue
    d = get({"action": "query", "generator": "search", "gsrsearch": f"filetype:bitmap {query}", "gsrnamespace": 6,
             "gsrlimit": 8, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 1920})
    pages = sorted((d.get("query", {}).get("pages", {}) or {}).values(), key=lambda p: p.get("index", 99))
    ok = False
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "")
        if not FREE.match(lic) or ii.get("width", 0) < 1400 or ii.get("width", 0) < ii.get("height", 1):
            continue
        url = ii.get("thumburl") or ii.get("url")
        time.sleep(3)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                (OUT / f"{key}.jpg").write_bytes(r.read())
        except Exception as e:
            print(" ", key, "download failed", e); time.sleep(15); continue
        artist = re.sub(r"<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()
        credits[key] = {"title": p["title"], "author": artist, "license": lic, "page": ii.get("descriptionurl")}
        print(key, "<-", p["title"], "|", lic, "|", artist[:40]); ok = True
        break
    if not ok:
        print(key, "NOT FOUND")
    json.dump(credits, open(OUT / "credits.json", "w"), indent=1, ensure_ascii=False)
    time.sleep(4)
