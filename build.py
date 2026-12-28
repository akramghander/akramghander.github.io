#!/usr/bin/env python3
"""Generate the static Akram Ghander hub (GitHub Pages-ready)."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORIGIN = "https://akramghander.com"
OLD_HUB = "https://sites.google.com/view/akram4life"
PERSON_ID = f"{ORIGIN}/#person"
ORCID = "https://orcid.org/0009-0009-5967-9250"
ORCID_ID = "0009-0009-5967-9250"
SCHEMA_OUT = ROOT / "schema" / "person.json"
# Site-wide Person/WebSite JSON-LD is FROZEN. Source of truth is the committed schema/person.json
# (the original anchor-article schema.json is no longer on the box); it is re-embedded verbatim.
ARTICLE_SCHEMA = SCHEMA_OUT

# Approved site identity paragraph (Akram, 2026-12-11): visible on the homepages + home meta descriptions.
SITE_INTRO_AR = "أكرم غندر (مهندس الوعي) باحث مستقل وكاتب من مصر، وصاحب منهج الشاهد المحايد (NWM) لفحص المعلومة: بدأت منين، وكبرت إزاي، ووزنها الحقيقي قد إيه. مؤلف كتاب «بين العلم والسحر»، وصاحب قاعدة الـ3 سطور اللي بتخلي الذكاء الاصطناعي يعلّم مصدر كل معلومة، وبيكتب نشرة يومية وأسبوعية بالعربي. وعنده أكثر من 15 سنة خبرة في التسويق التجاري والعمليات."
SITE_INTRO_EN = "Akram Ghander (مهندس الوعي) is an independent researcher and author in Egypt and the creator of the Neutral Witness Methodology (NWM), a way to trace where a claim started, how it spread, and how much weight it really carries. He wrote Between Science and Magic, created the 3-line prompting rule that makes AI label the evidence behind each claim, and publishes an Arabic daily and weekly newsletter. He has 15+ years in trade marketing and operations."

NWM_SUMMARY_AR = (
    "منهج الشاهد المحايد (NWM, Neutral Witness Methodology): تُوسم كل معلومة حسب مصدرها "
    "(علم مؤكد، علم تجريبي / قيد البحث، رمزية ثقافية، أو نص ديني)، تُرسم الحافة بين الأنواع، ويُترك الحكم للقارئ."
)
NWM_SUMMARY_EN = (
    "The Neutral Witness Methodology (NWM) tags each claim by its source (established science, "
    "experimental science / ongoing research, cultural symbolism, or religious text), draws the edge between them, and leaves the judgment to the reader."
)

NWM_TITLE = "The Neutral Witness Methodology: A Layered Framework for Cross-Disciplinary Evidence Presentation"
SPACE_TITLE = "Space Weather and Plasma Astrophysics: A Neutral Witness Analytical Framework for Morphological Convergence in Ancient Petroglyphs"
CR_TITLE = "Conditional Resonance ..... Micro-Electromagnetic Coupling Between Crystal Lattices and Human Brainwaves as a Function of Individual Biological Sensitivity"
BOOK_EN = "Between Science and Magic: Your AI Cosmic Agent"
BOOK_AR = "بين العلم والسحر"
ASIN_EN = "B0H1Z54YFD"
ASIN_AR = "B0GX2SM22Z"
ISBN = "9798197143372"
DOI_NWM = "https://doi.org/10.5281/zenodo.23126628"
DOI_NWM_CONCEPT = "https://doi.org/10.5281/zenodo.22133791"
DOI_SPACE = "https://doi.org/10.5281/zenodo.24474058"
DOI_CR = "https://doi.org/10.5281/zenodo.22141871"
DOI_CR_CONCEPT = "https://doi.org/10.5281/zenodo.21105529"
DOI_CR_AR = "https://doi.org/10.5281/zenodo.21129204"  # Arabic version (concept DOI; version 21129205)
CR_AR_TITLE = "الرنين المشروط: التقرين الكهرومغناطيسي الدقيق بين الشبكات البلورية والموجات الدماغية كدالة في الحساسية البيولوجية الفردية"
OSF = "https://osf.io/gjxq2"
BTOP = "https://btop.agency/"
BTOP_AR = "https://btop.agency/ar/"  # confirmed HTTP 200

SCHEMA_SOURCE = "built-in (article schema not found at generate time)"


X_URL = "https://x.com/akramghander"  # main X account (approved 2026-12-13)
X_OLD_URL = "https://x.com/AkramGhander3"  # older account, kept in sameAs only
BSM_AR_KINDLE = f"https://www.amazon.com/dp/{ASIN_AR}"
BSM_EN_KINDLE = f"https://www.amazon.com/dp/{ASIN_EN}"
ANOMALY_AR_KINDLE = "https://www.amazon.com/dp/B0HB2BZNWW"
ANOMALY_EN_PAPERBACK = "https://www.amazon.com/dp/B0HTD9QRBQ"
ANOMALY_EN_KINDLE = "https://www.amazon.co.uk/dp/B0H8L2TPM7"
# Hand-maintained static landings in this folder. build.py must not generate or overwrite their index.html files:
#   anomaly-files/ and ar/anomaly-files/
#   between-science-and-magic/ and ar/between-science-and-magic/
#   ar/daily/ and ar/weekly/ (newsletter trees, see HAND_MAINTAINED_TREES; feed.xml is also hand-maintained)
# ---- Subscribe menu (free «اشترك» / Subscribe), footer variant. Markup is mirrored on the hand-maintained newsletter trees
# (ar/daily, ar/weekly use the card variant from their _template.html). Behaviour: assets/js/subscribe.js.
# EMAIL SLOT: the «By email / بالإيميل» entry is a placeholder until Kit is connected; set EMAIL_FORM.action in assets/js/subscribe.js.
_SUB_T = {
    "ar": dict(btn="اشترك", label="طرق الاشتراك", email="بالإيميل", soon="قريبًا", email_h="هنفعّل الاشتراك بالإيميل قريبًا.",
               rss_h="تابع في أي قارئ أخبار", sub_h="اشترك هناك وتوصلك المقالات على إيميلك", med_h="تابع مقالاتي على Medium"),
    "en": dict(btn="Subscribe", label="Ways to subscribe", email="By email", soon="Coming soon", email_h="Email subscription is coming soon.",
               rss_h="Follow in any news reader", sub_h="Subscribe there and get new posts by email", med_h="Follow my articles on Medium"),
}


def sub_menu_footer(lang, ind="        "):
    t = _SUB_T[lang]
    lines = [
        '<div class="sub-menu sub-foot" data-sub-menu>',
        f'  <button class="sub-btn" type="button" aria-expanded="false" aria-controls="sub-panel-foot">{t["btn"]}</button>',
        f'  <div class="sub-panel" id="sub-panel-foot" role="group" aria-label="{t["label"]}">',
        '    <ul>',
        '      <!-- EMAIL SLOT: placeholder until Kit is connected. Not a form. To enable, set EMAIL_FORM.action in /assets/js/subscribe.js (single place); the script turns this item into the real form. -->',
        f'      <li class="sub-soon" data-sub-email aria-disabled="true"><span class="sub-t">{t["email"]}<span class="sub-badge">{t["soon"]}</span></span><span class="sub-h">{t["email_h"]}</span></li>',
        f'      <li><a href="/feed.xml"><span class="sub-t">RSS</span><span class="sub-h">{t["rss_h"]}</span></a></li>',
        f'      <li><a href="https://akramghander.substack.com/" target="_blank" rel="noopener noreferrer"><span class="sub-t">Substack</span><span class="sub-h">{t["sub_h"]}</span></a></li>',
        f'      <li><a href="https://medium.com/@akramghander5" target="_blank" rel="noopener noreferrer"><span class="sub-t">Medium</span><span class="sub-h">{t["med_h"]}</span></a></li>',
        '    </ul>',
        '  </div>',
        '</div>']
    return ("\n" + ind).join(lines)


SUBSTACK_HOME = "https://akramghander.substack.com/"  # verified HTTP 200 and canonical, 4 Dec 2026
OG_IMAGE = f"{ORIGIN}/assets/img/og-share.jpg"


def _rewrite_schema_ids(node):
    """Approved cutover: move identity URLs from the Google Sites hub to GitHub Pages."""
    if isinstance(node, dict):
        return {k: _rewrite_schema_ids(v) for k, v in node.items()}
    if isinstance(node, list):
        return [_rewrite_schema_ids(v) for v in node]
    if isinstance(node, str) and node.startswith(OLD_HUB):
        return ORIGIN + "/" + node[len(OLD_HUB):].lstrip("/") if node != OLD_HUB else ORIGIN + "/"
    return node


def load_schema() -> dict:
    global SCHEMA_SOURCE
    if not ARTICLE_SCHEMA.is_file():
        raise SystemExit("schema/person.json not found; refusing to invent a second graph.")
    data = _rewrite_schema_ids(json.loads(ARTICLE_SCHEMA.read_text(encoding="utf-8")))
    # Ensure approved X handle is in Person sameAs after cutover.
    graph = data.get("@graph", [data])
    for node in graph:
        if node.get("@type") == "Person":
            node["@id"] = PERSON_ID
            if node.get("url") in (OLD_HUB, ORIGIN, ORIGIN + "/", None):
                node["url"] = ORIGIN + "/"
            same = list(node.get("sameAs") or [])
            if X_URL not in same:
                # Main X account goes first, right before the older one (both stay in sameAs).
                if X_OLD_URL in same:
                    same.insert(same.index(X_OLD_URL), X_URL)
                else:
                    same.append(X_URL)
            if X_OLD_URL not in same:
                same.append(X_OLD_URL)
            node["sameAs"] = same
            desc = node.get("description")
            if isinstance(desc, str):
                node["description"] = desc.replace(
                    "space weather — including the preprint Conditional Resonance — with",
                    "space weather (including the preprint Conditional Resonance) with",
                )
            break
    SCHEMA_SOURCE = f"imported from {ARTICLE_SCHEMA}, Person @id cut over to {PERSON_ID}"
    return data


def esc(s: str) -> str:
    return html.escape(s, quote=True)


NAV = {
    "ar": [
        ("/ar/", "الرئيسية"),
        ("/ar/about/", "نبذة عن أكرم"),
        ("/ar/videos/", "مهندس الوعي والمعرفة"),
        ("/ar/books/", "الكتب"),
        ("/ar/articles/", "المقالات"),
        ("/ar/daily/", "النشرة"),
        ("/ar/research/", "البحث العميق"),
        ("/ar/prompt-engineering/", "هندسة الأوامر"),
        ("/ar/self-development/", "تطوير الذات والأعمال"),
    ],
    "en": [
        ("/", "Home"),
        ("/about/", "About Akram"),
        ("/videos/", "Videos"),
        ("/books/", "Books"),
        ("/articles/", "Articles"),
        ("/daily/", "Newsletter"),
        ("/research/", "Deep research"),
        ("/prompt-engineering/", "Prompt engineering"),
        ("/self-development/", "Self-development & work"),
    ],
}

PAIRS = {
    "home": ("/ar/", "/"),
    "books": ("/ar/books/", "/books/"),
    "book1": ("/ar/between-science-and-magic/", "/between-science-and-magic/"),
    "book2": ("/ar/anomaly-files/", "/anomaly-files/"),
    "book3": ("/ar/books/from-matrix-to-faith/", "/books/from-matrix-to-faith/"),
    "ask": ("/ar/ask-and-solve/", "/ask-and-solve/"),
    "research": ("/ar/research/", "/research/"),
    "videos": ("/ar/videos/", "/videos/"),
    "articles": ("/ar/articles/", "/articles/"),
    "prompts": ("/ar/prompt-engineering/", "/prompt-engineering/"),
    "self": ("/ar/self-development/", "/self-development/"),
    "links": ("/ar/links/", "/links/"),
}

# Titles below are display titles: faithful cleanups of the real titles (no hashtags, emoji or cut-offs).
# Links are exactly the original URLs. Dates are ISO and formatted per language by fmt_date().
# Topic keys: nwm = The Neutral Witness Method, ai = The AI Era, aware = Consciousness, other.
MONTHS_AR = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fmt_date(iso: str, lang: str) -> str:
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {(MONTHS_AR if lang == 'ar' else MONTHS_EN)[m - 1]} {y}"


TOPIC_HEADINGS = {
    "ar": {"nwm": "منهج الشاهد المحايد", "ai": "عصر الـ AI", "aware": "الوعي", "other": "حاجات تانية"},
    "en": {"nwm": "The Neutral Witness Method", "ai": "The AI Era", "aware": "Consciousness", "other": "Other"},
}
TOPIC_ORDER = ["nwm", "ai", "aware", "other"]

# ---- Media data layer -------------------------------------------------------------------------------
# data/media.json is the single source of truth for every article, video and reel listed on the site
# (display_title, topic, featured, hidden, expires...). Pages are only rendered from it. The feed puller
# (scripts/pull_feeds.py) can only ADD new items, hidden and flagged needs_review, and never edits curated ones.
MEDIA_JSON = ROOT / "data" / "media.json"


def load_media(today: str | None = None) -> dict:
    import datetime as _dt
    doc = json.loads(MEDIA_JSON.read_text(encoding="utf-8"))
    today = today or _dt.date.today().isoformat()
    ids = set()
    visible = []
    for it in doc["items"]:
        if it["id"] in ids:
            raise SystemExit(f"data/media.json: duplicate id {it['id']}")
        ids.add(it["id"])
        if it["topic"] not in doc["topics"]:
            raise SystemExit(f"data/media.json: bad topic for {it['id']}")
        if it.get("hidden") or it.get("needs_review"):
            continue
        if it.get("expires") and it["expires"] < today:  # auto-hide once the date has passed
            continue
        visible.append(it)
    doc["visible"] = sorted(visible, key=lambda x: x["date"], reverse=True)  # stable: file order breaks ties
    return doc


MEDIA = load_media()
BEYOND_GEO_TITLE = "What’s Beyond GEO? Prepare Your Digital Infrastructure for ADO & ARO"  # same as its display_title in the data file


def _lst(platform: str) -> list[tuple[str, str, str, str]]:
    return [(i["display_title"], i["url"], i["date"], i["topic"]) for i in MEDIA["visible"] if i["platform"] == platform]


# (display title, url, ISO date, topic) -- same shapes as before, now derived from data/media.json
SUBSTACK = _lst("Substack")
MEDIUM = _lst("Medium")
YOUTUBE = _lst("YouTube")
YOUTUBE_EN = [(i.get("display_title_en") or i["display_title"], i["url"], i["date"], i["topic"])
              for i in MEDIA["visible"] if i["platform"] == "YouTube"]
# (display title, instagram url, facebook url, ISO date, topic)
REELS = [(i["display_title"], i["urls"]["instagram"], i["urls"]["facebook"], i["date"], i["topic"])
         for i in MEDIA["visible"] if i["kind"] == "reel"]
REELS_EN = [(i.get("display_title_en") or i["display_title"], i["urls"]["instagram"], i["urls"]["facebook"], i["date"], i["topic"])
            for i in MEDIA["visible"] if i["kind"] == "reel"]
# Featured items (shown in the "Start here" block, so not repeated in the topic groups there)
START_URLS = {i["url"] for i in MEDIA["visible"] if i.get("featured") and i.get("url")}


def page_shell(*, lang: str, pair: str | None, path: str, title: str, description: str,
               current_nav: str, body: str, schema: dict, extra_js: str | None = None,
               ar_only: bool = False, footer_btop: bool = True, extra_head: str = "",
               og_type: str = "website") -> str:
    # ar_only=True: Arabic-only page (newsletter section): no hreflang pair, no language toggle.
    # footer_btop=False: omit the B.Top footer link (newsletter section must not carry B.Top).
    ar_url, en_url = PAIRS[pair] if pair else (path, path)
    dir_attr = "rtl" if lang == "ar" else "ltr"
    html_lang = "ar" if lang == "ar" else "en"
    canon = ORIGIN + path
    if not canon.endswith("/") and "." not in path.rsplit("/", 1)[-1]:
        canon += "/"
    nav_items = []
    for href, label in NAV[lang]:
        cur = ' aria-current="page"' if href == current_nav else ""
        nav_items.append(f'<a href="{href}"{cur}>{esc(label)}</a>')
    if ar_only:
        lang_toggle = ""
    elif lang == "en":
        lang_toggle = f'<a class="lang-toggle" href="{ar_url}" lang="ar" hreflang="ar" title="العربية">العربية</a>'
    else:
        lang_toggle = f'<a class="lang-toggle" href="{en_url}" lang="en" hreflang="en" title="English">EN</a>'
    schema_json = json.dumps(schema, ensure_ascii=False, indent=2)
    brand_href = "/ar/" if lang == "ar" else "/"
    skip = "تخطي إلى المحتوى" if lang == "ar" else "Skip to content"
    nav_label = "القسم" if lang == "ar" else "Sections"
    home_l = "الرئيسية" if lang == "ar" else "Home"
    links_l = "الروابط الرسمية" if lang == "ar" else "Official links"
    og_locale = "ar_EG" if lang == "ar" else "en_US"
    og_locale_alt = "en_US" if lang == "ar" else "ar_EG"
    og_img_alt = "Akram Ghander | أكرم غندر | مهندس الوعي والمعرفة"
    title = title.replace(" — ", " | ")
    description = description.replace(" — ", " ").replace(" —", ".")
    js = f'\n  <script src="{extra_js}" defer></script>' if extra_js else ""
    if ar_only:
        hreflang_links = ""
    else:
        hreflang_links = (
            f'  <link rel="alternate" hreflang="en" href="{esc(ORIGIN + en_url)}">\n'
            f'  <link rel="alternate" hreflang="ar" href="{esc(ORIGIN + ar_url)}">\n'
            f'  <link rel="alternate" hreflang="x-default" href="{esc(ORIGIN + en_url)}">\n'
        )
    # Home pages only: quiet founder mention on the footer B.Top link (NWM stays the hero focus).
    if path in ("/", "/ar/"):
        btop_label = ("مؤسس B.Top — خدمات متكاملة للبيزنس أونلاين" if lang == "ar"
                      else "Founder of B.Top — integrated online-business services")
    else:
        btop_label = "B.Top"
    btop_footer = (f'        <a href="{BTOP}" target="_blank" rel="noopener noreferrer">{esc(btop_label)}</a>\n'
                   if footer_btop else "")
    feed_label = "النشرة (RSS)" if lang == "ar" else "Newsletter RSS"
    feed_title = "النشرة | أكرم غندر" if lang == "ar" else "Newsletter (Arabic) | Akram Ghander"
    return f"""<!DOCTYPE html>
