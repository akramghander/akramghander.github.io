#!/usr/bin/env python3
"""Build English newsletter pages from translated Markdown.

Reads daily/<slug>/index.md and weekly/<slug>/index.md, writes index.html
beside each file, and regenerates the English daily/weekly hubs, posts.json,
issues.json, feed-en.xml, and sitemap entries for the English newsletter.
"""
from __future__ import annotations

import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = "https://akramghander.com"
PERSON = json.loads((ROOT / "schema" / "person.json").read_text())

SECTION = {
    "tech": {
        "label": "Technology",
        "href": "/prompt-engineering/#nl-today",
        "page": "/prompt-engineering/",
        "blurb": "AI, search, and agents: what changed, and what it means.",
        "img": "/assets/img/sections/tech-section.jpg",
        "webp": "/assets/img/sections/tech-section.webp",
        "alt": "From the cover of Between Science and Magic",
    },
    "anomalies": {
        "label": "Anomalies",
        "href": "/anomaly-files/#nl-today",
        "page": "/anomaly-files/",
        "blurb": "Strange phenomena and files still open, with the source and any explanation.",
        "img": "/anomaly-files/img/cover_en.jpg",
        "webp": "",
        "alt": "Cover of Anomaly Files in the Matrix",
    },
    "witness": {
        "label": "Neutral Witness",
        "href": "/research/#nl-today",
        "page": "/research/",
        "blurb": "Where the circulating sentence started, where it grew, and how much it weighs.",
        "img": "/assets/img/posters/neutral-witness.jpg",
        "webp": "/assets/img/posters/neutral-witness.webp",
        "alt": "Neutral Witness poster",
    },
}

MONTHS = [
    "", "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]

NAV = (
    '<nav class="main" aria-label="Sections">'
    '<a href="/">Home</a><a href="/about/">About Akram</a><a href="/videos/">Videos</a><a href="/books/">Books</a>'
    '<a href="/articles/">Articles</a><a href="/daily/" aria-current="page">Newsletter</a>'
    '<a href="/research/">Deep research</a><a href="/prompt-engineering/">Prompt engineering</a>'
    '<a href="/self-development/">Self-development &amp; work</a></nav>'
)

SUBSCRIBE = """      <section class="nl-subscribe nl-sub-card" aria-labelledby="sub-h">
        <h2 id="sub-h">Subscribe to the newsletter</h2>
        <p class="meta" style="margin:0">Free. Choose the way that suits you.</p>
        <div class="sub-menu" data-sub-menu>
          <button class="sub-btn" type="button" aria-expanded="false" aria-controls="sub-panel-card">Subscribe</button>
          <div class="sub-panel" id="sub-panel-card" role="group" aria-label="Ways to subscribe">
            <ul>
              <li class="sub-soon" data-sub-email aria-disabled="true"><span class="sub-t">By email<span class="sub-badge">Coming soon</span></span><span class="sub-h">Email subscription is coming soon.</span></li>
              <li><a href="/feed-en.xml"><span class="sub-t">RSS</span><span class="sub-h">Follow in any news reader</span></a></li>
              <li><a href="https://akramghander.substack.com/" target="_blank" rel="noopener noreferrer"><span class="sub-t">Substack</span><span class="sub-h">Subscribe there and get new posts by email</span></a></li>
              <li><a href="https://medium.com/@akramghander5" target="_blank" rel="noopener noreferrer"><span class="sub-t">Medium</span><span class="sub-h">Follow my articles on Medium</span></a></li>
            </ul>
          </div>
        </div>
      </section>"""

FOOTER = """  <footer class="site-footer">
    <div class="wrap">
      <div class="who">Consciousness &amp; Knowledge Engineer | Akram Ghander</div>
      <div class="tag" lang="en" dir="ltr">Know where it came from. Weigh what it's worth.</div>
      <div class="fnav">
        <a href="/">Home</a>
        <a href="/videos/">Videos</a>
        <a href="/links/">Official links</a>
        <a href="https://www.amazon.com/author/akramghander">Amazon</a>
        <a href="https://orcid.org/0009-0009-5967-9250">ORCID</a>
        <a href="https://akramghander.substack.com/" target="_blank" rel="noopener noreferrer">Substack</a>
        <a href="https://x.com/akramghander">X @akramghander</a>
        <a href="/feed-en.xml">Newsletter RSS</a>
      </div>
      <small>© 2026 Akram Ghander</small>
    </div>
  </footer>"""

GLOSSARY_PANEL = """        <details class="nl-glossary"><summary id="gl-h" aria-controls="gl-panel" aria-expanded="false">Term key</summary><div class="nl-gl-panel" id="gl-panel" role="region" aria-labelledby="gl-h"><dl>
          <dt>SEO</dt><dd><strong class="gl-label">Common term</strong> Search Engine Optimization: appearing in ordinary search results.</dd>
          <dt><a href="https://akramghander.substack.com/p/38a" rel="noopener">AEO</a></dt><dd><strong class="gl-label">Common term</strong> Answer Engine Optimization: being the direct answer shown by answer engines.</dd>
          <dt><a href="https://medium.com/@akramghander5/beyond-geo-e33ae9ad708b" rel="noopener">GEO</a></dt><dd><strong class="gl-label">Common term</strong> Generative Engine Optimization: being cited in AI answers.</dd>
          <dt><a href="https://akramghander.substack.com/p/38a" rel="noopener">AIVO</a></dt><dd><strong class="gl-label">Common term</strong> AI Visibility Optimization: the model knowing your name and mentioning you.</dd>
          <dt><a href="/glossary/ado/">ADO</a></dt><dd><strong class="gl-label">Author's term</strong> Agent Discovery Optimization: being found by an AI agent. The term is still taking shape.</dd>
          <dt><a href="/glossary/aro/">ARO</a></dt><dd><strong class="gl-label">Author's term</strong> Agent Recommendation Optimization: being the option an agent recommends and chooses. The term is still taking shape.</dd>
        </dl><p class="meta">These terms are still taking shape, and experts do not yet share one fixed meaning. <a href="/glossary/">All terms</a></p></div></details>"""

WITNESS_CSS = """<style>
.w-label{display:inline-block;background:var(--petrol);color:#fff;border-radius:999px;padding:.15rem .8rem;font-size:.85rem;font-weight:700;margin:0 0 .6rem}
.witness{display:grid;gap:.55rem;margin:.8rem 0 1rem}
.w-row{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:.7rem .95rem;line-height:1.9}
.w-lab{display:inline-block;font-weight:800;color:var(--petrol);margin-inline-end:.5rem}
.w-lab::after{content:":"}
.w-row.w-multi .w-lab{display:block;margin:0 0 .3rem}
.w-row.w-multi .w-lab::after{content:none}
.amp{color:#c0392b;font-weight:700}
</style>"""

HERO_CSS = (
    "<style>.nl-hero{margin:.4rem 0 1.2rem}.nl-hero img{display:block;width:100%;height:auto;"
    "aspect-ratio:1200/630;object-fit:cover;border:1px solid var(--line);border-radius:14px}"
    ".nl-hero figcaption{font-size:.82rem;color:var(--ink-soft);margin-top:.4rem;line-height:1.7}"
    ".nl-hero figcaption a{color:inherit;text-decoration:underline;text-underline-offset:3px}</style>"
)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def date_en(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m)]} {y}"


