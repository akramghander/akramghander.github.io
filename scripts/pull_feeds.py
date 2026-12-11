#!/usr/bin/env python3
"""Pull the public feeds (Substack, Medium, YouTube channel) and ADD new items to data/media.json.

Rules (so a feed pull can never bring old text back):
  * An item already in data/media.json (matched by id OR by url, hidden ones included) is never touched.
  * A new item is appended with safe defaults: hidden=true, needs_review=true, topic="other",
    display_title = the raw feed title, original_title = the raw feed title.
  * Nothing is published until a human sets hidden=false / needs_review=false, tidies display_title/topic,
    and runs build.py.
Usage:  python3 scripts/pull_feeds.py            # dry run, prints what would be added
        python3 scripts/pull_feeds.py --write    # append the new items to data/media.json
Dates are the calendar day in Africa/Cairo.
"""
import json, re, sys, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "media.json"
CAIRO = ZoneInfo("Africa/Cairo")
FEEDS = [
    ("Substack", "https://akramghander.substack.com/feed"),
    ("Medium", "https://medium.com/feed/@akramghander5"),
    ("YouTube", "https://www.youtube.com/feeds/videos.xml?channel_id=UC-IrWgP_H4uIncQBGxamHpQ"),
]
UA = "Mozilla/5.0 (compatible; akramghander-site-feed/1.0)"
AR = re.compile(r"[\u0600-\u06FF]")


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def norm(url: str) -> str:
    p = urlsplit(url)
    return urlunsplit((p.scheme, p.netloc.lower(), unquote(p.path).rstrip("/"), "", ""))


def cairo_day(dt: datetime) -> str:
    return dt.astimezone(CAIRO).date().isoformat()


def parse_rss(xml: bytes, platform: str):
    root = ET.fromstring(xml)
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        date = cairo_day(parsedate_to_datetime(it.findtext("pubDate")))
        yield platform, title, link, date


def parse_youtube(xml: bytes):
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
    for e in ET.fromstring(xml).findall("a:entry", ns):
        vid = e.findtext("yt:videoId", namespaces=ns)
        title = (e.findtext("a:title", namespaces=ns) or "").strip()
        date = cairo_day(datetime.fromisoformat(e.findtext("a:published", namespaces=ns)))
        yield "YouTube", title, f"https://www.youtube.com/shorts/{vid}", date, vid


def item_id(platform: str, url: str, vid: str | None = None) -> str:
    if platform == "YouTube":
        return f"youtube:{vid}"
    path = unquote(urlsplit(url).path).rstrip("/")
    if platform == "Substack":
        return "substack:" + path.split("/p/")[-1]
    last = path.split("/")[-1]
    return "medium:" + (last[-12:] if AR.search(last) else last)


def main() -> int:
    write = "--write" in sys.argv
    doc = json.loads(DATA.read_text(encoding="utf-8"))
    known_ids = {i["id"] for i in doc["items"]}
    known_urls = {norm(i["url"]) for i in doc["items"] if i.get("url")}
    added = []
    for platform, feed in FEEDS:
        try:
            xml = fetch(feed)
            rows = ([r + (None,) for r in parse_rss(xml, platform)] if platform != "YouTube" else list(parse_youtube(xml)))
        except Exception as e:  # one broken feed must not stop the others
            print(f"WARN {platform}: could not read {feed}: {e}", file=sys.stderr)
            continue
        for plat, title, url, date, vid in rows:
            iid = item_id(plat, url, vid)
            if iid in known_ids or norm(url) in known_urls:
                continue
            url_clean = urlunsplit(urlsplit(url)._replace(query="", fragment="")) if plat != "Medium" else url.split("?")[0]
            entry = {
                "id": iid, "kind": "video" if plat == "YouTube" else "article", "platform": plat,
                "url": url_clean, "date": date, "lang": "ar" if AR.search(title) else "en",
                "original_title": title, "display_title": title, "topic": "other",
                "featured": False, "featured_group": None, "hidden": True, "expires": None, "needs_review": True, "gloss_en": None, "gloss_ar": None,
            }
            added.append(entry)
            known_ids.add(iid)
            known_urls.add(norm(url))
    for e in added:
        print(f"NEW  {e['platform']:9} {e['date']}  {e['id']}  {e['original_title'][:70]}")
    print(f"{len(added)} new item(s). Existing items were not touched.")
    if write and added:
        doc["items"].extend(added)
        doc["items"].sort(key=lambda x: x["date"], reverse=True)  # stable
        DATA.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("data/media.json updated (new items are hidden + needs_review until you publish them).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