<html lang="{html_lang}" dir="{dir_attr}">
<head>
  <meta charset="utf-8">
  <meta name="google-site-verification" content="_K-vgP65lkPvAeruTeXYQ9M4Zilnv3rNxq7S_HDvg38" />
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="only light">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="canonical" href="{esc(canon)}">
{hreflang_links}  <link rel="alternate" type="application/rss+xml" title="{feed_title}" href="/feed.xml">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{esc(canon)}">
  <meta property="og:locale" content="{og_locale}">
  <meta property="og:locale:alternate" content="{og_locale_alt}">
  <meta property="og:image" content="{esc(OG_IMAGE)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(og_img_alt)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{esc(OG_IMAGE)}">
  <meta name="twitter:image:alt" content="{esc(og_img_alt)}">
  <meta name="twitter:site" content="@akramghander">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@450;600;700&family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/site.css">
  <script src="/assets/js/subscribe.js" defer></script>
  <script src="/assets/js/lines.js" defer></script>
  <script type="application/ld+json">
{schema_json}
  </script>{extra_head}{js}
</head>
<body>
  <a class="skip" href="#main">{skip}</a>
  <header class="site-header">
    <input type="checkbox" id="nav-toggle" class="nav-toggle">
    <div class="header-inner">
      <a class="brand" href="{brand_href}">{"Akram Ghander | أكرم غندر" if lang == "ar" else "Akram Ghander"}<small>{"مهندس الوعي والمعرفة" if lang == "ar" else "Consciousness &amp; Knowledge Engineer"}</small></a>
      <label class="nav-burger" for="nav-toggle" aria-label="{nav_label}"><span></span></label>
      <nav class="main" aria-label="{nav_label}">{''.join(nav_items)}</nav>
      {lang_toggle}
    </div>
  </header>
  <main id="main">
    {body}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <div class="who">{"مهندس الوعي والمعرفة" if lang == "ar" else "Consciousness &amp; Knowledge Engineer"} | Akram Ghander</div>
      {FOOTER_TAG_AR if lang == "ar" else FOOTER_TAG_EN}
      <div class="fnav">
        <a href="{brand_href}">{home_l}</a>
        <a href="{'/ar/videos/' if lang=='ar' else '/videos/'}">{'مهندس الوعي والمعرفة' if lang=='ar' else 'Videos'}</a>
        <a href="{'/ar/links/' if lang=='ar' else '/links/'}">{links_l}</a>
        <a href="https://www.amazon.com/author/akramghander">Amazon</a>
        <a href="{ORCID}">ORCID</a>
{btop_footer}        <a href="{SUBSTACK_HOME}" target="_blank" rel="noopener noreferrer">Substack</a>
        <a href="{X_URL}">X @akramghander</a>
        <a href="/feed.xml">{feed_label}</a>
        {sub_menu_footer(lang)}
      </div>
      <small>{"© 2026 Akram Ghander | أكرم غندر" if lang == "ar" else "© 2026 Akram Ghander"}</small>
    </div>
  </footer>
</body>
</html>
"""


FOOTER_TAG_AR = '<div class="tag" lang="ar" dir="rtl">اعرف المعلومة جت منين… وتقيلة قد إيه</div>'
FOOTER_TAG_EN = '<div class="tag" lang="en" dir="ltr">“Know where it came from. Weigh what it\'s worth.”</div>'


def _media_item(item_id: str) -> dict:
    return next(i for i in MEDIA["visible"] if i["id"] == item_id)


def nwm_example(lang: str) -> str:
    """Home: applied NWM example. The 3 lines are Akram's article title, verbatim from data/media.json."""
    if lang == "ar":
        it = _media_item("substack:ai")
        lines = it["display_title"].split(" .. ")
        lines_html = "".join(f"<p>{esc(l)}</p>" for l in lines)
        return f"""
    <section class="section" id="nwm-example">
      <div class="wrap">
        <h2>مثال تطبيقي: قاعدة الـ3 سطور</h2>
        <p class="intro">منهج الشاهد المحايد (NWM) في استخدام يومي مع الذكاء الاصطناعي.</p>
        <div class="cards nwm-example"><article class="card">
          <div class="nwm-lines">{lines_html}</div>
          <dl class="nwm-chain">
            <div><dt>الأصل</dt><dd><a href="https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/" target="_blank" rel="noopener noreferrer">بوستي على Reddit في r/PromptEngineering (22 نوفمبر 2026)</a></dd></div>
            <div><dt>التضخيم</dt><dd><a href="https://mozhenzhen.com/news/fenjue-daily-20261122" target="_blank" rel="noopener noreferrer">نشرة Fenjue Daily على Mozhenzhen (22 نوفمبر 2026)</a></dd></div>
            <div class="edge"><dt>الحافة</dt><dd>تقدر تعرف كل جملة جاية منين، مش إن الإجابة بقت أدق لوحدها.</dd></div>
          </dl>
          <p>في تجربة أولية على Claude، نسبة الجمل المعلَّمة بمصدرها طلعت من 0% لحوالي 90%.</p>
          <p><a href="{esc(it["url"])}" target="_blank" rel="noopener noreferrer">اقرأ المقال على Substack</a></p>
          <p><a class="go" href="/ar/prompt-engineering/#three-lines">التفاصيل في صفحة هندسة الأوامر →</a></p>
          <p class="nwm-stamp" aria-hidden="true">أرشيف NWM</p>
        </article></div>
      </div>
    </section>"""
    it = _media_item("medium:tag-the-source-draw-the-edge-leave-the-judgement-a0834c17e9e7")
    lines = [l if l.endswith(".") else l + "." for l in it["display_title"].split(". ")]
    lines_html = "".join(f"<p>{esc(l)}</p>" for l in lines)
    return f"""
    <section class="section" id="nwm-example">
      <div class="wrap">
        <h2>An applied example: the 3-line rule</h2>
        <p class="intro">The Neutral Witness Methodology (NWM) in everyday use with AI.</p>
        <div class="cards nwm-example"><article class="card">
          <div class="nwm-lines">{lines_html}</div>
          <dl class="nwm-chain">
            <div><dt>Origin</dt><dd><a href="https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/" target="_blank" rel="noopener noreferrer">Akram's post on Reddit, r/PromptEngineering (Nov 22, 2026)</a></dd></div>
            <div><dt>Amplification</dt><dd><a href="https://mozhenzhen.com/news/fenjue-daily-20261122" target="_blank" rel="noopener noreferrer">Mozhenzhen's Fenjue Daily (Nov 22, 2026)</a></dd></div>
            <div class="edge"><dt>Edge</dt><dd>You can see where each claim comes from; it does not make answers more accurate by itself.</dd></div>
          </dl>
          <p>In an early pilot with Claude, the share of claims labeled with their source rose from 0% to about 90%.</p>
          <p><a href="{esc(it["url"])}" target="_blank" rel="noopener noreferrer">Read the article on Medium</a></p>
          <p><a class="go" href="/prompt-engineering/#three-lines">Details on the prompt engineering page →</a></p>
          <p class="nwm-stamp" aria-hidden="true"><bdi lang="ar" dir="rtl">أرشيف NWM</bdi></p>
        </article></div>
      </div>
    </section>"""


def inquiry_space(lang: str) -> str:
    """Self-development: the Inquiry Space (added next to the existing content; existing text unchanged)."""
    if lang == "ar":
        return f"""
    <section class="section" id="inquiry-space"><div class="wrap">
      <h2>مساحة السؤال والنقاش: تفكيك الجدل</h2>
      <div class="prose">
        <p>عندك سؤال عليه جدل؟ هاته هنا.</p>
        <p>هنفكّه بطريقة منهج الشاهد المحايد (NWM):</p>
        <p>نفصل المصادر عن بعض.</p>
        <p>ونعلّم كل جملة: ده دليل، ولا رأي، ولا ادعاء.</p>
        <p>الهدف صورة أوضح، مش حكم نهائي.</p>
        <p>ابعت سؤالك من <a href="#question-form">نموذج السؤال</a>.</p>
        <p>المنهج منشور كورقة على <a href="{DOI_NWM}" target="_blank" rel="noopener noreferrer">Zenodo</a>.</p>
      </div>
      <p class="boundary">مساحة للتحليل المعرفي والتوعية، مش بديل عن العلاج النفسي أو الاستشارة الطبية.</p>
    </div></section>"""
    return f"""
    <section class="section" id="inquiry-space"><div class="wrap">
      <h2>The Inquiry Space: Untangling Controversy</h2>
      <div class="prose">
        <p>Have a question people argue about? Bring it here.</p>
        <p>We take it apart with the NWM Method:</p>
        <p>Keep the sources separate.</p>
        <p>Label each statement: evidence, opinion, or claim.</p>
        <p>The aim is a clearer picture, not a final verdict.</p>
        <p>Send your question with the <a href="#question-form">question form</a>.</p>
        <p>The method is published as a paper on <a href="{DOI_NWM}" target="_blank" rel="noopener noreferrer">Zenodo</a>.</p>
      </div>
      <p class="boundary">An educational and analytical space, not therapy, counseling, or medical advice.</p>
    </div></section>"""


def identity_copy(lang: str) -> tuple[str, str, str]:
    if lang == "ar":
        return NWM_SUMMARY_AR, (
            "أشتغل عند تقاطع الذكاء الاصطناعي والوعي وسلوك الإنسان. "
            "أضع ما يُقاس وما يُقال على طاولة واحدة، من غير ما أخلط الأنواع."
        ), "إيه اللي جاي بسببه؟"
    return NWM_SUMMARY_EN, (
        "An independent researcher and author, working at the intersection of artificial intelligence, "
        "consciousness, and human behavior. I place what can be measured and what is said on the same table, "
        "without mixing the two."
    ), "What brings you here?"


def path_cards(lang: str) -> str:
    if lang == "ar":
        cards = [
            ("فيديو", "مهندس الوعي والمعرفة", "الفيديوهات: كل فيديو بعنوانه، ورابط مباشر إليه.", "شوف الفيديوهات", "/ar/videos/", False),
            ("كتب", "الكتب والشراء", "كل كتاب بشرحه وروابط الشراء، وتحتيه روابط الفيديوهات المتعلقة به.", "شوف الكتب", "/ar/books/", False),
            ("مقالات", "المقالات", "كل مقال بعنوانه، ورابط مباشر إليه.", "اقرأ المقالات", "/ar/articles/", False),
            ("خدمة", "تطوير الذات كتعديل سلوكي", "ابعت سؤالًا وتواصل بالرسائل. مش علاج ومش ادعاء معالجة.", "ابعت سؤال", "/ar/self-development/", False),
            ("هندسة الأوامر", "هندسة الأوامر", "من كتاب بين العلم والسحر، مع «خريطتي الذهبية».", "ادخل المسار", "/ar/prompt-engineering/", False),
            ("بحث", "مساحة البحث العميق والأبحاث", "البحث العميق: المقالات والكتب. الأبحاث: أوراق Zenodo مع ORCID وOSF.", "ادخل المساحة", "/ar/research/", False),
        ]
    else:
        cards = [
            ("Videos", "Consciousness & Knowledge Engineer", "The videos: each one by its title, with a direct link.", "Watch the videos", "/videos/", False),
            ("Books", "Books and buying", "Each book with an explanation, buy links, and links down to videos about that book.", "See the books", "/books/", False),
            ("Articles", "Articles", "Each article by its title, with a direct link.", "Read the articles", "/articles/", False),
            ("A service", "Self-development as behavior modification", "Send a question and get in touch by message. Not therapy, and not a treatment claim.", "Send a question", "/self-development/", False),
            ("Prompt engineering", "Prompt engineering", "Tied to Science and Magic and to the Golden Map system.", "Enter this path", "/prompt-engineering/", False),
            ("Research", "Deep research & research", "Deep research: articles and books. Research: Zenodo papers, with ORCID and OSF.", "Enter this space", "/research/", False),
        ]
    out = []
    for tag, title, blurb, go, href, ext in cards:
        extra = ' class="path-card external" target="_blank" rel="noopener noreferrer"' if ext else ' class="path-card"'
        out.append(
            f'<a{extra} href="{esc(href)}"><span class="tag">{esc(tag)}</span>'
            f"<h3>{esc(title)}</h3><p>{esc(blurb)}</p><span class=\"go\">{esc(go)} →</span></a>"
        )
    return '<div class="paths">' + "".join(out) + "</div>"