def person_script() -> str:
    return (
        '  <script type="application/ld+json">\n'
        + json.dumps(PERSON, ensure_ascii=False, indent=2)
        + "\n  </script>"
    )


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        r'<a href="\2" rel="noopener">\1</a>',
        text,
    )
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = text.replace("`", "")
    return text


def md_blocks(md: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("## "):
            out.append(f"<h2>{inline(line[3:].strip())}</h2>")
            i += 1
            continue
        if line.startswith("# "):
            i += 1
            continue
        img = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line.strip())
        if img:
            src = img.group(2)
            alt = img.group(1)
            out.append(
                f'<figure class="w-fig"><img src="{esc(src)}" alt="{esc(alt)}" loading="lazy" decoding="async"></figure>'
            )
            i += 1
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and (lines[i].startswith("- ") or (items and lines[i].startswith("  "))):
                if lines[i].startswith("- "):
                    items.append(lines[i][2:].strip())
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            lis = "".join(f"<li>{inline(it)}</li>" for it in items)
            out.append(f"<ul>{lis}</ul>")
            continue
        if re.match(r"\d+\.\s", line):
            items = []
            while i < len(lines) and (re.match(r"\d+\.\s", lines[i]) or (items and lines[i].startswith("   "))):
                if re.match(r"\d+\.\s", lines[i]):
                    items.append(re.sub(r"^\d+\.\s", "", lines[i]).strip())
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            lis = "".join(f"<li>{inline(it)}</li>" for it in items)
            out.append(f"<ol>{lis}</ol>")
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "- ", "![")) and not re.match(r"\d+\.\s", lines[i]):
            para.append(lines[i].strip())
            i += 1
        joined = "<br>\n".join(inline(p) for p in para)
        out.append(f"<p>{joined}</p>")
    return "\n".join(out)


def parse_md(path: Path) -> dict:
    raw = path.read_text()
    title = ""
    excerpt = ""
    m = re.search(r"^# (.+)$", raw, re.M)
    if m:
        title = m.group(1).strip()
    m = re.search(r"^> (.+(?:\n> .+)*)", raw, re.M)
    if m:
        excerpt = re.sub(r"^> ?", "", m.group(0), flags=re.M).replace("\n", " ").strip()
    img_alt = ""
    img_cap = ""
    m = re.search(r"!\[([^\]]*)\]\(([^)]+)\)", raw)
    if m:
        img_alt = m.group(1)
    m = re.search(r"^_([^_\n]+)_$", raw, re.M)
    if m:
        img_cap = m.group(1).strip()
    body = raw
    body = re.sub(r"^# .+\n+", "", body)
    body = re.sub(r"^> .+(?:\n> .+)+\n+", "", body, flags=re.M)
    body = re.sub(r"^> .+\n+", "", body, flags=re.M)
    body = re.sub(r"^.*min read.*\n+", "", body, flags=re.M)
    body = re.sub(r"<!-- NL:IMG -->.*?<!-- /NL:IMG -->\n*", "", body, flags=re.S)
    body = re.sub(r"^## (?:Source / inspiration|Sources)\n[\s\S]*", "", body, flags=re.M)
    body = re.sub(r"^A\.G\. · NWM Archive\s*$", "", body, flags=re.M)
    body = re.sub(r"^\*\*Witness [Pp]age\*\*\s*$", "", body, flags=re.M)
    sources = []
    src_block = ""
    m = re.search(r"^## (?:Source / inspiration|Sources)\n([\s\S]+?)(?:\nA\.G\.|\Z)", raw, re.M)
    if m:
        src_block = m.group(1)
        for sm in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", src_block):
            sources.append((sm.group(2), sm.group(1)))
    minutes = 2
    m = re.search(r"(\d+)\s*min", raw)
    if m:
        minutes = int(m.group(1))
    tags = []
    m = re.search(r"min read · (.+)$", raw, re.M)
    if m:
        tags = [t.strip() for t in m.group(1).split(",") if t.strip()]
    return {
        "title": title,
        "excerpt": excerpt,
        "img_alt": img_alt,
        "img_cap": img_cap,
        "body": body.strip(),
        "sources": sources,
        "minutes": minutes,
        "tags": tags,
        "raw": raw,
    }


