#!/usr/bin/env python3
"""Check every external link in the site's HTML (stdlib only).

Output: a markdown report in link-report.md and a summary on stdout.
Exit code is always 0 unless the script itself crashes; the workflow reads link-report.md / broken.count.

Classification
  ok       2xx/3xx
  blocked  401/403/429/999 from any host, plus 400/405/503 from the bot-wall hosts (Instagram, Facebook, LinkedIn,
           Medium, X/Twitter, Amazon). Listed in a collapsed section, NOT flagged ("blocked, not broken").
  broken   404/410, other 4xx/5xx, DNS failure, TLS error, timeout (after 2 retries).
"""
import re, sys, time, ssl, socket, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit, urldefrag

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "_preview", "shots", "scripts"}
BOT_WALL_HOSTS = ("instagram.com", "facebook.com", "fb.com", "fb.watch", "linkedin.com", "medium.com", "x.com", "twitter.com", "amazon.")
IGNORE_HOSTS = ("akramghander.com", "www.akramghander.com", "akramghander.github.io", "fonts.googleapis.com", "fonts.gstatic.com", "localhost", "schema.org", "www.w3.org", "example.com")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36 akramghander-linkcheck/1.0"
HREF = re.compile(r'<a\b[^>]*?\shref="(https?://[^"]+)"', re.I)


def collect() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        if 'http-equiv="refresh"' in text and len(text) < 1200:  # redirect stubs
            continue
        for m in HREF.finditer(text):
            url = urldefrag(m.group(1).replace("&amp;", "&"))[0]
            host = urlsplit(url).hostname or ""
            if any(host == h or host.endswith("." + h) for h in IGNORE_HOSTS):
                continue
            found.setdefault(url, []).append("/" + rel.parent.as_posix() + "/" if rel.parent.as_posix() != "." else "/")
    return found


def is_blocked(code: int, wall: bool) -> bool:
    """403/429/999 (and 401) are never treated as broken: bot walls and rate limits, not dead links.
    On the known bot-wall hosts (Instagram, Facebook, LinkedIn, Medium, X, Amazon) 400/405/503 count too."""
    return code in (401, 403, 429, 999) or (wall and code in (400, 405, 503))


def probe(url: str) -> tuple[str, str]:
    host = urlsplit(url).hostname or ""
    wall = any(h in host for h in BOT_WALL_HOSTS)
    last, last_code = "", None
    for attempt in range(3):
        for method in ("HEAD", "GET"):
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.8", "Accept-Language": "en,ar;q=0.8"})
            try:
                with urllib.request.urlopen(req, timeout=25) as r:
                    return "ok", str(r.status)
            except urllib.error.HTTPError as e:
                last, last_code = f"HTTP {e.code}", e.code
                if method == "HEAD":
                    continue  # some servers reject HEAD; retry with GET
                if is_blocked(e.code, wall):
                    return "blocked", last
                if e.code in (404, 410):
                    return "broken", last
            except (urllib.error.URLError, socket.timeout, ssl.SSLError, ConnectionError, TimeoutError) as e:
                last, last_code = f"{type(e).__name__}: {getattr(e, 'reason', e)}", None
                break
        time.sleep(2 * (attempt + 1))
    return "broken", last


def main() -> int:
    links = collect()
    print(f"{len(links)} unique external links")
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = dict(zip(links, ex.map(probe, links)))
    broken = [(u, r[1]) for u, r in results.items() if r[0] == "broken"]
    blocked = [(u, r[1]) for u, r in results.items() if r[0] == "blocked"]
    ok = sum(1 for r in results.values() if r[0] == "ok")
    lines = [f"Checked {len(links)} external links: {ok} ok, {len(blocked)} blocked by bot walls (not flagged), {len(broken)} broken.", ""]
    if broken:
        lines.append("### Broken")
        for u, why in sorted(broken):
            pages = ", ".join(sorted(set(links[u]))[:5])
            lines.append(f"- {u}  ({why})  on: {pages}")
        lines.append("")
    if blocked:
        lines.append("<details><summary>Blocked, not broken (bot walls or rate limits: 401/403/429/999, Facebook 400)</summary>\n")
        for u, why in sorted(blocked):
            lines.append(f"- {u} ({why})")
        lines.append("\n</details>")
    Path("link-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    Path("broken.count").write_text(str(len(broken)), encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