HERO_LINES_SVG = """<svg class="cl-lines cl-rings" viewBox="0 0 400 400" aria-hidden="true" focusable="false">
        <g class="cl-rot" fill="none">
          <circle cx="200" cy="200" r="190" stroke="#3d4a2a" stroke-width=".9" stroke-opacity=".5"/>
          <circle cx="200" cy="200" r="150" stroke="#7d93a8" stroke-width=".9" stroke-opacity=".6" stroke-dasharray="2 7"/>
          <circle cx="200" cy="200" r="112" stroke="#55663a" stroke-width="1" stroke-opacity=".55"/>
          <circle cx="200" cy="10" r="3.5" fill="#b08d3c" fill-opacity=".7" class="cl-dot"/>
        </g>
        <g class="cl-rot cl-rev" fill="none">
          <circle cx="200" cy="200" r="170" stroke="#7d93a8" stroke-width=".6" stroke-opacity=".5" stroke-dasharray="40 12 4 12"/>
          <circle cx="200" cy="200" r="76" stroke="#4a4a26" stroke-width="1" stroke-opacity=".55"/>
          <circle cx="200" cy="200" r="40" stroke="#7d93a8" stroke-width=".7" stroke-opacity=".5" stroke-dasharray="3 5"/>
          <circle cx="370" cy="200" r="2.5" fill="#7d93a8" fill-opacity=".8" class="cl-dot"/>
        </g>
      </svg>
      <svg class="cl-lines cl-waves" viewBox="0 0 1200 260" preserveAspectRatio="none" aria-hidden="true" focusable="false">
        <g fill="none">
          <path class="cl-drift" d="M-60 140 C 140 80, 300 200, 500 140 S 860 80, 1060 140 S 1300 200, 1300 140" stroke="#3d4a2a" stroke-width=".9" stroke-opacity=".35"/>
          <path class="cl-drift cl-d2" d="M-60 170 C 160 120, 320 230, 520 170 S 880 110, 1080 170 S 1300 220, 1300 170" stroke="#7d93a8" stroke-width=".8" stroke-opacity=".32"/>
          <path class="cl-drift" d="M-60 110 C 120 60, 280 160, 480 110 S 840 60, 1040 110 S 1300 160, 1300 110" stroke="#55663a" stroke-width=".7" stroke-opacity=".3"/>
        </g>
      </svg>"""


INTERVIEW_URL = "https://www.youtube.com/watch?v=0xOn5kWWMTU"


def home_page(lang: str) -> str:
    nwm, bio, choose = identity_copy(lang)
    if lang == "ar":
        kicker = "الصفحة العربية"
        choose_intro = "اختار المسار الأقرب للي جاي بسببه. كل كارت بيودّيك لمساحته."
        orcid_l = "المعرّف البحثي"
    else:
        kicker = "Independent researcher and author"
        choose_intro = "Choose the path closest to what brought you here. Each card opens that space."
        orcid_l = "ORCID"
    # Author photos: real frames from the Cairo Drama Plus interview (ordinary photo edits only, no AI).
    if lang == "ar":
        p_alt = "أكرم غندر، صورة أبيض وأسود من لقائه على قناة كايرو دراما بلس"
        i_alt = "أكرم غندر في استوديو برنامج «أحلى يوم» على قناة كايرو دراما بلس أثناء اللقاء، وشعار القناة في الركن"
        i_cap = "من لقائي على كايرو دراما بلس، برنامج «أحلى يوم»"
        beach_alt = "أكرم غندر على صخور البحر"
        beach_cap = "أكرم غندر"
    else:
        p_alt = "Akram Ghander, black-and-white portrait from his interview on Cairo Drama Plus"
        i_alt = "Akram Ghander in the studio of «Ahla Yom» on Cairo Drama Plus during the interview, with the channel logo in the corner"
        i_cap = "From my interview on Cairo Drama Plus, «Ahla Yom»"
        beach_alt = "Akram Ghander on the rocks by the sea"
        beach_cap = "Akram Ghander"
    portrait = f"""
        <figure class="print-figure print-portrait">
          <div class="print-photo">
            <picture>
              <source type="image/webp" srcset="/assets/img/akram/akram-portrait-bw.webp">
              <img src="/assets/img/akram/akram-portrait-bw.jpg" width="650" height="812" alt="{esc(p_alt)}" fetchpriority="high" decoding="async">
            </picture>
          </div>
        </figure>"""
    interview = f"""
    <section class="section print-section" id="interview-photo">
      <div class="wrap">
        <figure class="print-figure print-landscape">
          <div class="print-photo">
            <a href="{INTERVIEW_URL}" target="_blank" rel="noopener noreferrer">
              <picture>
                <source type="image/webp" srcset="/assets/img/akram/akram-cairo-drama-interview-bw.webp">
                <img src="/assets/img/akram/akram-cairo-drama-interview-bw.jpg" width="1215" height="810" alt="{esc(i_alt)}" loading="lazy" decoding="async">
              </picture>
            </a>
          </div>
          <figcaption><a href="{INTERVIEW_URL}" target="_blank" rel="noopener noreferrer">{esc(i_cap)}</a></figcaption>
        </figure>
        <figure class="print-figure" style="max-width:420px;margin:2rem auto 0">
          <div class="print-photo">
            <picture>
              <source type="image/webp" srcset="/assets/img/akram/akram-beach-color.webp">
              <img src="/assets/img/akram/akram-beach-color.jpg" width="900" height="1167" alt="{esc(beach_alt)}" loading="lazy" decoding="async">
            </picture>
          </div>
          <figcaption>{esc(beach_cap)}</figcaption>
        </figure>
      </div>
    </section>"""
    return f"""
    <section class="hero">
      {HERO_LINES_SVG}
      <div class="wrap hero-grid has-portrait">
        <div>
          <p class="kicker">{esc(kicker)}</p>
          <h1>Akram Ghander | أكرم غندر</h1>
          <p class="alias">{"باحث مستقل · مهندس الوعي والمعرفة" if lang == "ar" else "Independent Researcher · مهندس الوعي والمعرفة"}</p>
          <p class="intro-para">{esc(SITE_INTRO_AR if lang == "ar" else SITE_INTRO_EN)}</p>
          <p class="lede">{esc(bio)}</p>
          <p class="lede">{esc(nwm)}</p>
          <p class="orcid">{orcid_l}: <a href="{ORCID}" dir="ltr">{ORCID_ID}</a></p>
          <div class="hero-actions">
            <a class="btn btn-gold" href="{'/ar/books/' if lang=='ar' else '/books/'}">{"الكتب" if lang=='ar' else "Books"}</a>
            <a class="btn btn-ghost" href="{'/ar/research/' if lang=='ar' else '/research/'}">{"الأبحاث" if lang=='ar' else "Research"}</a>
          </div>
        </div>{portrait}
      </div>
    </section>
    <section class="section" id="paths">
      <div class="wrap">
        <h2>{esc(choose)}</h2>
        <p class="intro">{esc(choose_intro)}</p>
        {path_cards(lang)}
      </div>
    </section>{nwm_example(lang)}{interview}
    """


def buy_buttons() -> str:
    return f"""
      <p class="meta-line">Available now · متاح الآن · ISBN {ISBN} · ASIN EN {ASIN_EN} · ASIN AR {ASIN_AR}</p>
      <div class="btn-row buy-row">
        <a class="btn btn-gold" href="https://www.amazon.com/dp/{ASIN_EN}">Amazon — English (ASIN {ASIN_EN})</a>
        <a class="btn btn-gold" href="https://www.amazon.com/dp/{ASIN_AR}">Amazon — العربية (ASIN {ASIN_AR})</a>
        <a class="btn btn-ghost" href="https://play.google.com/store/books/details?id=AhLaEQAAQBAJ">Google Play</a>
        <a class="btn btn-ghost" href="https://akram4life.gumroad.com/l/sbceco">Gumroad</a>
        <a class="btn btn-ghost" href="https://payhip.com/b/Xio2e">Payhip</a>
        <a class="btn btn-ghost" href="https://www.amazon.com/author/akramghander">Amazon author page</a>
      </div>
    """


def book_viewer(lang: str) -> str:
    if lang == "ar":
        title = "تصفّح صفحة من الكتاب"
        intro = (
            "اختار الكتاب، وبعدين رقم الصفحة، والصورة تفتح هنا. "
            "الصور الحالية placeholders مؤشّرة بوضوح — مش صفحات حقيقية من الكتاب."
        )
        book_l, page_l = "الكتاب", "رقم الصفحة"
        cap = "صورة مؤقتة للصفحة {n} — ليست صفحة حقيقية من الكتاب."
        alt_t = "صورة مؤقتة للصفحة {n} — ليست صفحة حقيقية من الكتاب"
    else:
        title = "Open a book page"
        intro = (
            "Pick a book, then a page number, and that page’s image opens here. "
            "The images below are clearly marked placeholders — not real pages from the book."
        )
        book_l, page_l = "Book", "Page number"
        cap = "Placeholder for page {n} — not a real book page."
        alt_t = "Placeholder for page {n} — not a real book page"
    return f"""
      <div class="viewer" data-placeholder="true">
        <h3>{esc(title)}</h3>
        <p class="intro">{esc(intro)}</p>
        <div class="viewer-controls">
          <label>{esc(book_l)}
            <select id="viewer-book">
              <option value="science-and-magic">{esc(BOOK_EN)}</option>
            </select>
          </label>
          <label>{esc(page_l)}
            <select id="viewer-page">
              <option value="1">1</option>
              <option value="2">2</option>
              <option value="3">3</option>
            </select>
          </label>
        </div>
        <figure>
          <img id="viewer-img" src="/assets/img/pages/science-and-magic-p1-placeholder.jpg" alt="{esc(alt_t.replace('{n}', '1'))}" data-alt-template="{esc(alt_t)}">
          <figcaption id="viewer-caption" data-template="{esc(cap)}">{esc(cap.replace('{n}', '1'))}</figcaption>
        </figure>
      </div>
    """



# Pieces about Science and Magic / Cosmic Agent (used only by the book1_* helpers).
BOOK1_MEDIA = [
    ("كيف تُهيئ بنيتك الرقمية لعصر الوكلاء الأذكياء", "https://akramghander.substack.com/p/38a", "Substack · 22 Oct 2026"),
    (BEYOND_GEO_TITLE, "https://medium.com/@akramghander5/beyond-geo-e33ae9ad708b", "Medium · 22 Oct 2026"),
    ("كتاب بين العلم والسحر (Instagram)", "https://www.instagram.com/akramghander/reel/Dfk3w4YvAHI/", "Instagram · 10 Nov 2026"),
    ("كتاب بين العلم والسحر (Facebook)", "https://www.facebook.com/reel/1610999273626478", "Facebook · 10 Nov 2026"),
]


def related_media_block(lang: str, items: list[tuple[str, str, str]] | None, missing: str) -> str:
    heading = "فيديوهات ومواد عن هذا الكتاب" if lang == "ar" else "Videos and pieces about this book"
    if not items:
        return f'<div class="related-media"><h3>{esc(heading)}</h3><p class="pending">{esc(missing)}</p></div>'
    rows = "".join(
        f'<article class="media-item"><a class="title-link" href="{esc(u)}">{esc(title)}</a>'
        f'<p class="meta">{esc(meta)}</p></article>'
        for title, u, meta in items
    )
    return f'<div class="related-media"><h3>{esc(heading)}</h3><div class="media-list">{rows}</div></div>'


def anomaly_article(lang: str) -> str:
    if lang == "ar":
        return f"""
      <article class="card">
        <div class="book-grid">
          <img class="cover" src="/anomaly-files/img/cover_ar.jpg" alt="غلاف كتاب ملفات الخوارق في الماتريكس لأكرم غندر">
          <div>
            <span class="badge">متاح الآن</span>
            <h2>ملفات الخوارق في الماتريكس</h2>
            <p>أرشيف تحقيقي لـ 42 حالة متتبَّعة المصدر.</p>
            <div class="btn-row">
              <a class="btn btn-ink" href="/ar/anomaly-files/">صفحة الكتاب</a>
              <a class="btn btn-gold" href="{ANOMALY_AR_KINDLE}" target="_blank" rel="noopener noreferrer">Kindle بالعربي على أمازون</a>
            </div>
          </div>
        </div>
      </article>"""
    return f"""
      <article class="card">
        <div class="book-grid">
          <img class="cover" src="/anomaly-files/img/cover_en.jpg" alt="Cover of Anomaly Files in the Matrix by Akram Ghander">
          <div>
            <span class="badge">Available now</span>
            <h2>Anomaly Files in the Matrix</h2>
            <p>ملفات الخوارق في الماتريكس</p>
            <p>An investigative archive of 42 source-traced cases.</p>
            <div class="btn-row">
              <a class="btn btn-ink" href="/anomaly-files/">Book page</a>
              <a class="btn btn-gold" href="{ANOMALY_EN_KINDLE}" target="_blank" rel="noopener noreferrer">Kindle on Amazon</a>
              <a class="btn btn-gold" href="{ANOMALY_EN_PAPERBACK}" target="_blank" rel="noopener noreferrer">Paperback on Amazon · $14.99</a>
            </div>
          </div>
        </div>
      </article>"""


def bsm_article(lang: str) -> str:
    """Between Science and Magic card: same pattern as the Anomaly Files card (page button + buy button)."""
    if lang == "ar":
        return f"""
      <article class="card">
        <div class="book-grid">
          <img class="cover" src="/between-science-and-magic/img/cover_ar.webp" alt="غلاف كتاب بين العلم والسحر لأكرم غندر">
          <div>
            <span class="badge">متاح الآن</span>
            <h2>{esc(BOOK_AR)}</h2>
            <p>{esc(BOOK_EN)}</p>
            <p>دليل عملي — بدون أكواد — لبناء وكيلك الكوني الذكي.</p>
            <div class="btn-row">
              <a class="btn btn-ink" href="/ar/between-science-and-magic/">صفحة الكتاب</a>
              <a class="btn btn-gold" href="{BSM_AR_KINDLE}" target="_blank" rel="noopener noreferrer">Kindle بالعربي على أمازون</a>
            </div>
          </div>
        </div>
      </article>"""
    return f"""
      <article class="card">
        <div class="book-grid">
          <img class="cover" src="/between-science-and-magic/img/cover_en.webp" alt="Cover of BETWEEN SCIENCE AND MAGIC by Akram Ghander">
          <div>
            <span class="badge">Available now</span>
            <h2>{esc(BOOK_EN)}</h2>
            <p>{esc(BOOK_AR)}</p>
            <p>A practical no-code guide to building your AI Cosmic Agent.</p>
            <div class="btn-row">
              <a class="btn btn-ink" href="/between-science-and-magic/">Book page</a>
              <a class="btn btn-gold" href="{BSM_EN_KINDLE}" target="_blank" rel="noopener noreferrer">Kindle on Amazon</a>
            </div>
          </div>
        </div>
      </article>"""


POSTERS = {
    # key: (width, height, Arabic work name, English work name) — AI-made cinematic posters, credits cropped off.
    "knowledge-series": (869, 1200, "«سلسلة المعرفة»", "“The Knowledge Series”"),
    "between-science-and-magic": (884, 1200, "«بين العلم والسحر»", "“Between Science & Magic”"),
    "between-words": (942, 1200, "«بين الكلمات»", "“Between Words”"),
    "neutral-witness": (992, 1200, "«الشاهد المحايد»", "“The Neutral Witness”"),
}
POSTER_CAPTION_AR = "بوستر إيحائي للرحلة الفكرية بشكل سينمائي، اتعمل بالذكاء الاصطناعي."
POSTER_CAPTION_EN = "A cinematic-style poster evoking the intellectual journey, made with AI."


def poster_figure(key: str, lang: str) -> str:
    w, h, name_ar, name_en = POSTERS[key]
    if lang == "ar":
        alt, cap = f"بوستر إيحائي لـ{name_ar}", POSTER_CAPTION_AR
    else:
        alt, cap = f"Evocative poster for {name_en}", POSTER_CAPTION_EN
    src = f"/assets/img/posters/{key}"
    return (
        f'<figure class="poster-figure"><picture>'
        f'<source srcset="{src}.webp" type="image/webp">'
        f'<img src="{src}.jpg" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
        f'</picture><figcaption>{esc(cap)}</figcaption></figure>'
    )