def witness_html(body: str) -> str | None:
    labels = [
        ("What spread", "What spread"),
        ("Origin", "Origin"),
        ("Where it grew", "Where it grew? .. Amplification"),
        ("What was left out", "What was left out?"),
        ("Claim type", "Claim type"),
    ]
    if "**What spread" not in body and "**Origin" not in body:
        return None
    rows = []
    pattern = r"\*\*(What spread|Origin|Where it grew(?: \(amplification\)|\? \.\. Amplification)?|What was left out|Claim type):?\*\*:?\s*"
    parts = re.split(pattern, body)
    # parts[0] is preamble
    preamble = parts[0].strip()
    preamble = re.sub(r"(?m)^\s*-\s*$", "", preamble).strip()
    analysis = ""
    i = 1
    collected = []
    while i < len(parts) - 1:
        lab = parts[i]
        txt = parts[i + 1]
        if "Researcher analysis" in txt:
            before, after = re.split(r"\*\*Researcher analysis[^*]*\*\*:?", txt, maxsplit=1)
            collected.append((lab, before.strip()))
            analysis = after.strip()
        else:
            collected.append((lab, txt.strip()))
        i += 2
    cleaned = []
    for lab, txt in collected:
        txt = re.sub(r"(?m)^\s*-\s*$", "", txt)
        txt = re.sub(r"(?m)^\s*-\s+", "", txt)
        cleaned.append((lab, txt.strip()))
    collected = cleaned
    html_rows = []
    for lab, txt in collected:
        display = lab
        if lab.startswith("Where it grew"):
            display = "Where it grew? .. Amplification"
        elif lab.startswith("What was left"):
            display = "What was left out"
        elif lab == "What spread":
            display = "What spread"
        elif lab == "Claim type":
            display = "Claim type"
        inner = md_blocks(txt).replace("<p>", "").replace("</p>", "")
        html_rows.append(
            f'<div class="w-row w-multi"><span class="w-lab">{esc(display)}</span>'
            f'<span class="w-txt">{inner}</span></div>'
        )
    out = []
    if preamble:
        out.append(md_blocks(preamble))
    out.append(WITNESS_CSS)
    out.append('<div class="witness">' + "".join(html_rows) + "</div>")
    if analysis:
        out.append("<p><strong>Researcher analysis, A.G.:</strong> " + inline(analysis.split("\n")[0]) + "</p>")
        rest = "\n".join(analysis.split("\n")[1:]).strip()
        if rest:
            out.append(md_blocks(rest))
    return "\n".join(out)


def rewrite_asset_paths(html_body: str, kind: str, slug: str) -> str:
    def repl(m):
        src = m.group(1)
        if src.startswith(("http://", "https://", "/")):
            return m.group(0)
        return f'src="/ar/{kind}/{slug}/{src}"'
    return re.sub(r'src="([^"]+)"', repl, html_body)


def body_html(parsed: dict, kind: str, slug: str) -> str:
    w = witness_html(parsed["body"])
    html_body = w if w else md_blocks(parsed["body"])
    return rewrite_asset_paths(html_body, kind, slug)


def image_block(slug: str, kind: str, parsed: dict) -> str:
    base = f"/ar/{kind}/{slug}"
    cover_jpg = ROOT / "ar" / kind / slug / "cover.jpg"
    cover_webp = ROOT / "ar" / kind / slug / "cover.webp"
    if not cover_jpg.exists() and not cover_webp.exists():
        return ""
    src = f"{base}/cover.jpg" if cover_jpg.exists() else f"{base}/cover.webp"
    webp = f'<source srcset="{base}/cover.webp" type="image/webp">' if cover_webp.exists() else ""
    alt = parsed["img_alt"] or parsed["title"]
    cap = parsed["img_cap"] or "Illustrative image"
    return (
        f"      <!-- NL:IMG START -->\n      {HERO_CSS}"
        f'<figure class="nl-hero"><picture>{webp}'
        f'<img src="{src}" alt="{esc(alt)}" width="1200" height="630" decoding="async" fetchpriority="high">'
        f"</picture><figcaption>{inline(cap)}</figcaption></figure>\n      <!-- NL:IMG END -->"
    )


def sources_html(sources: list[tuple[str, str]]) -> str:
    if not sources:
        return ""
    items = "\n".join(
        f'          <li><a href="{esc(href)}" rel="noopener">{esc(label)}</a></li>'
        for href, label in sources
    )
    return f"""      <aside class="nl-sources" aria-labelledby="src-h">
        <h2 id="src-h">Source / inspiration</h2>
        <ul>
{items}
        </ul>
      </aside>"""


