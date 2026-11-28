"""Refresh news.json with the latest Hebrew driving and traffic headlines.

Runs daily from .github/workflows/news.yml. Pinned items (hand-written summaries)
are kept; everything else is replaced with fresh Google News RSS results.
Standard library only.
"""
import json
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "news.json"
MAX_ITEMS = 18

QUERIES = {
    "רישיון": "רישיון נהיגה",
    "תאוריה": "מבחן תאוריה",
    "חוקים": "תקנות התעבורה",
    "קנסות": "קנס תעבורה",
    "טסט": "טסט נהיגה",
}


def fetch(query):
    q = urllib.parse.quote(f"{query} when:30d")
    url = f"https://news.google.com/rss/search?q={q}&hl=he&gl=IL&ceid=IL:he"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (news-feed-bot)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return ET.fromstring(r.read())


def main():
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"items": []}
    pinned = [i for i in old.get("items", []) if i.get("pinned")]
    seen = {i["title"] for i in pinned}
    fresh = []
    for tag, query in QUERIES.items():
        try:
            root = fetch(query)
        except Exception as e:  # keep going if one query fails
            print(f"skip {query}: {e}")
            continue
        for it in root.iter("item"):
            title = (it.findtext("title") or "").strip()
            source = (it.findtext("source") or "").strip()
            if source and title.endswith(" - " + source):
                title = title[: -len(source) - 3]
            if not title or title in seen:
                continue
            try:
                date = parsedate_to_datetime(it.findtext("pubDate")).date().isoformat()
            except Exception:
                continue
            seen.add(title)
            fresh.append({"date": date, "tag": tag, "title": title, "summary": "",
                          "source": source or "Google News", "url": it.findtext("link")})
    if not fresh:
        print("no fresh items; leaving news.json unchanged")
        return
    fresh.sort(key=lambda i: i["date"], reverse=True)
    items = sorted(pinned + fresh[:MAX_ITEMS], key=lambda i: i["date"], reverse=True)
    OUT.write_text(json.dumps({"updated": datetime.now(timezone.utc).isoformat(timespec="minutes"),
                               "items": items}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {len(items)} items")


if __name__ == "__main__":
    main()