def books_hub(lang: str) -> str:
    viewer = ""  # page viewer hidden until real page scans exist (book_viewer() and the placeholder images are kept)
    if lang == "ar":
        return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">الكتب والشراء</p>
      <h1>الكتب</h1>
      <p class="lede">كتابان متاحان الآن. الكتاب الثالث قريبًا.</p>
    </div></section>
    <section class="section"><div class="wrap">
      {poster_figure("knowledge-series", "ar")}
      {bsm_article("ar")}
      <div style="margin-top:1rem">{anomaly_article("ar")}</div>
      <div class="cards" style="grid-template-columns:1fr;margin-top:1rem">
        <a class="card soon-card" href="/ar/books/from-matrix-to-faith/">
          <span class="badge soon">قريبًا · ديسمبر ٢٠٢٦</span>
          <h3>من الماتريكس للإيمان</h3>
        </a>
      </div>
      {viewer}
    </div></section>
        """
    return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">Books and buying</p>
      <h1>Books</h1>
      <p class="lede">Two books are available now. The third is coming soon.</p>
    </div></section>
    <section class="section"><div class="wrap">
      {poster_figure("knowledge-series", "en")}
      {bsm_article("en")}
      <div style="margin-top:1rem">{anomaly_article("en")}</div>
      <div class="cards" style="grid-template-columns:1fr;margin-top:1rem">
        <a class="card soon-card" href="/books/from-matrix-to-faith/">
          <span class="badge soon">Coming soon · December 2026</span>
          <h3>From the Matrix to Faith</h3>
        </a>
      </div>
      {viewer}
    </div></section>
    """


def book1_ar() -> str:
    return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">متاح الآن</p>
      <h1>{esc(BOOK_AR)}</h1>
      <p class="lede">Your AI Cosmic Agent</p>
      <p class="note">دليل عملي (بدون أكواد برمجية) لبناء وكيلك الكوني الذكي.</p>
    </div></section>
    <section class="section"><div class="wrap prose">
      <blockquote class="quote">«أي تكنولوجيا متقدمة بما يكفي — لا تختلف عن السحر»<cite>آرثر سي. كلارك</cite></blockquote>
      <p>تسمع عن الذكاء الاصطناعي كل يوم. وتسمع عن تطوير الذات، وعن الوعي والروح والعلم.</p>
      <p>هذا كتاب يبني نظامًا عمليًا — بدون كود، بأوامر جاهزة للنسخ (Prompt Only) — لوكيلك الكوني الذكي.</p>
      <p>ستجد فيه فهمًا موثّقًا لأنماط تفكيرك، وكيف يؤثر تركيزك فيما تجذبه من فرص وأفكار، وما يكشفه العلم الحديث في رموز الحضارات وكيف يلتقي بتكنولوجيا اليوم.</p>
      <h2>ماذا ستجد داخل الكتاب</h2>
      <ul class="list">
        <li>العلم وراء تفكيرك — فهم حقيقي وموثّق لأنماط تفكيرك، بدون تبسيط سطحي.</li>
        <li>وكيلك الشخصي — بدون كود — تبنيه بأوامر جاهزة للنسخ والتطبيق الفوري (Prompt Only).</li>
        <li>تردّدك الذهني ونتائجك — كيف تؤثر تركيزاتك الفكرية فعليًا على ما تجذبه من فرص وأفكار.</li>
        <li>حكمة الحضارات القديمة — ما اكتشفه العلم الحديث في رموز الحضارات، وكيف يلتقي بالتكنولوجيا اليوم.</li>
      </ul>
      <div class="cover-row"><img src="/assets/img/cosmic_agent_cover.jpg" alt="غلاف كتاب بين العلم والسحر"></div>
      {buy_buttons()}
      {related_media_block("ar", BOOK1_MEDIA, "")}
      <p><a href="/ar/books/">← كل الكتب وتصفّح الصفحات</a></p>
    </div></section>
    """


def book1_en() -> str:
    return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">Available now</p>
      <h1>{esc(BOOK_EN)}</h1>
      <p class="lede"><bdi lang="ar" dir="rtl">{esc(BOOK_AR)}</bdi></p>
      <p class="note">A practical guide (no coding required) to building your own AI Cosmic Agent. A practical no-code system merging proven psychology, modern AI, and ancient symbolic tools.</p>
    </div></section>
    <section class="section"><div class="wrap prose">
      <blockquote class="quote">“Any sufficiently advanced technology is indistinguishable from magic.”<cite>Arthur C. Clarke</cite></blockquote>
      <p>You hear about artificial intelligence every day. You hear about self-development every day. You hear about consciousness, spirit, and science every day.</p>
      <p>This is a practical no-code system — with ready-to-copy prompts — for building your own AI Cosmic Agent.</p>
      <p>Inside: a documented understanding of your thinking patterns; how your mental focus shapes the opportunities and ideas you attract; and what modern science has uncovered in ancient symbols, and how it meets today’s technology.</p>
      <h2>What’s inside</h2>
      <ul class="list">
        <li>The Science Behind Your Thinking — a real, documented understanding of your thinking patterns — no superficial oversimplification.</li>
        <li>Your Personal Agent — No Code — build your own AI agent with ready-to-copy prompts (Prompt Only).</li>
        <li>Your Mental Frequency and Your Results — how your mental focus actually shapes the opportunities and ideas you attract.</li>
        <li>The Wisdom of Ancient Civilizations — what modern science has uncovered in ancient symbols, and how it meets today’s technology.</li>
      </ul>
      <div class="cover-row"><img src="/assets/img/cosmic_agent_cover.jpg" alt="Cover of BETWEEN SCIENCE AND MAGIC"></div>
      {buy_buttons()}
      {related_media_block("en", BOOK1_MEDIA, "")}
      <p><a href="/books/">← All books and the page viewer</a></p>
    </div></section>
    """


def file_block(title: str, images: list[tuple[str, str]], heading_note: str, ar_text: str, en_text: str | None) -> str:
    imgs = "".join(f'<img src="{src}" alt="{esc(alt)}">' for src, alt in images)
    en = ""
    if en_text:
        en = f'<div class="en-note"><p><strong>English translation of the researcher’s note</strong></p><div>{esc(en_text)}</div></div>'
    slug = "file017" if "017" in title else ("file020" if "020" in title else "file")
    return f"""
      <h3 id="{slug}">{esc(title)}</h3>
      <div class="sample">{imgs}</div>
      <h3>{esc(heading_note)}</h3>
      <div class="note-block">{esc(ar_text)}{en}</div>
    """


def book3_ar() -> str:
    return f"""
    <section class="page-hero"><div class="wrap">
      <h1>من الماتريكس للإيمان</h1>
      <p class="kicker">قريبًا · ديسمبر ٢٠٢٦</p>
    </div></section>
    <section class="section"><div class="wrap prose">
      <p>إنه كتاب لفهم المصفوفة الفيزيائية للحياة، من شواهد كونية وثوابت لا تتغيّر.</p>
      <p>رحلة من التشكيك للتصديق — بمنهج الشاهد المحايد.</p>
      <p>إعادة تشكيل وعيك، وضبط إدراكك للماتريكس.</p>
    </div></section>
    """


def book3_en() -> str:
    return f"""
    <section class="page-hero"><div class="wrap">
      <h1>From the Matrix to Faith</h1>
      <p class="lede"><bdi lang="ar" dir="rtl">من الماتريكس للإيمان</bdi></p>
      <p class="kicker">Coming soon · December 2026</p>
    </div></section>
    <section class="section"><div class="wrap prose">
      <p>A book for understanding the physical matrix of life, through cosmic evidence and constants that do not change.</p>
      <p>A journey from doubt to faith — by the Neutral Witness method.</p>
      <p>A reshaping of awareness, and a recalibration of how you perceive the matrix.</p>
    </div></section>
    """


def ask_ar() -> str:
    return """
    <section class="page-hero"><div class="wrap">
      <h1>اسأل وحل</h1>
      <p class="lede">في سؤال صعب تلاقي له إجابة؟ أو مشكلة شكلها مش مظبوط؟ اكتب لي. الخطوة دي مجانية.</p>
    </div></section>
    <section class="section"><div class="wrap">
      <div class="btn-row">
        <a class="btn btn-gold" href="mailto:akramghander5@gmail.com">البريد</a>
        <a class="btn btn-ghost" href="https://www.facebook.com/profile.php?id=61588300691201">Facebook — مهندس الوعي</a>
        <a class="btn btn-ghost" href="https://www.instagram.com/akramghander">Instagram</a>
      </div>
    </div></section>
    """


def ask_en() -> str:
    return """
    <section class="page-hero"><div class="wrap">
      <h1>Ask and Solve</h1>
      <p class="lede">A hard question you cannot get a straight answer to? Or a problem that does not sit right? Write to me. This step is free.</p>
    </div></section>
    <section class="section"><div class="wrap">
      <div class="btn-row">
        <a class="btn btn-gold" href="mailto:akramghander5@gmail.com">Email</a>
        <a class="btn btn-ghost" href="https://www.facebook.com/profile.php?id=61588300691201">Facebook — مهندس الوعي</a>
        <a class="btn btn-ghost" href="https://www.instagram.com/akramghander">Instagram</a>
      </div>
    </div></section>
    """


def paper_card(badge: str, title: str, blurb: str, doi_line: str, href: str) -> str:
    return (
        f'<a class="card paper" href="{esc(href)}"><span class="badge">{esc(badge)}</span>'
        f"<h3>{esc(title)}</h3><p>{esc(blurb)}</p><p class=\"doi\">{esc(doi_line)}</p></a>"
    )


def research_page(lang: str) -> str:
    if lang == "ar":
        return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">البحث</p>
      <h1>مساحة البحث العميق والأبحاث</h1>
      <p class="lede">الأبحاث: أوراق Zenodo، مع ORCID وOSF. بعدها البحث العميق: المقالات والكتب.</p>
    </div></section>
    <section class="section"><div class="wrap">
      <h2>الأبحاث</h2>
      <p class="intro">{esc(NWM_SUMMARY_AR)}</p>
      {poster_figure("neutral-witness", "ar")}
      <div class="cards">
        {paper_card("NWM v2", NWM_TITLE, "إجراء لعرض الأدلة من العلم المؤكد، والعلم التجريبي / قيد البحث، والرمز الثقافي، والنص الديني، من غير دمجها أو إصدار حكم.", "10.5281/zenodo.23126628 (concept 22133791)", DOI_NWM)}
        {paper_card("v4", SPACE_TITLE, "إعادة قراءة نقوش صخرية قديمة كسجلات محتملة لظواهر بلازما (Z-pinch)، امتدادًا لفرضية بيرات (2003)، مع اقتراح بُعد سلوكي تكميلي.", "10.5281/zenodo.24474058", DOI_SPACE)}
        {paper_card("v2", "Conditional Resonance", "فرضية عمل: هل يحدث اقتران كهرومغناطيسي قابل للقياس بين الشبكات البلورية ونشاط الدماغ، بشروط حساسية الفرد البيولوجية؟", "10.5281/zenodo.22141871", DOI_CR)}
        {paper_card("النسخة العربية", CR_AR_TITLE, "النسخة العربية من ورقة Conditional Resonance. نسخة أولية (preprint) على Zenodo، نُشرت في 2 يوليو 2026.", "10.5281/zenodo.21129204 (النسخة 21129205)", DOI_CR_AR)}
        <a class="card paper" href="https://doi.org/10.5281/zenodo.22798972"><span class="badge">Preprint</span><h3>Subjectively available time</h3><p>أخذ العيّنات، والمعالجة، والأحداث، والتنبؤ الحركي كقاعدة تسجيل واحدة.</p><p class="doi">10.5281/zenodo.22798972 (النسخة 22798973)</p></a>
      </div>
      <div class="btn-row">
        <a class="btn btn-ink" href="{ORCID}">ORCID {ORCID_ID}</a>
        <a class="btn btn-ghost" href="{OSF}" target="_blank" rel="noopener noreferrer">OSF — osf.io/gjxq2</a>
      </div>
    </div></section>
    <section class="section"><div class="wrap">
      <h2>البحث العميق</h2>
      <p class="intro">المقالات والكتب.</p>
      <h3>المقالات</h3>
      <p class="intro">أحدث المقالات. القائمة الكاملة في صفحة المقالات.</p>
      <div class="media-list">
        {"".join(article_row(t, u, d, "Substack", "ar", related=(u == AI_ERA_SUBSTACK)) for t, u, d, _ in SUBSTACK[:3])}
        {"".join(article_row(t, u, d, "Medium", "ar") for t, u, d, _ in MEDIUM[:2])}
      </div>
      <p><a href="/ar/articles/">كل المقالات ←</a></p>
      <h3>الكتب</h3>
      <div class="cards">
        <a class="card" href="/ar/between-science-and-magic/"><span class="badge">متاح الآن</span><h3>{esc(BOOK_AR)}</h3><p>{esc(BOOK_EN)}</p></a>
        <a class="card" href="/ar/anomaly-files/"><span class="badge">متاح الآن</span><h3>ملفات الخوارق في الماتريكس</h3></a>
        <a class="card soon-card" href="/ar/books/from-matrix-to-faith/"><span class="badge soon">قريبًا · ديسمبر ٢٠٢٦</span><h3>من الماتريكس للإيمان</h3></a>
      </div>
      <p><a href="/ar/books/">كل الكتب والشراء ←</a></p>
    </div></section>
        """
    return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">Research</p>
      <h1>Deep research &amp; research</h1>
      <p class="lede">Research: Zenodo papers, with ORCID and OSF. Then deep research: articles and books.</p>
    </div></section>
    <section class="section"><div class="wrap">
      <h2>Research</h2>
      <p class="intro">{esc(NWM_SUMMARY_EN)}</p>
      {poster_figure("neutral-witness", "en")}
      <div class="cards">
        {paper_card("NWM v2", NWM_TITLE, "A procedure for presenting evidence from confirmed science, experimental science / ongoing research, cultural symbolism, and religious text without merging them or issuing a judgment.", "10.5281/zenodo.23126628 (concept 22133791)", DOI_NWM)}
        {paper_card("v4", SPACE_TITLE, "A rereading of ancient petroglyphs as possible records of Z-pinch plasma phenomena, extending Peratt (2003), and proposing a complementary behavioral dimension.", "10.5281/zenodo.24474058", DOI_SPACE)}
        {paper_card("v2", "Conditional Resonance", "A working hypothesis: can measurable electromagnetic coupling occur between crystal lattices and brain activity, as a function of individual biological sensitivity?", "10.5281/zenodo.22141871", DOI_CR)}
        <a class="card paper" href="https://doi.org/10.5281/zenodo.22798972"><span class="badge">Preprint</span><h3>Subjectively available time</h3><p>Sampling, processing, events, and motor prediction as one scoring rule.</p><p class="doi">10.5281/zenodo.22798972 (version 22798973)</p></a>
      </div>
      <p class="intro">Conditional Resonance, Arabic version: <a href="{DOI_CR_AR}">10.5281/zenodo.21129204</a></p>
      <div class="btn-row">
        <a class="btn btn-ink" href="{ORCID}">ORCID {ORCID_ID}</a>
        <a class="btn btn-ghost" href="{OSF}" target="_blank" rel="noopener noreferrer">OSF — osf.io/gjxq2</a>
      </div>
    </div></section>
    <section class="section"><div class="wrap">
      <h2>Deep research</h2>
      <p class="intro">Articles and books.</p>
      <h3>Articles</h3>
      <p class="intro">The latest articles. The full list is on the articles page.</p>
      <div class="media-list">
        {"".join(article_row(t, u, d, "Substack", "en", related=(u == AI_ERA_SUBSTACK)) for t, u, d, _ in SUBSTACK[:3])}
        {"".join(article_row(t, u, d, "Medium", "en") for t, u, d, _ in MEDIUM[:2])}
      </div>
      <p><a href="/articles/">All articles ←</a></p>
      <h3>Books</h3>
      <div class="cards">
        <a class="card" href="/between-science-and-magic/"><span class="badge">Available now</span><h3>{esc(BOOK_EN)}</h3><p><bdi lang="ar" dir="rtl">{esc(BOOK_AR)}</bdi></p></a>
        <a class="card" href="/anomaly-files/"><span class="badge">Available now</span><h3>Anomaly Files in the Matrix</h3></a>
        <a class="card soon-card" href="/books/from-matrix-to-faith/"><span class="badge soon">Coming soon · December 2026</span><h3>From the Matrix to Faith</h3></a>
      </div>
      <p><a href="/books/">All books and buying ←</a></p>
    </div></section>
    """