def page_shell(*, title: str, description: str, canonical: str, ar_url: str,
               og_image: str, og_type: str, extra_head: str, body: str,
               lang_href: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="only light">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{canonical}">
  <link rel="alternate" hreflang="ar" href="{ar_url}">
  <link rel="alternate" hreflang="x-default" href="{canonical}">
  <link rel="alternate" type="application/rss+xml" title="Newsletter (English) | Akram Ghander" href="/feed-en.xml">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="en_US">
  <meta property="og:locale:alternate" content="ar_EG">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(title)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{og_image}">
  <meta name="twitter:image:alt" content="{esc(title)}">
  <meta name="twitter:site" content="@akramghander">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@450;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/site.css">
  <link rel="stylesheet" href="/assets/css/doors-home.css">
  <link rel="stylesheet" href="/assets/css/newsletter-theme.css">
  <script src="/assets/js/subscribe.js" defer></script>
  <script src="/assets/js/glossary.js" defer></script>
{person_script()}
{extra_head}
  <script src="/assets/js/ask-gemini.js" defer></script>
</head>
<body class="newsletter-theme">
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <input type="checkbox" id="nav-toggle" class="nav-toggle">
    <div class="header-inner">
      <a class="brand" href="/">Akram Ghander<small>Consciousness &amp; Knowledge Engineer</small></a>
      <label class="nav-burger" for="nav-toggle" aria-label="Sections"><span></span></label>
      {NAV}
      <a class="start-pill" href="/nwm/">Start here</a>
      <a class="lang-toggle" href="{lang_href}" lang="ar" hreflang="ar" title="العربية">العربية</a>
    </div>
  </header>
{body}
{FOOTER}
</body>
</html>
"""


def article_schema(kind: str, slug: str, title: str, excerpt: str, date: str,
                   minutes: int, tags: list[str], image: str) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "@id": f"{ORIGIN}/{kind}/{slug}/#article",
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{ORIGIN}/{kind}/{slug}/"},
        "url": f"{ORIGIN}/{kind}/{slug}/",
        "headline": title,
        "description": excerpt,
        "inLanguage": "en",
        "datePublished": date,
        "dateModified": date,
        "timeRequired": f"PT{minutes}M",
        "keywords": ", ".join(tags),
        "articleSection": "Daily Newsletter" if kind == "daily" else "Weekly Newsletter",
        "image": image,
        "isPartOf": {
            "@type": "Blog",
            "@id": f"{ORIGIN}/{kind}/",
            "name": "Daily Newsletter" if kind == "daily" else "Weekly Newsletter",
            "url": f"{ORIGIN}/{kind}/",
            "inLanguage": "en",
        },
        "author": {"@id": f"{ORIGIN}/#person", "@type": "Person", "name": "Akram Ghander"},
        "publisher": {"@type": "Person", "@id": f"{ORIGIN}/#person", "name": "Akram Ghander"},
    }
    return '  <script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2) + "\n  </script>"


def load_ar_posts() -> list[dict]:
    return json.loads((ROOT / "ar" / "daily" / "posts.json").read_text())


def load_ar_issues() -> list[dict]:
    return json.loads((ROOT / "ar" / "weekly" / "issues.json").read_text())


def thumb_src(kind: str, slug: str) -> str:
    p = ROOT / "ar" / kind / slug / "thumb.webp"
    if p.exists():
        return f"/ar/{kind}/{slug}/thumb.webp"
    p = ROOT / "ar" / kind / slug / "cover.jpg"
    if p.exists():
        return f"/ar/{kind}/{slug}/cover.jpg"
    return "/assets/img/og-share.jpg"


def build_daily_issue(slug: str, meta: dict) -> dict:
    md_path = ROOT / "daily" / slug / "index.md"
    parsed = parse_md(md_path)
    title = parsed["title"]
    excerpt = parsed["excerpt"] or meta.get("excerpt", "")
    date = meta["date"]
    section = meta.get("section", "witness")
    minutes = parsed["minutes"] or meta.get("minutes", 2)
    tags = parsed["tags"] or meta.get("tags_en") or []
    image = ORIGIN + thumb_src("daily", slug).replace("thumb.webp", "cover.jpg")
    cover = ROOT / "ar" / "daily" / slug / "cover.jpg"
    if cover.exists():
        image = f"{ORIGIN}/ar/daily/{slug}/cover.jpg"
    extra = article_schema("daily", slug, title, excerpt, date, minutes, tags, image)
    sec = SECTION[section]
    body_inner = body_html(parsed, "daily", slug)
    img = image_block(slug, "daily", parsed)
    src = sources_html(parsed["sources"])
    article = f"""  <main id="main">
    <article class="section"><div class="wrap nl-article">
      <p class="nl-tabs"><a href="/daily/">&larr; All daily articles</a></p>
      <p class="w-label">Witness page</p>
      <h1>{esc(title)}</h1>
      <div class="nl-meta">
        <time datetime="{date}">{date_en(date)}</time>
        <a class="nl-sec nl-sec-{section}" href="{sec['href']}" title="All {sec['label']} issues">Section: {sec['label']}</a>
        <span>Reading time: {minutes} min</span>
{GLOSSARY_PANEL}
      </div>
{img}
      <div class="nl-body">
{body_inner}
      </div>
{src}
      <p class="nl-signature">A.G. · <a href="/research/">NWM Archive</a></p>
{SUBSCRIBE}
    </div></article>
  </main>"""
    html_out = page_shell(
        title=f"{title} | Daily Newsletter | Akram Ghander",
        description=excerpt,
        canonical=f"{ORIGIN}/daily/{slug}/",
        ar_url=f"{ORIGIN}/ar/daily/{slug}/",
        og_image=image,
        og_type="article",
        extra_head=extra,
        body=article,
        lang_href=f"/ar/daily/{slug}/",
    )
    out = ROOT / "daily" / slug / "index.html"
    out.write_text(html_out)
    return {
        "title": title,
        "date": date,
        "slug": slug,
        "excerpt": excerpt,
        "tags": tags,
        "section": section,
        "minutes": minutes,
    }


def extract_weekly_map(slug: str) -> tuple[str, str]:
    ar = (ROOT / "ar" / "weekly" / slug / "index.html").read_text()
    dots = ""
    m = re.search(r'<g id="dots">([\s\S]*?)</g>\s*</svg>', ar)
    if m:
        dots = m.group(1)
    items = ""
    m = re.search(r'<ol class="wmap-items"[^>]*>([\s\S]*?)</ol>', ar)
    if m:
        items = m.group(1)
    return dots, items


def translate_map_items(items_html: str, comments: list[str]) -> str:
    # Keep stage labels; replace Arabic comments with English comments in order.
    lis = re.findall(r"<li[\s\S]*?</li>", items_html)
    out = []
    for i, li in enumerate(lis):
        stage = "GEO"
        m = re.search(r'data-stage="([^"]+)"', li)
        if m:
            stage = m.group(1)
        n = str(i + 1)
        m = re.search(r'<span class="n">(\d+)</span>', li)
        if m:
            n = m.group(1)
        comment = comments[i] if i < len(comments) else re.sub("<[^>]+>", "", li)
        out.append(
            f'<li data-stage="{esc(stage)}"><span class="n">{esc(n)}</span>'
            f'<span class="st">{esc(stage)}</span><span>{inline(comment)}</span></li>'
        )
    return "\n".join(out)


def weekly_map_comments(parsed: dict) -> list[str]:
    raw = parsed["raw"]
    m = re.search(r"^## The map\n([\s\S]+?)(?:\n## |\Z)", raw, re.M)
    if not m:
        return []
    comments = []
    for line in m.group(1).splitlines():
        mm = re.match(r"\d+\.\s+(?:\*\*[^*]+\*\*:?\s*)?(.*)", line.strip())
        if mm:
            comments.append(mm.group(1).strip())
    return comments


def build_weekly_issue(slug: str, meta: dict) -> dict:
    md_path = ROOT / "weekly" / slug / "index.md"
    parsed = parse_md(md_path)
    title = parsed["title"]
    excerpt = parsed["excerpt"]
    date = meta["date"]
    minutes = parsed["minutes"] or 5
    tags = parsed["tags"] or ["SEO", "AEO", "GEO", "AIVO", "ADO/ARO"]
    image = f"{ORIGIN}/ar/weekly/{slug}/cover.jpg"
    extra = article_schema("weekly", slug, title, excerpt, date, minutes, tags, image)
    raw = parsed["raw"]

    def section(name: str) -> str:
        m = re.search(rf"^## {re.escape(name)}\n([\s\S]+?)(?:\n## |\Z)", raw, re.M)
        return m.group(1).strip() if m else ""

    editorial = md_blocks(section("Editorial"))
    trend = md_blocks(section("Trend analysis"))
    moving = md_blocks(section("Where the map is moving"))
    dots, items = extract_weekly_map(slug)
    comments = weekly_map_comments(parsed)
    items_en = translate_map_items(items, comments)
    img = image_block(slug, "weekly", parsed)
    src = sources_html(parsed["sources"])
    article = f"""  <main id="main">
    <article class="section"><div class="wrap nl-article">
      <p class="nl-tabs"><a href="/weekly/">&larr; All weekly issues</a></p>
      <h1>{esc(title)}</h1>
      <div class="nl-meta">
        <span>Issue {slug}</span>
        <time datetime="{date}">{date_en(date)}</time>
        <span>Reading time: {minutes} min</span>
{GLOSSARY_PANEL}
      </div>
      <h2>Editorial</h2>
{img}
      <div class="nl-body">
{editorial}
      </div>
      <h2>Trend analysis</h2>
      <div class="nl-body">
{trend}
      </div>
      <h2>The map</h2>
      <div class="wmap-box">
        <svg class="wmap" viewBox="0 0 700 236" role="img" aria-labelledby="wmap-t wmap-d" xmlns="http://www.w3.org/2000/svg">
          <title id="wmap-t">Stage map: SEO to AEO to GEO to AIVO to ADO/ARO</title>
          <desc id="wmap-d">A fixed horizontal strip of five stages. Each news item of the week is a numbered dot on its stage, with a one-line comment under the map.</desc>
          <line class="rail" x1="620" y1="14" x2="620" y2="146"/>
          <line class="rail" x1="485" y1="14" x2="485" y2="146"/>
          <line class="rail" x1="350" y1="14" x2="350" y2="146"/>
          <line class="rail" x1="215" y1="14" x2="215" y2="146"/>
          <line class="rail" x1="80" y1="14" x2="80" y2="146"/>
          <g id="stage-seo"><rect class="stage" x="564" y="150" width="112" height="46" rx="14"/><text class="stage-label" x="620" y="173">SEO</text><text class="stage-no" x="620" y="216">Stage 1</text></g>
          <g id="stage-aeo"><rect class="stage" x="429" y="150" width="112" height="46" rx="14"/><text class="stage-label" x="485" y="173">AEO</text><text class="stage-no" x="485" y="216">Stage 2</text></g>
          <g id="stage-geo"><rect class="stage" x="294" y="150" width="112" height="46" rx="14"/><text class="stage-label" x="350" y="173">GEO</text><text class="stage-no" x="350" y="216">Stage 3</text></g>
          <g id="stage-aivo"><rect class="stage" x="159" y="150" width="112" height="46" rx="14"/><text class="stage-label" x="215" y="173">AIVO</text><text class="stage-no" x="215" y="216">Stage 4</text></g>
          <g id="stage-ado-aro"><rect class="stage" x="24" y="150" width="112" height="46" rx="14"/><text class="stage-label" x="80" y="173">ADO/ARO</text><text class="stage-no" x="80" y="216">Stage 5</text></g>
          <path class="arrow" d="M561 173 H545 M553 166 L545 173 L553 180"/>
          <path class="arrow" d="M426 173 H410 M418 166 L410 173 L418 180"/>
          <path class="arrow" d="M291 173 H275 M283 166 L275 173 L283 180"/>
          <path class="arrow" d="M156 173 H140 M148 166 L140 173 L148 180"/>
          <g id="dots">{dots}</g>
        </svg>
        <ol class="wmap-items">
{items_en}
        </ol>
      </div>
      <h2>Where the map is moving</h2>
      <div class="nl-body">
{moving}
      </div>
{src}
      <p class="nl-signature">A.G. · <a href="/research/">NWM Archive</a></p>
{SUBSCRIBE}
    </div></article>
  </main>"""
    html_out = page_shell(
        title=f"{title} | Weekly Newsletter | Akram Ghander",
        description=excerpt,
        canonical=f"{ORIGIN}/weekly/{slug}/",
        ar_url=f"{ORIGIN}/ar/weekly/{slug}/",
        og_image=image,
        og_type="article",
        extra_head=extra,
        body=article,
        lang_href=f"/ar/weekly/{slug}/",
    )
    (ROOT / "weekly" / slug / "index.html").write_text(html_out)
    return {
        "title": title,
        "date": date,
        "slug": slug,
        "excerpt": excerpt,
        "tags": tags,
    }


def card_html(item: dict, kind: str = "daily") -> str:
    slug = item["slug"]
    href = f"/{kind}/{slug}/"
    thumb = thumb_src(kind, slug)
    section = item.get("section")
    sec_html = ""
    data_sec = ""
    if section:
        sec = SECTION[section]
        data_sec = f' data-section="{section}"'
        sec_html = (
            f' <a class="nl-sec nl-sec-{section}" href="{sec["href"]}" '
            f'title="All {sec["label"]} issues">{sec["label"]}</a>'
        )
    tags = "".join(f"<span>{esc(t)}</span>" for t in item.get("tags") or [])
    return (
        f'<article class="media-item nl-item has-thumb"{data_sec}>'
        f'<a class="nl-thumb" href="{href}" tabindex="-1" aria-hidden="true">'
        f'<img src="{thumb}" alt="" width="400" height="225" loading="lazy" decoding="async" '
        f'onerror="this.parentNode.hidden=true"></a>'
        f'<div class="nl-body"><a class="title-link" href="{href}">{esc(item["title"])}</a>'
        f'<p class="meta"><time datetime="{item["date"]}">{date_en(item["date"])}</time>{sec_html}</p>'
        f'<p>{esc(item["excerpt"])}</p><div class="nl-tags">{tags}</div></div></article>'
    )


def build_daily_hub(posts: list[dict]) -> None:
    # Match the Arabic hub: newest date first, and on a shared date keep the main daily slug first.
    posts = sorted(posts, key=lambda p: (p["date"], 1 if p["slug"].count("-") == 2 else 0, p["slug"]), reverse=True)
    # Newest plain daily slug, matching the Arabic hub lead. Extra pages on the same day stay in the archive.
    lead = next((p for p in posts if p["slug"].count("-") == 2), posts[0])
    latest_by_sec = {}
    for p in posts:
        latest_by_sec.setdefault(p["section"], p)
    lead_thumb = thumb_src("daily", lead["slug"])
    sec_cards = []
    for key in ("tech", "anomalies", "witness"):
        item = latest_by_sec[key]
        sec = SECTION[key]
        pic = (
            f'<picture><source srcset="{sec["webp"]}" type="image/webp">'
            f'<img class="nl-secimg" src="{sec["img"]}" alt="{esc(sec["alt"])}" loading="lazy" decoding="async"></picture>'
            if sec["webp"]
            else f'<picture><img class="nl-secimg" src="{sec["img"]}" alt="{esc(sec["alt"])}" loading="lazy" decoding="async"></picture>'
        )
        sec_cards.append(
            f'<article class="nl-seccard nl-seccard-{key}">{pic}<div class="nl-seccard-b">'
            f'<p class="nl-sec-name"><a href="{sec["page"]}">{sec["label"]}</a></p>'
            f'<p class="nl-sec-blurb">{esc(sec["blurb"])}</p>'
            f'<a class="title-link" href="/daily/{item["slug"]}/">{esc(item["title"])}</a>'
            f'<p class="meta"><time datetime="{item["date"]}">{date_en(item["date"])}</time> · '
            f'<a href="{sec["href"]}">All issues in this section</a></p></div></article>'
        )
    archive = "".join(card_html(p) for p in posts)
    body = f"""  <main id="main">
    <section class="page-hero"><div class="wrap">
      <p class="kicker">High Lights</p>
      <h1>Daily Newsletter</h1>
      <p class="lede">A daily Neutral Witness Methodology report that traces where a claim came from and how much weight it carries.</p>
    </div></section>
    <section class="section"><div class="wrap">
      <nav class="nl-tabs" aria-label="Newsletter sections"><a href="/daily/" aria-current="page">Daily</a><a href="/weekly/">Weekly</a><a href="/feed-en.xml">RSS</a></nav>
<div class="nl-hub">
<article class="nl-lead has-thumb"><a class="nl-thumb nl-thumb-lg" href="/daily/{lead['slug']}/" tabindex="-1" aria-hidden="true"><img src="{lead_thumb}" alt="" width="400" height="225" loading="lazy" decoding="async" onerror="this.parentNode.hidden=true"></a><div class="nl-body"><p class="nl-k">Latest issue</p><h2><a href="/daily/{lead['slug']}/">{esc(lead['title'])}</a></h2><p class="meta"><time datetime="{lead['date']}">{date_en(lead['date'])}</time> <a class="nl-sec nl-sec-{lead['section']}" href="{SECTION[lead['section']]['href']}" title="All {SECTION[lead['section']]['label']} issues">{SECTION[lead['section']]['label']}</a></p><p>{esc(lead['excerpt'])}</p><div class="nl-tags">{''.join(f'<span>{esc(t)}</span>' for t in lead.get('tags') or [])}</div><p class="nl-go"><a class="btn btn-gold" href="/daily/{lead['slug']}/">Read the issue</a></p></div></article>
<h2 class="nl-h">Latest issue from each section</h2><div class="nl-secgrid">
{''.join(sec_cards)}
</div>
<h2 class="nl-h" id="archive">Archive</h2>
<div class="nl-filter" role="group" aria-label="Filter the archive by section" hidden><button type="button" data-f="all" aria-pressed="true">All</button><button type="button" data-f="tech" aria-pressed="false">Technology</button><button type="button" data-f="anomalies" aria-pressed="false">Anomalies</button><button type="button" data-f="witness" aria-pressed="false">Neutral Witness</button></div>
<div class="nl-list" id="nl-archive">{archive}</div>
</div>
{SUBSCRIBE}
    </div></section>
  </main>"""
    extra = """  <script src="/assets/js/newsletter-index.js" defer></script>
  <script src="/assets/js/nl-filter.js" defer></script>
  <script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "@id": "https://akramghander.com/daily/#webpage",
  "url": "https://akramghander.com/daily/",
  "name": "Daily Newsletter",
  "description": "A daily Neutral Witness Methodology report that traces where a claim came from and how much weight it carries.",
  "inLanguage": "en",
  "author": { "@id": "https://akramghander.com/#person" }
}
  </script>"""
    html_out = page_shell(
        title="Daily Newsletter | Akram Ghander",
        description="A daily Neutral Witness Methodology report that traces where a claim came from and how much weight it carries.",
        canonical=f"{ORIGIN}/daily/",
        ar_url=f"{ORIGIN}/ar/daily/",
        og_image=f"{ORIGIN}/assets/img/og-share.jpg",
        og_type="website",
        extra_head=extra,
        body=body,
        lang_href="/ar/daily/",
    )
    (ROOT / "daily" / "index.html").write_text(html_out)


def build_weekly_hub(issues: list[dict]) -> None:
    issues = sorted(issues, key=lambda p: p["date"], reverse=True)
    cards = "".join(card_html(p, "weekly") for p in issues)
    body = f"""  <main id="main">
    <section class="page-hero"><div class="wrap">
      <h1>Weekly Newsletter</h1>
      <p class="lede">A short editorial, a trend analysis, and the map: each news item of the week sits as a dot on its stage, from SEO to ADO/ARO, then a note on where the map is moving.</p>
    </div></section>
    <section class="section"><div class="wrap">
      <nav class="nl-tabs" aria-label="Newsletter sections"><a href="/daily/">Daily</a><a href="/weekly/" aria-current="page">Weekly</a><a href="/feed-en.xml">RSS</a></nav>
      <div id="nl-list" class="nl-list" data-json="/weekly/issues.json" data-base="/weekly/" data-thumb-base="/ar/weekly/">{cards}</div>
{SUBSCRIBE}
    </div></section>
  </main>"""
    html_out = page_shell(
        title="Weekly Newsletter | Akram Ghander",
        description="A short editorial, a trend analysis, and the map of stages from SEO to ADO/ARO.",
        canonical=f"{ORIGIN}/weekly/",
        ar_url=f"{ORIGIN}/ar/weekly/",
        og_image=f"{ORIGIN}/assets/img/og-share.jpg",
        og_type="website",
        extra_head='  <script src="/assets/js/newsletter-index.js" defer></script>',
        body=body,
        lang_href="/ar/weekly/",
    )
    (ROOT / "weekly").mkdir(exist_ok=True)
    (ROOT / "weekly" / "index.html").write_text(html_out)


def write_feed(posts: list[dict], issues: list[dict]) -> None:
    items = []
    for p in posts:
        items.append(("daily", p, "Daily"))
    for p in issues:
        items.append(("weekly", p, "Weekly"))
    items.sort(key=lambda x: x[1]["date"], reverse=True)
    now = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    chunks = []
    for kind, p, cat in items:
        url = f"{ORIGIN}/{kind}/{p['slug']}/"
        chunks.append(
            "    <item>\n"
            f"      <title>{esc(p['title'])}</title>\n"
            f"      <link>{url}</link>\n"
            f'      <guid isPermaLink="true">{url}</guid>\n'
            f"      <pubDate>{p['date']}T08:00:00+02:00</pubDate>\n"
            "      <dc:creator>Akram Ghander</dc:creator>\n"
            f"      <category>{cat}</category>\n"
            f"      <description>{esc(p['excerpt'])}</description>\n"
            "    </item>"
        )
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">
  <channel>
    <title>Newsletter | Akram Ghander</title>
    <link>{ORIGIN}/daily/</link>
    <atom:link href="{ORIGIN}/feed-en.xml" rel="self" type="application/rss+xml"/>
    <description>Daily and weekly Neutral Witness Methodology issues by Akram Ghander, in English.</description>
    <language>en</language>
    <lastBuildDate>{now}</lastBuildDate>
{chr(10).join(chunks)}
  </channel>
</rss>
"""
    (ROOT / "feed-en.xml").write_text(xml)