AI_ERA_SUBSTACK = "https://akramghander.substack.com/p/ai-era"
AI_ERA_MEDIUM = "https://medium.com/@akramghander5/the-ai-era-train-is-at-its-current-station-2026-975213446804"
TV_SEGMENT_URL = "https://www.youtube.com/watch?v=0xOn5kWWMTU"
TV_IG_SOURCE = {
    "ar": '<p class="tv-source">مصادر تانية للفقرة:<br><a href="https://www.instagram.com/p/DbZEF1wF0it/" target="_blank" rel="noopener">منشور هبة شاهين، مديرة البرنامج، على إنستغرام (29 يوليو 2026)</a><br><a href="https://www.instagram.com/tv/DbgvjAuCdTc/" target="_blank" rel="noopener">فيديو الفقرة على حساب هبة شاهين في إنستغرام (1 أغسطس 2026)</a></p>',
    "en": '<p class="tv-source">Other sources for the segment:<br><a href="https://www.instagram.com/p/DbZEF1wF0it/" target="_blank" rel="noopener">Post by Heba Shaheen, the program manager, on Instagram (29 Jul 2026)</a><br><a href="https://www.instagram.com/tv/DbgvjAuCdTc/" target="_blank" rel="noopener">Video of the segment on Heba Shaheen&#39;s Instagram (1 Aug 2026)</a></p>',
}
TV_EPISODE_URL = "https://www.youtube.com/watch?v=5ixNDls0UeQ"
TV_THUMB = "https://i.ytimg.com/vi/0xOn5kWWMTU/hqdefault.jpg"
TV_UPLOAD_ISO = "2026-08-01"
# Real YouTube title (kept for reference, not displayed): "برنامج احلي يوم1 ح1 تقديم مروة الحاج وفقرة الصدفه جمعتنا مع ٱ/أكرم غندر - مدير البرنامج هبة شاهين"
TV_TITLE = "أحلى يوم 1، الحلقة 1: فقرة «الصدفة جمعتنا» مع أكرم غندر"
TV_TITLE_EN = "«أحلى يوم 1», episode 1: the «الصدفة جمعتنا» segment with Akram Ghander"

_ARABIC = re.compile(r"[\u0600-\u06FF]")
_LATIN_RUN = re.compile(r"[A-Za-z][A-Za-z0-9’'&.,:?!/()\- ]*[A-Za-z0-9?!.)]|[A-Za-z]")


def _script_counts(text: str) -> tuple[int, int]:
    return len(_ARABIC.findall(text)), len(re.findall(r"[A-Za-z]", text))


def mixed_html(text: str, lang: str) -> str:
    """Escape running text and isolate opposite-script runs with the right lang/dir (no wrapper)."""
    if lang == "ar":
        return "".join(f'<bdi dir="ltr" lang="en">{esc(p)}</bdi>' if i % 2 else esc(p)
                       for i, p in enumerate(_split_latin(text, _LATIN_RUN_NOPAREN)))
    return "".join(f'<bdi dir="rtl" lang="ar">{esc(p)}</bdi>' if i % 2 else esc(p)
                   for i, p in enumerate(_split_arabic(text)))


def title_html(title: str, lang: str) -> str:
    """Escape a display title; its direction follows its dominant script, opposite-script runs are isolated."""
    ar, la = _script_counts(title)
    if ar and ar >= la:  # mostly Arabic
        inner = "".join(f'<bdi dir="ltr" lang="en">{esc(p)}</bdi>' if i % 2 else esc(p)
                        for i, p in enumerate(_split_latin(title)))
        return inner if lang == "ar" else f'<bdi dir="rtl" lang="ar">{inner}</bdi>'
    if ar:  # mostly Latin with Arabic runs
        inner = "".join(f'<bdi dir="rtl" lang="ar">{esc(p)}</bdi>' if i % 2 else esc(p)
                        for i, p in enumerate(_split_arabic(title)))
        return f'<bdi dir="ltr" lang="en">{inner}</bdi>' if lang == "ar" else inner
    return f'<bdi dir="ltr" lang="en">{esc(title)}</bdi>'


_ARABIC_RUN = re.compile(r"[\u0600-\u06FF][\u0600-\u06FF0-9\u0660-\u0669 ،؛؟]*[\u0600-\u06FF0-9\u0660-\u0669]|[\u0600-\u06FF]")


def _split_arabic(text: str) -> list[str]:
    """Split into [non-Arabic, Arabic, non-Arabic, ...] so Arabic runs can be isolated on EN pages."""
    out, last = [], 0
    for m in _ARABIC_RUN.finditer(text):
        out.append(text[last:m.start()])
        out.append(m.group(0))
        last = m.end()
    out.append(text[last:])
    return out


_LATIN_RUN_NOPAREN = re.compile(r"[A-Za-z][A-Za-z0-9’'&.,:?!/\- @]*[A-Za-z0-9?!.]|[A-Za-z]")


def _split_latin(text: str, rx: "re.Pattern[str] | None" = None) -> list[str]:
    """Split into [non-Latin, Latin, non-Latin, ...] so the Latin runs (e.g. "AI Era") can be isolated."""
    out, last = [], 0
    for m in (rx or _LATIN_RUN).finditer(text):
        # Do not isolate digits-only or very short bits; only real Latin words.
        out.append(text[last:m.start()])
        out.append(m.group(0))
        last = m.end()
    out.append(text[last:])
    return out


def related_tv_line(lang: str) -> str:
    """Small related line under an AI Era article, pointing to the TV segment (research pages). Max one per page."""
    if lang == "ar":
        return (f'<p class="meta related">ومعاها: <a href="{TV_SEGMENT_URL}" target="_blank" rel="noopener">'
                f'المقابلة التلفزيونية على كايرو دراما بلس</a></p>')
    return (f'<p class="meta related">Related: <a href="{TV_SEGMENT_URL}" target="_blank" rel="noopener">'
            f'TV interview on Cairo Drama Plus</a></p>')


def tv_pointer(lang: str) -> str:
    """Compact TV-interview pointer inside the AI Era article card (articles page). Max one per page.
    The full card lives first on the videos page."""
    if lang == "ar":
        title, line = TV_TITLE, "اتكلمت فيها عن نفس فكرة المقال، على قناة كايرو دراما بلس."
        more, href, label = "النسخة الكاملة في صفحة الفيديوهات ←", "/ar/videos/", "المقابلة التلفزيونية"
        alt = "صورة مصغّرة لفقرة «الصدفة جمعتنا» مع أكرم غندر"
    else:
        title, line = TV_TITLE_EN, "I talked about the same idea as this article, on Cairo Drama Plus (كايرو دراما بلس)."
        more, href, label = "Full card on the videos page →", "/videos/", "TV interview"
        alt = "Thumbnail of the «الصدفة جمعتنا» segment with Akram Ghander"
    return (f'<div class="tv-pointer"><a class="tv-mini" href="{TV_SEGMENT_URL}" target="_blank" rel="noopener">'
            f'<img src="{TV_THUMB}" alt="{esc(alt)}" loading="lazy" width="120" height="68"><span class="tv-play" aria-hidden="true">▶</span></a>'
            f'<div class="tv-pointer-text"><span class="kicker-sm">{esc(label)}</span>'
            f'<a class="tv-pointer-title" href="{TV_SEGMENT_URL}" target="_blank" rel="noopener">{title_html(title, lang)}</a>'
            f'<p class="meta">{mixed_html(line, lang)}</p>'
            f'<p class="meta"><a class="tv-pointer-more" href="{href}">{esc(more)}</a></p></div></div>')


# Optional gloss lines from data/media.json (empty by default), keyed by the item's link.
GLOSS = {(i.get("url") or i.get("urls", {}).get("instagram")): i for i in MEDIA["visible"]}


def gloss_line(link: str | None, lang: str) -> str:
    g = (GLOSS.get(link) or {}).get("gloss_en" if lang == "en" else "gloss_ar")
    if not g:
        return ""
    return f'<p class="meta gloss" lang="{lang}">{esc(g)}</p>'


def article_row(title: str, url: str, iso: str, platform: str, lang: str, related: bool = False, pointer: bool = False) -> str:
    rel = tv_pointer(lang) if pointer else (related_tv_line(lang) if related else "")
    return (
        f'<article class="media-item"><a class="title-link" href="{esc(url)}">{title_html(title, lang)}</a>'
        f'{gloss_line(url, lang)}<p class="meta"><span class="plat">{esc(platform)}</span>{esc(fmt_date(iso, lang))}</p>{rel}</article>'
    )


def idea_row(members: list[dict], lang: str, related: bool = False, pointer: bool = False) -> str:
    """One row for one idea: a line per language (page language first), title + linked platform chips."""
    other_note = {"ar": "النسخة الإنجليزية", "en": "Arabic original"}
    by_lang: dict[str, list[dict]] = {}
    for m in sorted(members, key=lambda m: (0 if m["platform"] == "Substack" else 1, m["date"])):
        by_lang.setdefault(m.get("lang") or lang, []).append(m)
    lines = []
    for l in sorted(by_lang, key=lambda l: 0 if l == lang else 1):
        ms = by_lang[l]
        first = ms[0]
        chips = "".join(f'<a class="plat" href="{esc(m["url"])}">{esc(m["platform"])}</a>' for m in ms)
        note = f'<span class="plat">{esc(other_note[lang])}</span>' if l != lang else ""
        lines.append(f'<p class="start-link"><a class="title-link" href="{esc(first["url"])}">{title_html(first["display_title"], lang)}</a>'
                     f'{gloss_line(first["url"], lang)}'
                     f'<span class="meta">{chips}{note}{esc(fmt_date(min(m["date"] for m in ms), lang))}</span></p>')
    rel = tv_pointer(lang) if pointer else (related_tv_line(lang) if related else "")
    return f'<article class="media-item idea-item">{"".join(lines)}{rel}</article>'


ICON_IG = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/>'
           '<circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>')
ICON_FB = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M13.5 21v-7.5H16l.5-3h-3V8.6c0-.9.3-1.5 1.6-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8v3h2.5V21z"/></svg>')


def video_row(title: str, iso: str, lang: str, url: str | None = None, ig: str | None = None, fb: str | None = None) -> str:
    date = esc(fmt_date(iso, lang))
    if url:
        return (f'<article class="media-item"><a class="title-link" href="{esc(url)}">{title_html(title, lang)}</a>'
                f'{gloss_line(url, lang)}<p class="meta"><span class="plat">YouTube</span>{date}</p></article>')
    ig_l = "Instagram" if lang == "en" else "إنستغرام"
    fb_l = "Facebook" if lang == "en" else "فيسبوك"
    t_plain = title
    return (
        f'<article class="media-item video-row"><div class="video-main"><span class="title-text">{title_html(title, lang)}</span>'
        f'{gloss_line(ig, lang)}<p class="meta"><span class="plat">Instagram</span><span class="plat">Facebook</span>{date}</p></div>'
        f'<span class="icon-links">'
        f'<a href="{esc(ig)}" target="_blank" rel="noopener" aria-label="{esc(ig_l)}: {esc(t_plain)}" title="{esc(ig_l)}">{ICON_IG}</a>'
        f'<a href="{esc(fb)}" target="_blank" rel="noopener" aria-label="{esc(fb_l)}: {esc(t_plain)}" title="{esc(fb_l)}">{ICON_FB}</a>'
        f'</span></article>'
    )


def topic_items(lang: str, include_start: bool, with_reels: bool = True, with_youtube: bool = True,
                articles: bool = True, related_once: bool = False) -> dict[str, list[tuple[str, str]]]:
    """Return {topic: [(iso, html_row), ...]} (unsorted)."""
    rows: dict[str, list[tuple[str, str]]] = {k: [] for k in TOPIC_ORDER}
    seen_related = False
    if articles:
        # Items sharing an "idea" key in data/media.json (same piece on several platforms / in both languages)
        # are rendered as ONE row; items without it stay single rows.
        ideas: dict[str, list[dict]] = {}
        for i in MEDIA["visible"]:
            if i.get("kind") != "article" or i["platform"] not in ("Substack", "Medium"):
                continue
            if not include_start and i["url"] in START_URLS:
                continue
            ideas.setdefault(i.get("idea") or i["url"], []).append(i)
        for members in ideas.values():
            rel = False
            if related_once and not seen_related and any(m["url"] == AI_ERA_SUBSTACK for m in members):
                rel, seen_related = True, True
            iso = max(m["date"] for m in members)
            if len(members) == 1:
                m = members[0]
                rows[m["topic"]].append((iso, article_row(m["display_title"], m["url"], m["date"], m["platform"], lang, pointer=rel)))
            else:
                rows[members[0]["topic"]].append((iso, idea_row(members, lang, pointer=rel)))
    if with_youtube:
        source = YOUTUBE_EN if lang == "en" else YOUTUBE
        for title, url, iso, topic in source:
            rows[topic].append((iso, video_row(title, iso, lang, url=url)))
    if with_reels:
        source = REELS_EN if lang == "en" else REELS
        for title, ig, fb, iso, topic in source:
            rows[topic].append((iso, video_row(title, iso, lang, ig=ig, fb=fb)))
    return rows


def topic_groups(lang: str, **kw) -> str:
    rows = topic_items(lang, **kw)
    out = []
    for key in TOPIC_ORDER:
        items = sorted(rows[key], key=lambda x: x[0], reverse=True)  # newest first, stable
        if not items:
            continue
        out.append(f'<div class="media-group"><h2>{esc(TOPIC_HEADINGS[lang][key])}</h2>'
                   f'<div class="media-list">{"".join(h for _, h in items)}</div></div>')
    return "".join(out)


def tv_interview_card(lang: str) -> str:
    """The full TV interview card (videos page, in date order)."""
    if lang == "ar":
        title, alt = TV_TITLE, "صورة مصغّرة لفقرة «الصدفة جمعتنا» مع أكرم غندر"
        lines = [
            "برنامج «أحلى يوم 1»، الحلقة الأولى. فقرة «الصدفة جمعتنا» تقديم مروة الحاج. مدير البرنامج: هبة شاهين.",
            "اتذاعت على كايرو دراما بلس (Cairo Drama Plus)، والنسخة على يوتيوب من رفع موقع مصر الحدث.",
        ]
        watch, full = "شاهد الفقرة (8:40)", "الحلقة كاملة (22:33)"
        rel = (f'<p class="tv-related">اتكلمت فيها عن نفس فكرة مقال قطار <bdi dir="ltr">AI Era</bdi>: '
               f'<a href="{AI_ERA_SUBSTACK}">Substack</a> · <a href="{AI_ERA_MEDIUM}">Medium</a></p>')
        label = "المقابلة التلفزيونية"
        quote = (f'<blockquote class="quote tv-quote"><p>«اللي يقدر ياخد ٥٠ فكرة من الـ <bdi dir="ltr" lang="en">AI</bdi> ويطلع فكرة واحدة بس ممتازة»</p>'
                 f'<figure class="tv-quote-clip"><video controls playsinline preload="none" poster="/assets/video/interview-quote.jpg" width="640" height="360" title="أكرم غندر يقول الجملة في لقاء كايرو دراما بلس"><source src="/assets/video/interview-quote.mp4" type="video/mp4"></video><figcaption>اسمع الجملة بصوتي (٧ ثواني من اللقاء)</figcaption></figure>'
                 f'<cite>من لقائي على كايرو دراما بلس · <a href="{TV_SEGMENT_URL}&amp;t=323s" target="_blank" rel="noopener">5:23</a></cite></blockquote>')
    else:
        title, alt = TV_TITLE_EN, "Thumbnail of the «الصدفة جمعتنا» segment with Akram Ghander"
        lines = [
            "The show «أحلى يوم 1», episode 1. The segment «الصدفة جمعتنا» is hosted by Marwa El-Hag (مروة الحاج). Program manager: هبة شاهين.",
            "It aired on Cairo Drama Plus (كايرو دراما بلس). The YouTube copy was uploaded by مصر الحدث.",
        ]
        watch, full = "Watch the segment (8:40)", "Full episode (22:33)"
        rel = (f'<p class="tv-related">I talked about the same idea as my article “The AI Era Train”: '
               f'<a href="{AI_ERA_SUBSTACK}">Substack</a> · <a href="{AI_ERA_MEDIUM}">Medium</a></p>')
        label = "TV interview"
        quote = (f'<blockquote class="quote tv-quote"><p lang="ar" dir="rtl">«اللي يقدر ياخد ٥٠ فكرة من الـ <bdi dir="ltr" lang="en">AI</bdi> ويطلع فكرة واحدة بس ممتازة»</p>'
                 f'<p class="tv-quote-en">“Whoever can take 50 ideas from AI and come out with just one excellent idea.” <span class="tv-quote-note">(translation)</span></p>'
                 f'<figure class="tv-quote-clip"><video controls playsinline preload="none" poster="/assets/video/interview-quote.jpg" width="640" height="360" title="Akram Ghander saying the line in the Cairo Drama Plus interview"><source src="/assets/video/interview-quote.mp4" type="video/mp4"></video><figcaption>Hear it in my voice (7 seconds from the interview)</figcaption></figure>'
                 f'<cite>From my interview on Cairo Drama Plus (<bdi dir="rtl" lang="ar">كايرو دراما بلس</bdi>) · <a href="{TV_SEGMENT_URL}&amp;t=323s" target="_blank" rel="noopener">5:23</a></cite></blockquote>')
    body = "".join(f"<p>{mixed_html(x, lang)}</p>" for x in lines)
    return (
        f'<article class="media-item tv-item start-item"><a class="tv-thumb" href="{TV_SEGMENT_URL}" target="_blank" rel="noopener">'
        f'<img src="{TV_THUMB}" alt="{esc(alt)}" loading="lazy" width="480" height="360"><span class="tv-play" aria-hidden="true">▶</span></a>'
        f'<div class="tv-text"><h3 class="kicker-sm">{esc(label)}</h3>'
        f'<a class="title-link" href="{TV_SEGMENT_URL}" target="_blank" rel="noopener">{title_html(title, lang)}</a>'
        f'{body}{quote}{rel}'
        f'<p class="tv-links"><a href="{TV_SEGMENT_URL}" target="_blank" rel="noopener">{esc(watch)}</a> · '
        f'<a href="{TV_EPISODE_URL}" target="_blank" rel="noopener">{esc(full)}</a></p>'
        + TV_IG_SOURCE[lang]
        + f'<p class="meta"><span class="plat">YouTube</span>{esc(fmt_date(TV_UPLOAD_ISO, lang))}</p></div></article>'
    )


def _start_links(entries: list[tuple[str, str, str, str, str]], lang: str) -> str:
    """entries: (title, url, platform, iso, note)"""
    out = []
    for title, url, platform, iso, note in entries:
        n = f'<span class="plat">{esc(note)}</span>' if note else ""
        out.append(f'<p class="start-link"><a class="title-link" href="{esc(url)}">{title_html(title, lang)}</a>'
                   f'<span class="meta"><span class="plat">{esc(platform)}</span>{n}{esc(fmt_date(iso, lang))}</span></p>')
    return "".join(out)


def start_here(lang: str) -> str:
    """'Start here' block: featured groups from data/media.json (by order). The TV interview is a compact pointer in the AI Era group."""
    groups = sorted(MEDIA["featured_groups"].items(), key=lambda kv: kv[1]["order"])
    h = "ابدأ من هنا" if lang == "ar" else "Start here"
    notes = {"Substack": ("", "Arabic original"), "Medium": ("النسخة الإنجليزية", "English version")}
    cards = []
    for gid, g in groups:
        members = [i for i in MEDIA["visible"] if i.get("featured_group") == gid]
        members.sort(key=lambda i: 0 if i["platform"] == "Substack" else 1)
        entries = [(i["display_title"], i["url"], i["platform"], i["date"], notes[i["platform"]][0 if lang == "ar" else 1])
                   for i in members]
        cards.append(f'<article class="media-item start-item"><h3 class="kicker-sm">{esc(g["title"][lang])}</h3>'
                     f'<p>{esc(g["description"][lang])}</p>{_start_links(entries, lang)}</article>')
    return (f'<div class="media-group start-here"><h2>{esc(h)}</h2><div class="media-list">'
            f'{"".join(cards)}</div></div>')


def prompts_page(lang: str) -> str:
    if lang == "ar":
        return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">من كتاب بين العلم والسحر</p>
      <h1>هندسة الأوامر</h1>
      <p class="lede">المسار مربوط بكتاب {esc(BOOK_AR)}، ومربوط بنظام «خريطتي الذهبية»، من غير اختراع تفاصيل غير موثّقة.</p>
    </div></section>
    <section class="section"><div class="wrap prose">
      <p>في كتاب بين العلم والسحر، هندسة الأوامر جزء من بناء وكيل شخصي: جودة الأمر تحدد جودة النتيجة، ومعها هندسة الأوامر والسياق الرمزي.</p>
      <p>«خريطتي الذهبية» نظام ترميز أنشأه أكرم في منتصف عام ٢٠٢٥، وسُجّل كملكية فكرية في ١٢ نوفمبر ٢٠٢٥.</p>
      <div class="btn-row">
        <a class="btn btn-gold" href="/ar/between-science-and-magic/">كتاب بين العلم والسحر</a>
      </div>
    </div></section>
    <section class="section" id="three-lines"><div class="wrap prose">
      <h2>قاعدة الـ3 سطور</h2>
      <p>3 سطور بتتحط في البرومبت.</p>
      <p>كل جملة تتعلّم بنوع مصدرها.</p>
      <p>ويتكتب المصدر ده ما بيقولش إيه.</p>
      <p>والحكم النهائي يفضل للقارئ.</p>
      <p>الفايدة: تقدر ترجع لأصل كل جملة.</p>
      <p>مش معناها إن الإجابة بقت أدق لوحدها.</p>
      <p>نشرتها على Reddit في مجتمع r/PromptEngineering.</p>
      <p><a href="https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/" target="_blank" rel="noopener noreferrer">البوست الأصلي على Reddit (22 نوفمبر 2026)</a></p>
      <p class="featured-in">واتذكرت كمان في: <a href="https://mozhenzhen.com/news/fenjue-daily-20261122" target="_blank" rel="noopener noreferrer">نشرة Fenjue Daily على Mozhenzhen (22 نوفمبر 2026)</a></p>
      <div class="proof-shots">
        <figure class="proof-shot">
          <figcaption><a href="https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/" target="_blank" rel="noopener">بوست أكرم على Reddit في r/PromptEngineering، 22 نوفمبر 2026</a></figcaption>
          <a class="proof-img" href="https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/" target="_blank" rel="noopener"><picture><source srcset="/assets/img/prompt-engineering/reddit-3-line-rule.webp" type="image/webp"><img src="/assets/img/prompt-engineering/reddit-3-line-rule.png" width="733" height="680" loading="lazy" decoding="async" alt="لقطة شاشة لبوست أكرم غندر عن قاعدة الـ3 سطور على Reddit في r/PromptEngineering"></picture></a>
        </figure>
        <figure class="proof-shot">
          <figcaption><a href="https://mozhenzhen.com/news/fenjue-daily-20261122" target="_blank" rel="noopener">نشرة Fenjue Daily على موقع 模真真، 22 نوفمبر 2026</a></figcaption>
          <a class="proof-img" href="https://mozhenzhen.com/news/fenjue-daily-20261122" target="_blank" rel="noopener"><picture><source srcset="/assets/img/prompt-engineering/fenjue-daily-20261122.webp" type="image/webp"><img src="/assets/img/prompt-engineering/fenjue-daily-20261122.png" width="980" height="743" loading="lazy" decoding="async" alt="لقطة شاشة للقسم 04 من نشرة Fenjue Daily على موقع 模真真 عن قاعدة الـ3 سطور"></picture></a>
        </figure>
      </div>
      <p>ملخص كلامهم: شرحوا الـ3 سطور، واتجربت على Claude في 3 أسئلة عن خرافات علمية.</p>
      <p>وقالوا إن مكسبها إنك تقدر ترجع لمصدر كل جملة، مش دقة أعلى، وإن العلامة لوحدها مش معناها إن المصدر اتراجع.</p>
      <p>ودي نفس فكرة «الشاهد المحايد»:</p>
      <p>Tag the Source .. Draw the Edge .. Leave the Judgement.</p>
      <p><a href="/ar/daily/">شوف صفحات الشاهد</a></p>
    </div></section>
        """
    return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">Prompt engineering, from Science and Magic</p>
      <h1>Prompt engineering</h1>
      <p class="lede">This path is tied to the book and to the Golden Map encoding system.</p>
    </div></section>
    <section class="section"><div class="wrap prose">
      <p>In Science and Magic, prompt engineering is part of building a personal agent: the quality of the prompt shapes the quality of the result, together with prompt engineering and symbolic context.</p>
      <p>The Golden Map (Arabic name: <bdi lang="ar" dir="rtl">خريطتي الذهبية</bdi>) is an encoding system Akram created in mid-2025 and registered as intellectual property on 12 November 2025.</p>
      <div class="btn-row">
        <a class="btn btn-gold" href="/between-science-and-magic/">Science and Magic</a>
      </div>
    </div></section>
    <section class="section" id="three-lines"><div class="wrap prose">
      <h2>The 3-line rule</h2>
      <p>Three lines added to a prompt.</p>
      <p>Every claim is labeled with its type of support.</p>
      <p>Each source's limits are stated.</p>
      <p>The final judgement stays with the reader.</p>
      <p>The gain: you can trace each claim back.</p>
      <p>It does not make answers more accurate by itself.</p>
      <p>Shared on Reddit in r/PromptEngineering.</p>
      <p><a href="https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/" target="_blank" rel="noopener noreferrer">The original Reddit post (Nov 22, 2026)</a></p>
      <p class="featured-in">Also cited by: <a href="https://mozhenzhen.com/news/fenjue-daily-20261122" target="_blank" rel="noopener noreferrer">Mozhenzhen's Fenjue Daily (Nov 22, 2026)</a></p>
      <div class="proof-shots">
        <figure class="proof-shot">
          <figcaption><a href="https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/" target="_blank" rel="noopener">Akram's post on Reddit, r/PromptEngineering, 22 Nov 2026</a></figcaption>
          <a class="proof-img" href="https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/" target="_blank" rel="noopener"><picture><source srcset="/assets/img/prompt-engineering/reddit-3-line-rule.webp" type="image/webp"><img src="/assets/img/prompt-engineering/reddit-3-line-rule.png" width="733" height="680" loading="lazy" decoding="async" alt="Screenshot of Akram Ghander's post about the 3-line rule on Reddit, r/PromptEngineering"></picture></a>
        </figure>
        <figure class="proof-shot">
          <figcaption><a href="https://mozhenzhen.com/news/fenjue-daily-20261122" target="_blank" rel="noopener">Fenjue Daily 模真真, 22 Nov 2026</a></figcaption>
          <a class="proof-img" href="https://mozhenzhen.com/news/fenjue-daily-20261122" target="_blank" rel="noopener"><picture><source srcset="/assets/img/prompt-engineering/fenjue-daily-20261122.webp" type="image/webp"><img src="/assets/img/prompt-engineering/fenjue-daily-20261122.png" width="980" height="743" loading="lazy" decoding="async" alt="Screenshot of section 04 of Fenjue Daily on 模真真 about the 3-line rule"></picture></a>
        </figure>
      </div>
      <p>In short: it explains the 3 lines, tested on Claude with 3 science-myth questions.</p>
      <p>It says the gain is traceability, not higher accuracy, and that a label alone does not mean the source was checked.</p>
      <p>It is the same idea as the Neutral Witness Methodology (NWM):</p>
      <p>Tag the Source .. Draw the Edge .. Leave the Judgement.</p>
      <p><a href="/ar/daily/">See the witness pages (Arabic)</a></p>
    </div></section>
    """


def videos_page(lang: str) -> str:
    if lang == "ar":
        h1, lede, gh = "مهندس الوعي والمعرفة", "مقابلة تلفزيونية وفيديوهات قصيرة على يوتيوب وإنستغرام وفيسبوك.", "الفيديوهات"
    else:
        h1, lede, gh = "مهندس الوعي والمعرفة", "A TV interview and short videos on YouTube, Instagram and Facebook.", "Videos"
    rows = topic_items(lang, include_start=True, articles=False)
    items = [x for k in TOPIC_ORDER for x in rows[k]] + [(TV_UPLOAD_ISO, tv_interview_card(lang))]  # interview in date order
    items = sorted(items, key=lambda x: x[0], reverse=True)
    return f"""
    <section class="page-hero"><div class="wrap">
      <h1>{esc(h1)}</h1>
      <p class="lede">{esc(lede)}</p>
    </div></section>
    <section class="section"><div class="wrap">
      <div class="media-group"><h2>{esc(gh)}</h2><div class="media-list">{"".join(h for _, h in items)}</div></div>
    </div></section>
    """


def articles_page(lang: str) -> str:
    if lang == "ar":
        h1, lede = "المقالات", "مقالاتي على Substack وMedium، ومعاها المقابلة التلفزيونية، مرتبة بالموضوع."
    else:
        h1, lede = "Articles", "My articles on Substack and Medium, plus a TV interview, grouped by topic."
    lede_html = esc(lede).replace("Substack", '<bdi dir="ltr">Substack</bdi>').replace("Medium", '<bdi dir="ltr">Medium</bdi>')
    return f"""
    <section class="page-hero"><div class="wrap">
      <h1>{esc(h1)}</h1>
      <p class="lede">{lede_html}</p>
    </div></section>
    <section class="section"><div class="wrap">
      {poster_figure("between-words", lang)}
      {start_here(lang)}
      {topic_groups(lang, include_start=False, with_reels=False, with_youtube=False, related_once=True)}
    </div></section>
    """