def update_sitemap(posts: list[dict], issues: list[dict]) -> None:
    path = ROOT / "sitemap.xml"
    text = path.read_text()
    # Drop previously generated English newsletter URLs, then append fresh ones.
    text = re.sub(
        r"\n  <url>\n    <loc>https://akramghander.com/(?:weekly|glossary)/[\s\S]*?</url>",
        "",
        text,
    )
    text = re.sub(
        r"\n  <url>\n    <loc>https://akramghander.com/daily/2026-(?!12-22/</loc>)[^<]+</loc>[\s\S]*?</url>",
        "",
        text,
    )
    entries = []

    def add(loc: str, ar: str | None, lastmod: str | None = None, freq: str = "weekly"):
        block = ["  <url>", f"    <loc>{loc}</loc>"]
        if lastmod:
            block.append(f"    <lastmod>{lastmod}</lastmod>")
        block.append(f"    <changefreq>{freq}</changefreq>")
        if ar:
            block.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{loc}"/>')
            block.append(f'    <xhtml:link rel="alternate" hreflang="ar" href="{ar}"/>')
            block.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{loc}"/>')
        block.append("  </url>")
        entries.append("\n".join(block))

    add(f"{ORIGIN}/weekly/", f"{ORIGIN}/ar/weekly/", freq="daily")
    add(f"{ORIGIN}/glossary/", f"{ORIGIN}/ar/glossary/")
    add(f"{ORIGIN}/glossary/ado/", f"{ORIGIN}/ar/glossary/ado/")
    add(f"{ORIGIN}/glossary/aro/", f"{ORIGIN}/ar/glossary/aro/")
    add(f"{ORIGIN}/daily/2026-12-22/times/", f"{ORIGIN}/ar/daily/2026-12-22/times/", "2026-12-22", "never")
    add(f"{ORIGIN}/daily/2026-12-22/dates/", f"{ORIGIN}/ar/daily/2026-12-22/dates/", "2026-12-22", "never")
    for p in posts:
        if p["slug"] == "2026-12-22":
            continue
        add(f"{ORIGIN}/daily/{p['slug']}/", f"{ORIGIN}/ar/daily/{p['slug']}/", p["date"], "never")
    for p in issues:
        add(f"{ORIGIN}/weekly/{p['slug']}/", f"{ORIGIN}/ar/weekly/{p['slug']}/", p["date"], "never")
    text = text.replace("</urlset>", "\n".join(entries) + "\n</urlset>")
    path.write_text(text)