def self_page(lang: str) -> str:
    email = "akramghander5@gmail.com"
    if lang == "ar":
        return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">خدمة</p>
      <h1>تطوير الذات كتعديل سلوكي</h1>
      <p class="lede">تطوير الذات هنا تعديل سلوكي: خدمة تقدر تبعت فيها سؤال وتتواصل بالرسائل. مش علاج، ومش استشارة طبية، ومش ادعاء معالجة.</p>
    </div></section>
    <section class="section"><div class="wrap">
      <p class="boundary">ملاحظة حدود صادقة: الكلام هنا عن تعديل السلوك وبناء أنظمة عملية لطريقة تصرفك وقرارك. لو محتاج رعاية إكلينيكية أو علاجًا نفسيًا، راجع مختص مؤهّل. الصفحة دي مش بديل عن ذلك.</p>
      <div class="prose">
        <p>ابعت سؤالك من النموذج، أو اكتب رسالة مباشرة. مفيش خادم خلف الصفحة: النموذج بيفتح تطبيق البريد عندك.</p>
      </div>
      <form class="contact-form" id="question-form" data-email="{email}" data-subject="سؤال — تطوير الذات كتعديل سلوكي" data-status="هيُفتح تطبيق البريد…">
        <label>الاسم
          <input type="text" name="name" autocomplete="name" required>
        </label>
        <label>السؤال أو الرسالة
          <textarea name="question" required></textarea>
        </label>
        <button class="btn btn-gold" type="submit">ابعت بالبريد</button>
        <p class="form-status" role="status"></p>
      </form>
      <div class="msg-row">
        <a class="btn btn-ink" href="mailto:{email}">البريد — {email}</a>
        <a class="btn btn-ghost" href="https://www.instagram.com/akramghander">Instagram</a>
        <a class="btn btn-ghost" href="https://www.facebook.com/profile.php?id=61588300691201">Facebook — مهندس الوعي</a>
      </div>
    </div></section>
    {inquiry_space("ar")}
    {work_section("ar")}
        """
    return f"""
    <section class="page-hero"><div class="wrap">
      <p class="kicker">A service</p>
      <h1>Self-development as behavior modification</h1>
      <p class="lede">Self-development here means behavior modification (تطوير الذات كتعديل سلوكي): a service where you send a question and get in touch by message. It is not therapy, medical advice, or a treatment claim.</p>
    </div></section>
    <section class="section"><div class="wrap">
      <p class="boundary">An honest boundary: what you will find here is about behavior modification and building practical systems for how you act and decide. If you need clinical care or psychological treatment, please see a qualified professional. This page is not a substitute for that.</p>
      <div class="prose">
        <p>Send your question with the form, or write a message directly. There is no server behind this page: the form opens your email app.</p>
      </div>
      <form class="contact-form" id="question-form" data-email="{email}" data-subject="Question — self-development as behavior modification" data-status="Opening your email app…">
        <label>Name
          <input type="text" name="name" autocomplete="name" required>
        </label>
        <label>Question or message
          <textarea name="question" required></textarea>
        </label>
        <button class="btn btn-gold" type="submit">Send as an email</button>
        <p class="form-status" role="status"></p>
      </form>
      <div class="msg-row">
        <a class="btn btn-ink" href="mailto:{email}">Email — {email}</a>
        <a class="btn btn-ghost" href="https://www.instagram.com/akramghander">Instagram</a>
        <a class="btn btn-ghost" href="https://www.facebook.com/profile.php?id=61588300691201">Facebook — مهندس الوعي</a>
      </div>
    </div></section>
    {inquiry_space("en")}
    {work_section("en")}
    """



def work_section(lang: str) -> str:
    """Project/business side (previous works). Rendered at the END of the merged self-development page (id="work")."""
    if lang == "ar":
        return f"""
    <section class="section" id="work"><div class="wrap">
      <p class="kicker">جانب المشاريع والأعمال</p>
      <h2>أعمال ودراسات</h2>
      <p class="intro">أكرم غندر باحث أكاديمي وكاتب وصاحب مشاريع وأعمال. الجزء ده بيعرض الجانب ده من شغله، من غير ما يحوّل الموقع لصفحة تسويق.</p>
      <div class="work-grid">
        <article class="btop-brand-card">
          <p class="btop-label">B.Top</p>
          <h2>B.Top</h2>
          <p>تحليلات تسويقية وإعداد رقمي.</p>
          <p class="btn-row">
            <a class="btn btn-btop" href="{esc(BTOP_AR)}" target="_blank" rel="noopener noreferrer">موقع B.Top</a>
          </p>
        </article>
        <aside class="card soon-card work-placeholder">
          <h2>دراسات حالة ومشاريع</h2>
          <p>المساحة دي هتتجمع فيها دراسات حالة ومشاريع لاحقًا. مفيش مدخلات معروضة الآن.</p>
        </aside>
      </div>
    </div></section>
    """
    return f"""
    <section class="section" id="work"><div class="wrap">
      <p class="kicker">The project and business side</p>
      <h2>Work &amp; studies</h2>
      <p class="intro">Akram Ghander is an academic researcher, an author, and a project and business man. This part shows that side of his work, without turning this site into a marketing page.</p>
      <div class="work-grid">
        <article class="btop-brand-card">
          <p class="btop-label">B.Top</p>
          <h2>B.Top</h2>
          <p>Marketing analytics and digital setup.</p>
          <p class="btn-row">
            <a class="btn btn-btop" href="{esc(BTOP)}" target="_blank" rel="noopener noreferrer">Visit B.Top</a>
          </p>
        </article>
        <aside class="card soon-card work-placeholder">
          <h2>Case studies &amp; projects</h2>
          <p>This space will hold case studies and projects later. No entries are listed yet.</p>
        </aside>
      </div>
    </div></section>
    """


def links_page(lang: str) -> str:
    ar = lang == "ar"
    items = [
        ("ORCID", ORCID),
        ("DOI منهج الشاهد المحايد (الإصدار 2)" if ar else "NWM v2 DOI", DOI_NWM),
        ("DOI الجامع لمنهج الشاهد المحايد" if ar else "NWM concept DOI", DOI_NWM_CONCEPT),
        ("DOI ورقة طقس الفضاء (الإصدار 4)" if ar else "Space Weather v4 DOI", DOI_SPACE),
        ("DOI ورقة الرنين المشروط (الإصدار 2)" if ar else "Conditional Resonance v2 DOI", DOI_CR),
        ("DOI ورقة الرنين المشروط (النسخة العربية)" if ar else "Conditional Resonance, Arabic version DOI", DOI_CR_AR),
        ("صفحة المؤلف على Amazon" if ar else "Amazon Author", "https://www.amazon.com/author/akramghander"),
        ("Goodreads", "https://www.goodreads.com/author/show/70128597.Akram_Ghander"),
        ("Substack", "https://akramghander.substack.com/"),
        ("Medium", "https://medium.com/@akramghander5"),
        ("YouTube", "https://www.youtube.com/@AkramGhander"),
        ("Facebook، مهندس الوعي" if ar else "Facebook, مهندس الوعي", "https://www.facebook.com/profile.php?id=61588300691201"),
        ("TikTok", "https://www.tiktok.com/@akram.ghander"),
        ("Instagram", "https://www.instagram.com/akramghander"),
        ("GitHub", "https://github.com/akramghander"),
        ("Reddit", "https://www.reddit.com/user/Akram-Ghander/"),
        ("Linktree", "https://linktr.ee/akramghander5"),
        ("Gumroad", "https://akram4life.gumroad.com/l/sbceco"),
        ("X @akramghander", X_URL),
        ("البريد" if ar else "Email", "mailto:akramghander5@gmail.com"),
    ]
    links = "".join(f'<a href="{esc(u)}">{mixed_html(n, lang)}</a>' for n, u in items)
    h = "الروابط الرسمية" if ar else "Official links"
    if ar:
        lede = ('أكرم غندر | مهندس الوعي والمعرفة | <bdi dir="ltr" lang="en">Akram Ghander</bdi><br>'
                'باحث مستقل وكاتب، صاحب منهج الشاهد المحايد (NWM)')
    else:
        lede = ('Akram Ghander | <bdi lang="ar" dir="rtl">أكرم غندر</bdi> | <bdi lang="ar" dir="rtl">مهندس الوعي والمعرفة</bdi><br>'
                'Independent researcher and author, founder of the Neutral Witness Methodology (NWM)')
    return f"""
    <section class="page-hero"><div class="wrap">
      <h1>{esc(h)}</h1>
      <p class="lede">{lede}</p>
    </div></section>
    <section class="section"><div class="wrap">
      <div class="links-list">
        {links}
      </div>
    </div></section>
    """


def redirect_page(to: str, label: str, canonical: str | None = None) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="only light">
  <title>Redirecting…</title>
  <link rel="canonical" href="{ORIGIN}{canonical or to}">
  <meta http-equiv="refresh" content="0; url={to}">
</head>
<body style="font-family:Outfit,Cairo,sans-serif;background:#f1f6fb;color:#1c2430;padding:2rem;text-align:center">
  <p><a href="{to}">{esc(label)}</a></p>
</body>
</html>
"""


HAND_MAINTAINED_LANDINGS = {
    "anomaly-files/index.html",
    "ar/anomaly-files/index.html",
    "between-science-and-magic/index.html",
    "ar/between-science-and-magic/index.html",
}


# Hand-maintained newsletter trees (Arabic only). build.py must never write inside them; the pages,
# posts.json, issues.json and the uploader's posts live there. Also never touched: /feed.xml.
HAND_MAINTAINED_TREES = ("ar/daily/", "daily/", "ar/weekly/", "weekly/", "ar/glossary/", "glossary/")
NEWSLETTER_SITEMAP_STATIC = ("/ar/daily/", "/daily/", "/ar/weekly/", "/weekly/", "/glossary/")


def write_page(rel: str, content: str) -> None:
    dest = ROOT / rel.lstrip("/")
    if rel.endswith("/"):
        dest = dest / "index.html"
    rel_posix = dest.relative_to(ROOT).as_posix()
    if rel_posix in HAND_MAINTAINED_LANDINGS:
        raise SystemExit(f"Refusing to overwrite hand-maintained landing: /{rel_posix}")
    if rel_posix.startswith(HAND_MAINTAINED_TREES):
        raise SystemExit(f"Refusing to write inside hand-maintained newsletter tree: /{rel_posix}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")

# Page-level JSON-LD (not site-wide): the 3-line rule CreativeWork on both prompt-engineering pages.
THREE_LINE_RULE_LD = {
 "@context": "https://schema.org",
 "@type": "CreativeWork",
 "@id": "https://akramghander.com/prompt-engineering/#three-line-rule",
 "name": "The 3-Line Rule: Making AI Label Its Evidence (NWM)",
 "alternateName": "قاعدة الـ3 سطور",
 "description": "A three-line prompting rule from the Neutral Witness Methodology (NWM): the AI labels each claim with its type of support and states each source's limits, and the final judgement stays with the reader. The gain is traceability (each claim can be traced back to its support), not higher accuracy by itself.",
 "url": "https://akramghander.com/prompt-engineering/#three-lines",
 "author": {
  "@id": "https://akramghander.com/#person"
 },
 "subjectOf": [
  {
   "@type": "DiscussionForumPosting",
   "url": "https://www.reddit.com/r/PromptEngineering/comments/1y2bxxp/",
   "headline": "A 3-line rule that made Claude tag ~100% of its claims with a source (small pilot, honest limits inside)",
   "datePublished": "2026-11-22T00:34:21+00:00",
   "image": "https://akramghander.com/assets/img/prompt-engineering/reddit-3-line-rule.webp",
   "author": {
    "@id": "https://akramghander.com/#person"
   },
   "isPartOf": {
    "@type": "CreativeWork",
    "name": "r/PromptEngineering",
    "url": "https://www.reddit.com/r/PromptEngineering/"
   }
  },
  {
   "@type": "NewsArticle",
   "url": "https://mozhenzhen.com/news/fenjue-daily-20261122",
   "name": "Fenjue Daily",
   "headline": "每日焚诀｜Antigravity 卡二维码验证、会话日志漏密钥，今天这五招都能直接抄作业",
   "datePublished": "2026-11-22",
   "inLanguage": "zh",
   "publisher": {
    "@type": "Organization",
    "name": "Mozhenzhen",
    "url": "https://mozhenzhen.com/"
   },
   "image": "https://akramghander.com/assets/img/prompt-engineering/fenjue-daily-20261122.webp"
  }
 ]
}
PAGE_EXTRA_HEAD = {
    p: '\n  <script type="application/ld+json">\n' + json.dumps(THREE_LINE_RULE_LD, ensure_ascii=False, indent=2) + '\n  </script>'
    for p in ("/prompt-engineering/", "/ar/prompt-engineering/")
}


TV_INTERVIEW_LD = {
 "@context": "https://schema.org",
 "@type": "VideoObject",
 "name": TV_TITLE,
 "description": "برنامج «أحلى يوم 1»، الحلقة الأولى، فقرة «الصدفة جمعتنا» تقديم مروة الحاج مع أكرم غندر. مدير البرنامج: هبة شاهين. اتذاعت على كايرو دراما بلس (Cairo Drama Plus)، والنسخة على يوتيوب من رفع موقع مصر الحدث.",
 "uploadDate": TV_UPLOAD_ISO,
 "duration": "PT8M40S",
 "thumbnailUrl": TV_THUMB,
 "contentUrl": TV_SEGMENT_URL,
 "embedUrl": "https://www.youtube.com/embed/0xOn5kWWMTU",
 "inLanguage": "ar",
 "publisher": {"@type": "Organization", "name": "مصر الحدث", "url": "https://www.youtube.com/@misralhadath"},
 "actor": {"@id": "https://akramghander.com/#person"},
 "about": {"@id": "https://akramghander.com/#person"},
 "subjectOf": [
  {"@type": "Article", "name": "قطار AI Era في محطته الحالية", "url": AI_ERA_SUBSTACK, "datePublished": "2026-07-10", "inLanguage": "ar"},
  {"@type": "Article", "name": "The AI Era Train Is at Its Current Station 2026", "url": AI_ERA_MEDIUM, "datePublished": "2026-08-03", "inLanguage": "en"}
 ],
 "isPartOf": {"@type": "TVEpisode", "name": "أحلى يوم 1، الحلقة 1", "episodeNumber": 1, "url": TV_EPISODE_URL,
              "partOfSeries": {"@type": "TVSeries", "name": "أحلى يوم 1"}}
}
_TV_LD_EN = dict(TV_INTERVIEW_LD)
_TV_LD_EN["name"] = TV_TITLE_EN
_TV_LD_EN["description"] = ("The show «أحلى يوم 1», episode 1. The segment «الصدفة جمعتنا» is hosted by Marwa El-Hag (مروة الحاج) with Akram Ghander. "
                            "Program manager: هبة شاهين. It aired on Cairo Drama Plus (كايرو دراما بلس). The YouTube copy was uploaded by مصر الحدث.")


def _ld_script(ld: dict) -> str:
    return '\n  <script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n  </script>'


PLATFORM_PUBLISHER = {
    "Substack": {"@type": "Organization", "name": "Substack", "url": SUBSTACK_HOME},
    "Medium": {"@type": "Organization", "name": "Medium", "url": "https://medium.com/@akramghander5"},
    "YouTube": {"@type": "Organization", "name": "YouTube", "url": "https://www.youtube.com/"},
}


def _media_node(i: dict) -> dict:
    """One page-level node per data item. Only real fields from data/media.json; no thumbnails for Instagram/Facebook."""
    if i["kind"] == "article":
        return {"@type": "Article", "headline": i["display_title"], "url": i["url"], "datePublished": i["date"],
                "inLanguage": i["lang"], "author": {"@id": PERSON_ID}, "publisher": PLATFORM_PUBLISHER[i["platform"]]}
    if i["kind"] == "video":
        vid = i["url"].rsplit("/", 1)[-1]
        return {"@type": "VideoObject", "name": i["display_title"], "url": i["url"], "uploadDate": i["date"],
                "inLanguage": i["lang"], "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                "embedUrl": f"https://www.youtube.com/embed/{vid}", "author": {"@id": PERSON_ID},
                "publisher": PLATFORM_PUBLISHER["YouTube"]}
    return {"@type": "VideoObject", "name": i["display_title"], "url": i["urls"]["instagram"], "uploadDate": i["date"],
            "inLanguage": i["lang"], "sameAs": [i["urls"]["facebook"]], "author": {"@id": PERSON_ID}}


def item_list_ld(name: str, kinds: tuple[str, ...], lead: dict | None = None) -> dict:
    nodes = [_media_node(i) for i in MEDIA["visible"] if i["kind"] in kinds]
    if lead is not None:  # extra item (the TV interview on the videos page), placed by date, newest first
        nodes.append({k: v for k, v in lead.items() if k != "@context"})
        nodes.sort(key=lambda n: n.get("uploadDate") or n.get("datePublished") or "", reverse=True)
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "numberOfItems": len(nodes),
            "itemListOrder": "https://schema.org/ItemListOrderDescending",
            "itemListElement": [{"@type": "ListItem", "position": n, "item": nd} for n, nd in enumerate(nodes, 1)]}