def main() -> None:
    ar_posts = {p["slug"]: p for p in load_ar_posts()}
    posts = []
    for slug, meta in ar_posts.items():
        md = ROOT / "daily" / slug / "index.md"
        if slug == "2026-12-22":
            # Keep the existing hand-built English supermoon page; still list it.
            title = "Supermoon: A word born with an astrologer .. Source: Closest supermoon since January 2018"
            excerpt = (
                "An NWM report on the supermoon of 24 December 2026: the word Supermoon was coined by an American astrologer in 1979, "
                "the phenomenon itself is real and measured, and a supermoon appears up to 8% wider than an average full moon."
            )
            posts.append({
                "title": title,
                "date": meta["date"],
                "slug": slug,
                "excerpt": excerpt,
                "tags": ["NWM", "Witness page", "Supermoon", "Astronomy"],
                "section": meta.get("section", "witness"),
            })
            continue
        if not md.exists():
            print("missing", md)
            continue
        posts.append(build_daily_issue(slug, meta))
        print("built daily", slug)

    ar_issues = {p["slug"]: p for p in load_ar_issues()}
    issues = []
    for slug, meta in ar_issues.items():
        md = ROOT / "weekly" / slug / "index.md"
        if not md.exists():
            print("missing", md)
            continue
        issues.append(build_weekly_issue(slug, meta))
        print("built weekly", slug)

    (ROOT / "daily" / "posts.json").write_text(json.dumps(posts, ensure_ascii=False, indent=2) + "\n")
    (ROOT / "weekly" / "issues.json").write_text(json.dumps(issues, ensure_ascii=False, indent=2) + "\n")
    if posts:
        build_daily_hub(posts)
    if issues:
        build_weekly_hub(issues)
    write_feed(posts, issues)
    update_sitemap(posts, issues)
    print("hubs, feed, sitemap updated")


if __name__ == "__main__":
    main()