PAGE_EXTRA_HEAD["/ar/articles/"] = _ld_script(TV_INTERVIEW_LD) + _ld_script(item_list_ld("المقالات", ("article",)))
PAGE_EXTRA_HEAD["/articles/"] = _ld_script(_TV_LD_EN) + _ld_script(item_list_ld("Articles", ("article",)))
PAGE_EXTRA_HEAD["/ar/videos/"] = _ld_script(item_list_ld("الفيديوهات", ("video", "reel"), lead=TV_INTERVIEW_LD))
PAGE_EXTRA_HEAD["/videos/"] = _ld_script(item_list_ld("Videos", ("video", "reel"), lead=_TV_LD_EN))


# ---- Page-level JSON-LD nodes (one @id per language page; site-wide graph untouched) ----------------------
def _page_node(typ: str, path: str, name: str, lang: str, **extra) -> dict:
    node = {"@context": "https://schema.org", "@type": typ, "@id": f"{ORIGIN}{path}#webpage", "url": f"{ORIGIN}{path}",
            "name": name, "inLanguage": lang, "about": {"@id": PERSON_ID}}
    node.update(extra)
    return node


_PAPER_REFS = [{"@id": d} for d in (DOI_NWM, DOI_SPACE, DOI_CR, "https://doi.org/10.5281/zenodo.22798972")]
BOOK3_LD = {
    "en": {"@context": "https://schema.org", "@type": "Book", "@id": f"{ORIGIN}/books/from-matrix-to-faith/#book",
           "name": "From the Matrix to Faith", "alternateName": "من الماتريكس للإيمان",
           "description": "A book for understanding the physical matrix of life, through cosmic evidence and constants that do not change.",
           "url": f"{ORIGIN}/books/from-matrix-to-faith/", "author": {"@id": PERSON_ID}},
    "ar": {"@context": "https://schema.org", "@type": "Book", "@id": f"{ORIGIN}/ar/books/from-matrix-to-faith/#book",
           "name": "من الماتريكس للإيمان", "alternateName": "From the Matrix to Faith",
           "description": "إنه كتاب لفهم المصفوفة الفيزيائية للحياة، من شواهد كونية وثوابت لا تتغيّر.",
           "url": f"{ORIGIN}/ar/books/from-matrix-to-faith/", "author": {"@id": PERSON_ID}},
}
_PAGE_LD = {
    "/": _page_node("WebPage", "/", "Akram Ghander | أكرم غندر", "en", description=SITE_INTRO_EN, mainEntity={"@id": PERSON_ID}),
    "/ar/": _page_node("WebPage", "/ar/", "أكرم غندر | Akram Ghander", "ar", description=SITE_INTRO_AR, mainEntity={"@id": PERSON_ID}),
    "/books/": _page_node("CollectionPage", "/books/", "Books", "en", hasPart=[
        {"@id": f"{ORIGIN}/between-science-and-magic/#book"}, {"@id": f"{ORIGIN}/anomaly-files/#book"},
        {"@id": BOOK3_LD["en"]["@id"]}]),
    "/ar/books/": _page_node("CollectionPage", "/ar/books/", "الكتب", "ar", hasPart=[
        {"@id": f"{ORIGIN}/between-science-and-magic/#book"}, {"@id": f"{ORIGIN}/ar/anomaly-files/#book"},
        {"@id": BOOK3_LD["ar"]["@id"]}]),
    "/research/": _page_node("CollectionPage", "/research/", "Deep research & research", "en", hasPart=_PAPER_REFS),
    "/ar/research/": _page_node("CollectionPage", "/ar/research/", "مساحة البحث العميق والأبحاث", "ar", hasPart=_PAPER_REFS),
    "/self-development/": _page_node("WebPage", "/self-development/", "Self-development as behavior modification", "en",
                                     mentions={"@id": DOI_NWM},
                                     hasPart={"@type": "WebPageElement", "@id": f"{ORIGIN}/self-development/#inquiry-space",
                                              "name": "The Inquiry Space: Untangling Controversy",
                                              "mentions": {"@id": DOI_NWM}}),
    "/ar/self-development/": _page_node("WebPage", "/ar/self-development/", "تطوير الذات كتعديل سلوكي", "ar",
                                        mentions={"@id": DOI_NWM},
                                        hasPart={"@type": "WebPageElement", "@id": f"{ORIGIN}/ar/self-development/#inquiry-space",
                                                 "name": "مساحة السؤال والنقاش: تفكيك الجدل",
                                                 "mentions": {"@id": DOI_NWM}}),
    "/links/": _page_node("WebPage", "/links/", "Official links", "en"),
    "/ar/links/": _page_node("WebPage", "/ar/links/", "الروابط الرسمية", "ar"),
}
# Arabic Conditional Resonance paper: page-level only, on the two research pages.
CR_AR_LD = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "@id": DOI_CR_AR, "name": CR_AR_TITLE,
            "inLanguage": "ar", "datePublished": "2026-07-02", "url": DOI_CR_AR,
            "sameAs": [DOI_CR_AR, "https://doi.org/10.5281/zenodo.21129205"],
            "author": {"@id": PERSON_ID}, "publisher": {"@type": "Organization", "name": "Zenodo"},
            "translationOfWork": {"@id": DOI_CR_CONCEPT}}
CR_EN_TRANSLATION_LD = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "@id": DOI_CR_CONCEPT,
                        "workTranslation": {"@id": DOI_CR_AR}}
for _p in ("/research/", "/ar/research/"):
    _PAGE_LD[_p]["hasPart"] = _PAPER_REFS + [{"@id": DOI_CR_AR}]
for _p, _ld in _PAGE_LD.items():
    PAGE_EXTRA_HEAD[_p] = PAGE_EXTRA_HEAD.get(_p, "") + _ld_script(_ld)
for _p in ("/research/", "/ar/research/"):
    PAGE_EXTRA_HEAD[_p] += _ld_script(CR_AR_LD) + _ld_script(CR_EN_TRANSLATION_LD)
PAGE_EXTRA_HEAD["/books/from-matrix-to-faith/"] = _ld_script(BOOK3_LD["en"])
PAGE_EXTRA_HEAD["/ar/books/from-matrix-to-faith/"] = _ld_script(BOOK3_LD["ar"])


def build() -> None:
    schema = load_schema()
    SCHEMA_OUT.parent.mkdir(parents=True, exist_ok=True)
    SCHEMA_OUT.write_text(json.dumps(schema, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    pages = [
        ("/", "en", "home", "/", "Akram Ghander | أكرم غندر — مهندس الوعي والمعرفة",
         SITE_INTRO_EN,
         home_page("en"), None),
        ("/ar/", "ar", "home", "/ar/", "أكرم غندر | Akram Ghander — مهندس الوعي والمعرفة",
         SITE_INTRO_AR,
         home_page("ar"), None),
        ("/books/", "en", "books", "/books/", "Books — Akram Ghander | مهندس الوعي والمعرفة",
         "BETWEEN SCIENCE AND MAGIC and Anomaly Files in the Matrix are available now. From the Matrix to Faith is coming soon.",
         books_hub("en"), None),
        ("/ar/books/", "ar", "books", "/ar/books/", "الكتب — أكرم غندر | مهندس الوعي والمعرفة",
         "بين العلم والسحر وملفات الخوارق في الماتريكس متاحان الآن. من الماتريكس للإيمان قريبًا.",
         books_hub("ar"), None),
        ("/books/from-matrix-to-faith/", "en", "book3", "/books/", "From the Matrix to Faith — coming soon",
         "A book for understanding the physical matrix of life. Coming in December 2026.", book3_en(), None),
        ("/ar/books/from-matrix-to-faith/", "ar", "book3", "/ar/books/", "من الماتريكس للإيمان — قريبًا",
         "كتاب لفهم المصفوفة الفيزيائية للحياة. يصدر في ديسمبر ٢٠٢٦.", book3_ar(), None),
        ("/research/", "en", "research", "/research/", "Deep research & research — Akram Ghander",
         "Deep research: articles and books. Research: Zenodo papers, with ORCID and OSF.",
         research_page("en"), None),
        ("/ar/research/", "ar", "research", "/ar/research/", "مساحة البحث العميق والأبحاث — أكرم غندر",
         "البحث العميق: المقالات والكتب. الأبحاث: أوراق Zenodo مع ORCID وOSF.",
         research_page("ar"), None),
        ("/videos/", "en", "videos", "/videos/", "Videos — Akram Ghander (مهندس الوعي والمعرفة)",
         "Short videos by Akram Ghander on YouTube, Instagram and Facebook.",
         videos_page("en"), None),
        ("/ar/videos/", "ar", "videos", "/ar/videos/", "مهندس الوعي والمعرفة — الفيديوهات — أكرم غندر",
         "فيديوهات قصيرة لأكرم غندر على يوتيوب وإنستغرام وفيسبوك.",
         videos_page("ar"), None),
        ("/articles/", "en", "articles", "/articles/", "Articles — Akram Ghander",
         "Articles by Akram Ghander on Substack and Medium, plus a TV interview on Cairo Drama Plus, grouped by topic.",
         articles_page("en"), None),
        ("/ar/articles/", "ar", "articles", "/ar/articles/", "المقالات — أكرم غندر",
         "مقالات أكرم غندر على Substack وMedium، ومعاها مقابلته التلفزيونية على كايرو دراما بلس، مرتبة بالموضوع.",
         articles_page("ar"), None),
        ("/prompt-engineering/", "en", "prompts", "/prompt-engineering/", "Prompt engineering — The Golden Map — Akram Ghander",
         "Prompt engineering as framed in Science and Magic, and the Golden Map system registered on 12 November 2025.",
         prompts_page("en"), None),
        ("/ar/prompt-engineering/", "ar", "prompts", "/ar/prompt-engineering/", "هندسة الأوامر — خريطتي الذهبية — أكرم غندر",
         "هندسة الأوامر كما وردت في كتاب بين العلم والسحر، ونظام خريطتي الذهبية المسجّل في ١٢ نوفمبر ٢٠٢٥.",
         prompts_page("ar"), None),
        ("/self-development/", "en", "self", "/self-development/", "Self-development as behavior modification — Akram Ghander",
         "A behavior-modification service: send a question and get in touch by message. Not therapy or treatment. Followed by work and studies (B.Top).",
         self_page("en"), "/assets/js/question-form.js"),
        ("/ar/self-development/", "ar", "self", "/ar/self-development/", "تطوير الذات كتعديل سلوكي — أكرم غندر",
         "خدمة تعديل سلوكي: ابعت سؤال وتواصل بالرسائل. مش علاج ومش ادعاء معالجة. وبعدها أعمال ودراسات (B.Top).",
         self_page("ar"), "/assets/js/question-form.js"),
        ("/links/", "en", "links", "/links/", "Official links — Akram Ghander | مهندس الوعي والمعرفة",
         "Official profiles and research identifiers for Akram Ghander (مهندس الوعي والمعرفة).",
         links_page("en"), None),
        ("/ar/links/", "ar", "links", "/ar/links/", "الروابط الرسمية — أكرم غندر | مهندس الوعي والمعرفة",
         "الحسابات الرسمية والمعرّفات البحثية لأكرم غندر (مهندس الوعي والمعرفة).",
         links_page("ar"), None),
    ]

    sitemap_entries = []
    for path, lang, pair, nav, title, desc, body, js in pages:
        html_out = page_shell(lang=lang, pair=pair, path=path, title=title, description=desc,
                              current_nav=nav, body=body, schema=schema, extra_js=js,
                              extra_head=PAGE_EXTRA_HEAD.get(path, ""))
        write_page(path, html_out)
        sitemap_entries.append((path, pair))

    # Static landing pages (hand-maintained files): add to the sitemap with their hreflang pair.
    sitemap_entries.append(("/anomaly-files/", "book2"))
    sitemap_entries.append(("/ar/anomaly-files/", "book2"))
    sitemap_entries.append(("/between-science-and-magic/", "book1"))
    sitemap_entries.append(("/ar/between-science-and-magic/", "book1"))

    redirects = [
        ("/en/", "/", "English home"),
        ("/en/between-science-and-magic/", "/between-science-and-magic/", "Science and Magic"),
        ("/en/anomaly-files/", "/anomaly-files/", "Anomaly Files in the Matrix"),
        ("/books/anomaly-files/", "/anomaly-files/", "Anomaly Files in the Matrix"),
        ("/ar/books/anomaly-files/", "/ar/anomaly-files/", "ملفات الخوارق في الماتريكس"),
        ("/books/between-science-and-magic/", "/between-science-and-magic/", "Science and Magic"),
        ("/ar/books/between-science-and-magic/", "/ar/between-science-and-magic/", "بين العلم والسحر"),
        ("/en/from-matrix-to-faith/", "/books/from-matrix-to-faith/", "From the Matrix to Faith"),
        ("/en/research/", "/research/", "Research"),
        ("/media/", "/articles/", "Articles"),
        ("/ar/media/", "/ar/articles/", "المقالات"),
        ("/en/media/", "/articles/", "Articles"),
        ("/work/", "/self-development/#work", "Work & studies (now part of Self-development & work)"),
        ("/ar/work/", "/ar/self-development/#work", "أعمال ودراسات (جزء من تطوير الذات والأعمال)"),
        ("/en/work/", "/self-development/#work", "Work & studies (now part of Self-development & work)"),
        ("/ask-and-solve/", "/self-development/", "Self-development as behavior modification"),
        ("/ar/ask-and-solve/", "/ar/self-development/", "تطوير الذات كتعديل سلوكي"),
        ("/en/ask-and-solve/", "/self-development/", "Self-development as behavior modification"),
        ("/ar/from-matrix-to-faith/", "/ar/books/from-matrix-to-faith/", "من الماتريكس للإيمان"),
        ("/home/", "/", "Home"),
    ]
    for src, dest, label in redirects:
        write_page(src, redirect_page(dest, label, dest.split("#")[0]))

    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + ORIGIN + "/sitemap.xml\n", encoding="utf-8")
    url_blocks = []
    for path, pair in sitemap_entries:
        ar_url, en_url = PAIRS[pair]
        url_blocks.append(
            "  <url>\n"
            f"    <loc>{ORIGIN}{path}</loc>\n"
            "    <changefreq>weekly</changefreq>\n"
            f'    <xhtml:link rel="alternate" hreflang="en" href="{ORIGIN}{en_url}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="ar" href="{ORIGIN}{ar_url}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{ORIGIN}{en_url}"/>\n'
            "  </url>"
        )
    # Newsletter section (Arabic only, hand-maintained). Keep every <url> block already in sitemap.xml
    # under /ar/daily/ and /ar/weekly/ (added by the uploader) so a rebuild never drops them.
    kept: dict[str, str] = {}
    old_sitemap = (ROOT / "sitemap.xml")
    if old_sitemap.is_file():
        for block in re.findall(r"  <url>.*?</url>", old_sitemap.read_text(encoding="utf-8"), flags=re.S):
            m = re.search(r"<loc>(.*?)</loc>", block)
            if m and m.group(1).startswith(tuple(ORIGIN + "/" + t for t in HAND_MAINTAINED_TREES)):
                kept[m.group(1)] = block
    for p in NEWSLETTER_SITEMAP_STATIC:
        kept.setdefault(
            ORIGIN + p,
            f"  <url>\n    <loc>{ORIGIN}{p}</loc>\n    <changefreq>daily</changefreq>\n  </url>",
        )
    # Keep the existing file order (uploader appends new issues); static section roots go first only if new.
    url_blocks.extend(kept.values())
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(url_blocks) + "\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "404.html").write_text(
        redirect_page("/", "This page was not found. Return home").replace("Redirecting…", "Page not found"),
        encoding="utf-8",
    )
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built {len(sitemap_entries)} pages. Schema: {SCHEMA_SOURCE}")


if __name__ == "__main__":
    build()
