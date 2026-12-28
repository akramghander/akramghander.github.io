#!/usr/bin/env python3
"""Finish English glossary, supermoon helper pages, language toggles, and Ask Gemini wiring."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PERSON = (ROOT / "schema" / "person.json").read_text()

NAV_EN = (
    '<nav class="main" aria-label="Sections">'
    '<a href="/">Home</a><a href="/about/">About Akram</a><a href="/videos/">Videos</a><a href="/books/">Books</a>'
    '<a href="/articles/">Articles</a><a href="/daily/">Newsletter</a>'
    '<a href="/research/">Deep research</a><a href="/prompt-engineering/">Prompt engineering</a>'
    '<a href="/self-development/">Self-development &amp; work</a></nav>'
)

FOOTER_EN = """  <footer class="site-footer">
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


def shell(title, description, canonical, ar_url, body, lang_href):
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="only light">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{canonical}">
  <link rel="alternate" hreflang="ar" href="{ar_url}">
  <link rel="alternate" hreflang="x-default" href="{canonical}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="en_US">
  <meta property="og:image" content="https://akramghander.com/assets/img/og-share.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="https://akramghander.com/assets/img/og-share.jpg">
  <meta name="twitter:site" content="@akramghander">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@450;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/site.css">
  <link rel="stylesheet" href="/assets/css/doors-home.css">
  <script src="/assets/js/subscribe.js" defer></script>
  <script src="/assets/js/glossary.js" defer></script>
  <script src="/assets/js/ask-gemini.js" defer></script>
  <script type="application/ld+json">
{PERSON}
  </script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <input type="checkbox" id="nav-toggle" class="nav-toggle">
    <div class="header-inner">
      <a class="brand" href="/">Akram Ghander<small>Consciousness &amp; Knowledge Engineer</small></a>
      <label class="nav-burger" for="nav-toggle" aria-label="Sections"><span></span></label>
      {NAV_EN}
      <a class="lang-toggle" href="{lang_href}" lang="ar" hreflang="ar" title="العربية">العربية</a>
    </div>
  </header>
  <main id="main">
{body}
  </main>
{FOOTER_EN}
</body>
</html>
"""


def write_glossary():
    index_body = """    <article class="section"><div class="wrap nl-article gl-page">
      <h1>Newsletter glossary</h1>
      <p class="meta">Search map: <span class="en">SEO to AEO to GEO to AIVO to ADO/ARO</span>. Terms that are still taking shape, with no settled consensus among experts.</p>
      <h2>Author's term</h2>
      <p>These two names are the ones Akram Ghander adopted for the agent stage on his map. They appeared in his article published on 22 October 2026.</p>
      <ul class="gl-list"><li><a href="/glossary/ado/"><strong class="en">ADO</strong></a> <span class="gl-badge" style="margin:0 .4rem">Author's term</span><br><span class="en">Agent Discovery Optimization</span>: being found by an AI agent.</li><li><a href="/glossary/aro/"><strong class="en">ARO</strong></a> <span class="gl-badge" style="margin:0 .4rem">Author's term</span><br><span class="en">Agent Recommendation Optimization</span>: being the option the agent recommends and chooses.</li></ul>
      <h2>Common terms</h2>
      <ul class="gl-list"><li><strong class="en">SEO</strong> <span class="gl-badge common" style="margin:0 .4rem">Common term</span><br><span class="en">Search Engine Optimization</span>: appearing in ordinary search results.</li><li><strong class="en">AEO</strong> <span class="gl-badge common" style="margin:0 .4rem">Common term</span><br><span class="en">Answer Engine Optimization</span>: being the direct answer shown by answer engines. <a href="https://akramghander.substack.com/p/38a" rel="noopener">Reference</a></li><li><strong class="en">GEO</strong> <span class="gl-badge common" style="margin:0 .4rem">Common term</span><br><span class="en">Generative Engine Optimization</span>: being cited in AI answers. <a href="https://medium.com/@akramghander5/beyond-geo-e33ae9ad708b" rel="noopener">Reference</a></li><li><strong class="en">AIVO</strong> <span class="gl-badge common" style="margin:0 .4rem">Common term</span><br><span class="en">AI Visibility Optimization</span>: the model knowing your name and mentioning you. <a href="https://doi.org/10.5281/zenodo.17428098" rel="noopener">Reference</a></li></ul>
      <p class="nl-signature">A.G. · NWM Archive</p>
    </div></article>"""
    (ROOT / "glossary").mkdir(exist_ok=True)
    (ROOT / "glossary" / "index.html").write_text(shell(
        "Newsletter glossary | Akram Ghander",
        "ADO and ARO (author's terms) and SEO, AEO, GEO, and AIVO (common terms): a short plain definition of each term on the search and AI map.",
        "https://akramghander.com/glossary/",
        "https://akramghander.com/ar/glossary/",
        index_body,
        "/ar/glossary/",
    ))

    ado = """    <article class="section"><div class="wrap nl-article gl-page">
      <p class="nl-tabs"><a href="/glossary/">&larr; All terms</a></p>
      <span class="gl-badge">Author's term</span>
      <h1><span class="en">ADO</span>: getting AI agents to discover you</h1>
      <p class="meta"><span class="en">Agent Discovery Optimization</span></p>
      <div class="gl-def"><p style="margin:0"><strong>Definition:</strong> ADO (Agent Discovery Optimization): being found by an AI agent.</p></div>
      <div class="nl-body">
        <p>That means you ready your name, your work, and your data so the AI agent, which searches on the user's behalf, can find you, understand you, and put you on its list.</p>
        <p>The agent does not read an article the way a person does. It looks for clear, consistent facts.</p>
        <p>ADO is the stage before ARO: discovery first.</p>
      </div>
      <h2>Author's term</h2>
      <p>Author's term means: this is the name Akram Ghander uses for a stage on his search map: SEO to AEO to GEO to AIVO to ADO/ARO. The map itself and its stages are still taking shape, and experts do not yet share one fixed meaning.</p>
      <dl class="facts">
        <dt>Date of the article where it appeared</dt><dd><time datetime="2026-10-22">22 October 2026</time></dd>
        <dt>Arabic article</dt><dd><a href="https://akramghander.substack.com/p/38a" rel="noopener">How you ready your digital infrastructure for the age of smart agents</a> (Substack, 22 October 2026)</dd>
        <dt>English article</dt><dd><a href="https://medium.com/@akramghander5/beyond-geo-e33ae9ad708b" rel="noopener">What's Beyond GEO...</a> (Medium, 22 October 2026)</dd>
        <dt>Neighboring term</dt><dd><a href="/glossary/aro/">ARO</a>: being the option the agent recommends and chooses.</dd>
      </dl>
      <h2>Honesty note</h2>
      <div class="gl-note"><p style="margin:0 0 .5rem">Wording with the same abbreviation and roughly the same meaning appeared from others before 22 October 2026, so this page does not say that Akram was the first to use the abbreviation. It only says this is the name he adopted on his map. Examples:</p><ul><li><a href="https://jinquerdolojan.com/agentic-discovery-optimization-getting-your-brand-retrieved-not-just-ranked/" rel="noopener">Jinque, "Agentic Discovery Optimization", 18 May 2026</a></li><li><a href="https://aigrowthagent.co/articles/agent-discovery-optimization-guide" rel="noopener">AI Growth Agent, "What Is Agent Discovery Optimization", 3 July 2026</a></li><li><a href="https://www.useomnia.com/knowledge-base/agent-discovery-optimization" rel="noopener">Omnia, "Agent Discovery Optimization (ADO)", 9 September 2026</a></li></ul></div>
      <h2>Common terms on the same map</h2>
      <p>SEO, AEO, GEO, and AIVO are common terms, and they are not the author's terms. <a href="/glossary/">See the glossary</a>.</p>
      <p class="nl-signature">A.G. · NWM Archive</p>
    </div></article>"""
    (ROOT / "glossary" / "ado").mkdir(exist_ok=True)
    (ROOT / "glossary" / "ado" / "index.html").write_text(shell(
        "ADO: getting AI agents to discover you | Akram Ghander",
        "ADO (Agent Discovery Optimization): being found by an AI agent. Akram Ghander's term for a stage on his map, published 22 October 2026.",
        "https://akramghander.com/glossary/ado/",
        "https://akramghander.com/ar/glossary/ado/",
        ado,
        "/ar/glossary/ado/",
    ))

    aro = """    <article class="section"><div class="wrap nl-article gl-page">
      <p class="nl-tabs"><a href="/glossary/">&larr; All terms</a></p>
      <span class="gl-badge">Author's term</span>
      <h1><span class="en">ARO</span>: getting AI agents to recommend you</h1>
      <p class="meta"><span class="en">Agent Recommendation Optimization</span></p>
      <div class="gl-def"><p style="margin:0"><strong>Definition:</strong> ARO (Agent Recommendation Optimization): being the option the agent recommends and chooses.</p></div>
      <div class="nl-body">
        <p>That means you become the option the agent recommends and chooses, not just a name sitting on the list.</p>
        <p>The agent compares, rules out, and nominates. ARO is the stage of nomination and choice.</p>
        <p>ARO is the stage after ADO.</p>
      </div>
      <h2 id="live-example">Live example: an ad under a ChatGPT answer</h2>
      <div class="nl-body">
        <p>Right now there are two ways to appear inside the smart assistant.</p>
        <p>The first: a paid ad, shown beside the answer.</p>
        <p>The second: that the agent itself chooses you and nominates you inside the answer.</p>
        <p>And that second path is the work of ARO, the last stage on the map.</p>
        <p>And ChatGPT itself writes under the ad:</p>
        <p dir="ltr" lang="en">"Ads do not influence the answers you get from ChatGPT."</p>
        <p>If that is accurate, the ad buys a place beside the answer, not a place inside it.</p>
      </div>
      <figure style="margin:1.2rem auto 1.6rem;max-width:420px;text-align:center">
        <picture>
          <source srcset="/assets/img/chatgpt-ad-2026-12-13.webp" type="image/webp">
          <img src="/assets/img/chatgpt-ad-2026-12-13.jpg" width="540" height="450" loading="lazy" decoding="async" alt="Screenshot from the ChatGPT app: an ad card marked Ad under the answer, with the advertiser name and logo covered, and under it a line that ads do not affect the answers" style="display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--line);box-shadow:0 8px 22px rgba(15,30,50,.12)">
        </picture>
        <figcaption style="margin-top:.55rem;font-size:.85rem;line-height:1.7;color:var(--muted)">Screenshot from ChatGPT on a phone, taken on 13 December 2026.<br>The advertiser name and logo are covered on purpose.</figcaption>
      </figure>
      <h2>Author's term</h2>
      <p>Author's term means: this is the name Akram Ghander uses for a stage on his search map: SEO to AEO to GEO to AIVO to ADO/ARO. The map itself and its stages are still taking shape, and experts do not yet share one fixed meaning.</p>
      <dl class="facts">
        <dt>Date of the article where it appeared</dt><dd><time datetime="2026-10-22">22 October 2026</time></dd>
        <dt>Arabic article</dt><dd><a href="https://akramghander.substack.com/p/38a" rel="noopener">How you ready your digital infrastructure for the age of smart agents</a> (Substack, 22 October 2026)</dd>
        <dt>English article</dt><dd><a href="https://medium.com/@akramghander5/beyond-geo-e33ae9ad708b" rel="noopener">What's Beyond GEO...</a> (Medium, 22 October 2026)</dd>
        <dt>Neighboring term</dt><dd><a href="/glossary/ado/">ADO</a>: being found by an AI agent.</dd>
      </dl>
      <h2>Honesty note</h2>
      <div class="gl-note"><p style="margin:0 0 .5rem">Wording with the same abbreviation and roughly the same meaning appeared from others before 22 October 2026, so this page does not say that Akram was the first to use the abbreviation. It only says this is the name he adopted on his map. Examples:</p><ul><li><a href="https://codifiedcommerce.com/blogs/shopify-agentic-partner/from-cro-to-aro-agent-recommendation-optimization" rel="noopener">Codified Commerce, "From CRO to ARO: Agent Recommendation Optimization", 31 August 2026</a></li></ul></div>
      <h2>Common terms on the same map</h2>
      <p>SEO, AEO, GEO, and AIVO are common terms, and they are not the author's terms. <a href="/glossary/">See the glossary</a>.</p>
      <p class="nl-signature">A.G. · NWM Archive</p>
    </div></article>"""
    (ROOT / "glossary" / "aro").mkdir(exist_ok=True)
    (ROOT / "glossary" / "aro" / "index.html").write_text(shell(
        "ARO: getting AI agents to recommend you | Akram Ghander",
        "ARO (Agent Recommendation Optimization): being the option an AI agent recommends and chooses. Akram Ghander's term for a stage on his map, published 22 October 2026.",
        "https://akramghander.com/glossary/aro/",
        "https://akramghander.com/ar/glossary/aro/",
        aro,
        "/ar/glossary/aro/",
    ))


DATES_REPL = [
    ('lang="ar" dir="rtl"', 'lang="en" dir="ltr"'),
    ("أقرب بدور عملاقة للأرض (2016 إلى 2036) | القمر العملاق | أكرم غندر",
     "Closest supermoon full moons to Earth (2016 to 2036) | Supermoon | Akram Ghander"),
    ("جدول مرجعي: أقرب البدور العملاقة للأرض من 2016 إلى 2036، بمسافة الحضيض والفرق عن بدر 24 ديسمبر 2026.",
     "Reference table: the closest supermoon full moons to Earth from 2016 to 2036, with perigee distance and the difference from the 24 December 2026 full moon."),
    ("https://akramghander.com/ar/daily/2026-12-22/dates/", "https://akramghander.com/daily/2026-12-22/dates/"),
    ('href="/ar/"', 'href="/"'),
    ("تخطي إلى المحتوى", "Skip to content"),
    ('aria-label="القسم"', 'aria-label="Sections"'),
    ('<a href="/ar/">الرئيسية</a><a href="/ar/videos/">مهندس الوعي</a><a href="/ar/books/">الكتب</a><a href="/ar/articles/">المقالات</a><a href="/ar/daily/" aria-current="page">النشرة</a><a href="/ar/research/">البحث العميق</a><a href="/ar/prompt-engineering/">هندسة الأوامر</a><a href="/ar/self-development/">تطوير الذات والأعمال</a>',
     '<a href="/">Home</a><a href="/videos/">Videos</a><a href="/books/">Books</a><a href="/articles/">Articles</a><a href="/daily/" aria-current="page">Newsletter</a><a href="/research/">Deep research</a><a href="/prompt-engineering/">Prompt engineering</a><a href="/self-development/">Self-development &amp; work</a>'),
    ('href="../">&rarr; الرجوع إلى المقال</a>', 'href="../">&larr; Back to the article</a>'),
    ("القمر العملاق · 24 ديسمبر 2026 · جدول مرجعي", "Supermoon · 24 December 2026 · Reference table"),
    ("أقرب بدور عملاقة للأرض (2016 إلى 2036)", "Closest supermoon full moons to Earth (2016 to 2036)"),
    ("لقطة حقيقية من NASA لتفاصيل القمر العملاق في سماء صافية", "A real NASA shot of supermoon detail in a clear sky"),
    ("لقطة حقيقية من أرشيف NASA (10 أغسطس 2014): تفاصيل القمر العملاق في سماء صافية",
     "A real shot from the NASA archive (10 August 2014): supermoon detail in a clear sky"),
    ("مفيش تعريف فلكي رسمي واحد للقمر العملاق، والمصادر بتختلف في الحد اللي بتعتبر عنده البدر عملاق.",
     "There is no single official astronomical definition of a supermoon, and sources differ on the cutoff at which they treat a full moon as super."),
    ("الجدول ده مش كل البدور العملاقة. هو بس <strong>أقرب البدور</strong> اللي كانت مسافة الحضيض فيها، يعني أقرب نقطة للقمر من مركز الأرض، <strong>أقل من 356,700 كم</strong>، بين 2016 و2036.",
     "This table is not every supermoon. It is only the <strong>closest full moons</strong> whose perigee distance, meaning the Moon's closest point to Earth's center, was <strong>less than 356,700 km</strong>, between 2016 and 2036."),
    ("عمود أقرب مسافة هو مسافة الحضيض من مركز الأرض لمركز القمر. المسافة لحظة اكتمال البدر نفسه ممكن تختلف عنها بعشرات الكيلومترات لو الحضيض جه قبل البدر أو بعده بساعات.",
     "The closest-distance column is the perigee distance from Earth's center to the Moon's center. The distance at the moment the full moon itself is complete can differ from that by tens of kilometers if perigee comes hours before or after the full moon."),
    ("تاريخ البدر", "Full moon date"),
    ("أقرب مسافة (كم)", "Closest distance (km)"),
    ("الفرق عن 2026", "Difference from 2026"),
    ("الفاصل عن اللي قبله", "Gap from the previous one"),
    ("14 نوفمبر 2016", "14 November 2016"),
    ("أقرب بـ 138 كم", "Closer by 138 km"),
    ("2 يناير 2018", "2 January 2018"),
    ("أقرب بـ 84 كم", "Closer by 84 km"),
    ("سنة وشهرين تقريبًا", "About 1 year and 2 months"),
    ("24 ديسمبر 2026", "24 December 2026"),
    ("حوالي 9 سنين", "About 9 years"),
    ("10 فبراير 2028", "10 February 2028"),
    ("أبعد بـ 28 كم", "Farther by 28 km"),
    ("30 مارس 2029", "30 March 2029"),
    ("أبعد بـ 15 كم", "Farther by 15 km"),
    ("25 نوفمبر 2034", "25 November 2034"),
    ("أول بدر أقرب فعليًا", "First full moon actually closer"),
    ("أقرب بـ 202 كم", "Closer by 202 km"),
    ("حوالي 5 سنين و8 شهور", "About 5 years and 8 months"),
    ("13 يناير 2036", "13 January 2036"),
    ("أقرب بـ 131 كم", "Closer by 131 km"),
    ("المسافات من جداول Fred Espenak على AstroPixels، بالتوقيت العالمي.",
     "Distances from Fred Espenak's tables on AstroPixels, in Universal Time."),
    ("فكرة الدفعات", "The idea of batches"),
    ("ليه مفيش بدر أقرب بين 2018 و2026؟", "Why is there no closer full moon between 2018 and 2026?"),
    ("أقرب بدر في الفترة دي كان 19 فبراير 2019، ومسافة الحضيض بتاعته 356,762 كم، يعني أبعد من بدر 2026. فالبدر الجاي هو أقرب بدر عملاق منذ يناير 2018.",
     "The closest full moon in that stretch was 19 February 2019, and its perigee distance was 356,762 km, which is farther than the 2026 full moon. So the next full moon is the closest supermoon since January 2018."),
    ("ليه 2028 و2029 زي 2026 عمليًا؟", "Why are 2028 and 2029 practically like 2026?"),
    ("الفرق 28 كم و15 كم من حوالي 357 ألف كم، وده فرق محدش هيلاحظه بالعين. فالقرب ده مكمل في دفعة 2026 لحد 2029.",
     "The difference is 28 km and 15 km out of about 357 thousand km, and that is a difference nobody will notice by eye. So this closeness continues in the 2026 batch through 2029."),
    ("ليه 25 نوفمبر 2034؟", "Why 25 November 2034?"),
    ("لأنه أول بدر أقرب فعليًا من بدر 2026، وأقرب منه بـ 202 كم، وبيه تبدأ الدفعة الجاية. والظاهرة دي بتيجي على دفعات: بدرين أو تلاتة في سنين متقاربة، وبعدها بتغيب سنين.",
     "Because it is the first full moon actually closer than the 2026 full moon, closer by 202 km, and with it the next batch begins. This phenomenon comes in batches: two or three full moons in nearby years, then it is gone for years."),
    ("آخر مراجعة: 22 ديسمبر 2026", "Last review: 22 December 2026"),
    ("المصادر:", "Sources:"),
    ("Fred Espenak / AstroPixels: مسافات الحضيض والأوج 2001 إلى 2100",
     "Fred Espenak / AstroPixels: perigee and apogee distances 2001 to 2100"),
    ("Fred Espenak / AstroPixels: البدر عند الحضيض 2001 إلى 2100",
     "Fred Espenak / AstroPixels: full moon at perigee 2001 to 2100"),
    ("timeanddate: ما هو القمر العملاق", "timeanddate: What is a supermoon"),
    ("نماذج أخرى من لقطات القمر العملاق (من أرشيف NASA)", "Other supermoon shots (from the NASA archive)"),
    ("شروق القمر العملاق فوق الأفق (NASA، 19 أغسطس 2024)", "Supermoon rising above the horizon (NASA, 19 August 2024)"),
    ("تفاصيل القمر العملاق في سماء صافية (NASA، 10 أغسطس 2014)", "Supermoon detail in a clear sky (NASA, 10 August 2014)"),
    ("القمر العملاق الأبيض الساطع في سماء الليل (NASA، 10 أغسطس 2014)", "Bright white supermoon in the night sky (NASA, 10 August 2014)"),
    ("اضغط على أي صورة لتفتح بالحجم الكامل.", "Click any image to open it at full size."),
    ("أفضل جوائز تصوير القمر والفلك عالميًا ←", "Top awards for moon and astronomy photography worldwide"),
    ("تقدر تتفرج على الصور الفائزة في المعرض الرسمي لمسابقة مصور الفلك للعام، المرصد الملكي في جرينتش.",
     "You can view the winning photos in the official exhibition of the Astronomy Photographer of the Year contest, the Royal Observatory Greenwich."),
    ("الرجوع إلى المقال ←", "Back to the article"),
    ("اعرف توقيت القمر العملاق في بلدك ←", "See the supermoon time in your country"),
    ('href="../times/"', 'href="../times/"'),
    ("الرئيسية", "Home"),
    ("مهندس الوعي", "Videos"),
    ("الروابط الرسمية", "Official links"),
    ("النشرة (RSS)", "Newsletter RSS"),
    ('lang="ar" dir="rtl"', 'lang="en" dir="ltr"'),
    ("«اعرف المعلومة جت منين… وتقيلة قد إيه»", "Know where it came from. Weigh what it's worth."),
    ("عرض الصورة بالحجم الكامل", "View image at full size"),
    ("إغلاق", "Close"),
    ("فتح الصورة الأصلية في صفحة جديدة", "Open the original image in a new page"),
]


def clone_helper(src: Path, dest: Path, replacements: list[tuple[str, str]], ar_url: str, en_url: str):
    text = src.read_text()
    for a, b in replacements:
        text = text.replace(a, b)
    if 'hreflang="en"' not in text:
        text = text.replace(
            f'<link rel="canonical" href="{en_url}">',
            f'<link rel="canonical" href="{en_url}">\n  <link rel="alternate" hreflang="en" href="{en_url}">\n  <link rel="alternate" hreflang="ar" href="{ar_url}">\n  <link rel="alternate" hreflang="x-default" href="{en_url}">',
        )
    if "ask-gemini.js" not in text:
        text = text.replace("</head>", '  <script src="/assets/js/ask-gemini.js" defer></script>\n</head>')
    if 'class="lang-toggle"' not in text:
        text = text.replace("</nav>", f'</nav>\n      <a class="lang-toggle" href="{ar_url.replace("https://akramghander.com", "")}" lang="ar" hreflang="ar" title="العربية">العربية</a>', 1)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)


TIMES_REPL = [
    ('lang="ar" dir="rtl"', 'lang="en" dir="ltr"'),
    ("اعرف توقيت القمر العملاق في بلدك | 24 ديسمبر 2026 | أكرم غندر",
     "See the supermoon time in your country | 24 December 2026 | Akram Ghander"),
    ("اختار بلدك واعرف توقيت اكتمال بدر القمر العملاق ولحظة الحضيض بتوقيت بلدك، يوم 24 ديسمبر 2026.",
     "Choose your country and see the supermoon full moon time and the moment of perigee in your local time, on 24 December 2026."),
    ("https://akramghander.com/ar/daily/2026-12-22/times/", "https://akramghander.com/daily/2026-12-22/times/"),
    ('href="/ar/"', 'href="/"'),
    ("تخطي إلى المحتوى", "Skip to content"),
    ('aria-label="القسم"', 'aria-label="Sections"'),
    ('<a href="/ar/">الرئيسية</a><a href="/ar/videos/">مهندس الوعي</a><a href="/ar/books/">الكتب</a><a href="/ar/articles/">المقالات</a><a href="/ar/daily/" aria-current="page">النشرة</a><a href="/ar/research/">البحث العميق</a><a href="/ar/prompt-engineering/">هندسة الأوامر</a><a href="/ar/self-development/">تطوير الذات والأعمال</a>',
     '<a href="/">Home</a><a href="/videos/">Videos</a><a href="/books/">Books</a><a href="/articles/">Articles</a><a href="/daily/" aria-current="page">Newsletter</a><a href="/research/">Deep research</a><a href="/prompt-engineering/">Prompt engineering</a><a href="/self-development/">Self-development &amp; work</a>'),
    ('href="/ar/daily/2026-12-22/">&rarr; الرجوع إلى المقال</a>', 'href="/daily/2026-12-22/">&larr; Back to the article</a>'),
    ("إلى محبي الطبيعة والتصوير.. ما يلي أنسب أماكن وتوقيت لرؤية خلابة وصورة تتكرر كل حقبة سنوات",
     "To lovers of nature and photography.. what follows are the best places and times for a striking view and a photo that returns only once every span of years"),
    ("القمر العملاق · 24 ديسمبر 2026", "Supermoon · 24 December 2026"),
    ("اعرف توقيت القمر العملاق في بلدك", "See the supermoon time in your country"),
    ("مواعيد اكتمال البدر ولحظة الحضيض بتوقيت كل بلد، وحالة القمر وقت الحضيض.",
     "Times of the full moon and the moment of perigee in each country's local time, and the Moon's state at perigee."),
    ("لقطة حقيقية للقمر العملاق فوق قمم جبال الألب", "A real shot of the supermoon above the peaks of the Alps"),
    ("لقطة حقيقية: القمر العملاق فوق قمتي Dent Blanche وMatterhorn في جبال الألب. تصوير ",
     "A real shot: the supermoon above the peaks of Dent Blanche and Matterhorn in the Alps. Photo by "),
    ("، ويكيميديا كومنز، برخصة ", ", Wikimedia Commons, licensed "),
    ('placeholder="ابحث عن بلدك..."', 'placeholder="Search for your country..."'),
    ('aria-label="ابحث عن بلدك"', 'aria-label="Search for your country"'),
    ("اعرض توقيت جهازي تلقائيًا", "Show my device time automatically"),
    ("مفيش بلد بالاسم ده في القايمة.", "No country by that name is on the list."),
    ("الرجوع إلى المقال ←", "Back to the article"),
    ("المواعيد محسوبة من التوقيت العالمي: اكتمال البدر 01:28 والتوقيت العالمي للحضيض 08:30 يوم 24 ديسمبر 2026.",
     "Times are calculated from Universal Time: full moon 01:28 and perigee Universal Time 08:30 on 24 December 2026."),
    ("نماذج أخرى من لقطات القمر العملاق (من أرشيف NASA)", "Other supermoon shots (from the NASA archive)"),
    ("شروق القمر العملاق فوق الأفق (NASA، 19 أغسطس 2024)", "Supermoon rising above the horizon (NASA, 19 August 2024)"),
    ("تفاصيل القمر العملاق في سماء صافية (NASA، 10 أغسطس 2014)", "Supermoon detail in a clear sky (NASA, 10 August 2014)"),
    ("القمر العملاق الأبيض الساطع في سماء الليل (NASA، 10 أغسطس 2014)", "Bright white supermoon in the night sky (NASA, 10 August 2014)"),
    ("اضغط على أي صورة لتفتح بالحجم الكامل.", "Click any image to open it at full size."),
    ("أفضل جوائز تصوير القمر والفلك عالميًا ←", "Top awards for moon and astronomy photography worldwide"),
    ("تقدر تتفرج على الصور الفائزة في المعرض الرسمي لمسابقة مصور الفلك للعام، المرصد الملكي في جرينتش.",
     "You can view the winning photos in the official exhibition of the Astronomy Photographer of the Year contest, the Royal Observatory Greenwich."),
    ("الرئيسية", "Home"),
    ("مهندس الوعي", "Videos"),
    ("الروابط الرسمية", "Official links"),
    ("النشرة (RSS)", "Newsletter RSS"),
    ("«اعرف المعلومة جت منين… وتقيلة قد إيه»", "Know where it came from. Weigh what it's worth."),
    ("عرض الصورة بالحجم الكامل", "View image at full size"),
    ("إغلاق", "Close"),
    ("فتح الصورة الأصلية في صفحة جديدة", "Open the original image in a new page"),
    ("'ar-EG'", "'en-GB'"),
    ("فجرًا", "before dawn"),
    ("صباحًا", "in the morning"),
    ("ظهرًا", "at noon"),
    ("عصرًا", "in the afternoon"),
    ("مساءً", "in the evening"),
    ("ليلًا", "at night"),
    ("ظاهر في السماء وقت الحضيض", "Visible in the sky at perigee"),
    ("تحت الأفق وقت الحضيض — أنسب وقت للرؤية مساء 23 وفجر 24 ومساء 24 ديسمبر بعد الغروب",
     "Below the horizon at perigee. Best viewing: evening of 23, dawn of 24, and evening of 24 December after sunset"),
    ("اكتمال البدر", "Full moon"),
    ("لحظة الحضيض", "Moment of perigee"),
    ("حالة الرؤية وقت الحضيض", "Visibility at perigee"),
    ("في القاهرة: شروق 23 ديسمبر 4:14 عصرًا · غروب 24 ديسمبر 7:12 صباحًا · شروق 24 ديسمبر 5:26 مساءً",
     "In Cairo: moonrise 23 December 4:14 PM, moonset 24 December 7:12 AM, moonrise 24 December 5:26 PM"),
    ("توقيت جهازك", "Your device's time"),
    ('"name": "مصر"', '"name": "Egypt"'),
    ('"city": "القاهرة"', '"city": "Cairo"'),
    ('"name": "السعودية"', '"name": "Saudi Arabia"'),
    ('"city": "الرياض"', '"city": "Riyadh"'),
    ('"name": "الإمارات"', '"name": "United Arab Emirates"'),
    ('"city": "دبي"', '"city": "Dubai"'),
    ('"name": "الكويت"', '"name": "Kuwait"'),
    ('"name": "قطر"', '"name": "Qatar"'),
    ('"name": "البحرين"', '"name": "Bahrain"'),
    ('"name": "عُمان"', '"name": "Oman"'),
    ('"name": "الأردن"', '"name": "Jordan"'),
    ('"name": "فلسطين"', '"name": "Palestine"'),
    ('"name": "لبنان"', '"name": "Lebanon"'),
    ('"name": "سوريا"', '"name": "Syria"'),
    ('"name": "العراق"', '"name": "Iraq"'),
    ('"name": "اليمن"', '"name": "Yemen"'),
    ('"name": "السودان"', '"name": "Sudan"'),
    ('"name": "ليبيا"', '"name": "Libya"'),
    ('"name": "تونس"', '"name": "Tunisia"'),
    ('"name": "الجزائر"', '"name": "Algeria"'),
    ('"name": "المغرب"', '"name": "Morocco"'),
    ('"name": "موريتانيا"', '"name": "Mauritania"'),
    ('"name": "تركيا"', '"name": "Turkey"'),
    ('"name": "بريطانيا"', '"name": "United Kingdom"'),
    ('"name": "ألمانيا وفرنسا"', '"name": "Germany and France"'),
    ('"name": "أمريكا — شرق"', '"name": "United States, East"'),
    ('"city": "نيويورك"', '"city": "New York"'),
    ('"name": "أمريكا — غرب"', '"name": "United States, West"'),
    ('"city": "لوس أنجلوس"', '"city": "Los Angeles"'),
    ('"name": "كندا"', '"name": "Canada"'),
    ('"city": "تورونتو"', '"city": "Toronto"'),
]


def add_script(path: Path):
    text = path.read_text()
    changed = False
    if "ask-gemini.js" not in text and "</head>" in text:
        text = text.replace("</head>", '  <script src="/assets/js/ask-gemini.js" defer></script>\n</head>', 1)
        changed = True
    if changed:
        path.write_text(text)


def add_ar_toggle(path: Path, en_href: str):
    text = path.read_text()
    if 'class="lang-toggle"' in text:
        return
    if "</nav>" not in text:
        return
    toggle = f'\n      <a class="lang-toggle" href="{en_href}" lang="en" hreflang="en" title="English">EN</a>'
    text = text.replace("</nav>", "</nav>" + toggle, 1)
    if 'hreflang="en"' not in text and 'rel="canonical"' in text:
        text = text.replace(
            '<link rel="canonical"',
            f'<link rel="alternate" hreflang="en" href="https://akramghander.com{en_href}">\n  <link rel="alternate" hreflang="ar" href="https://akramghander.com{path_to_url(path)}">\n  <link rel="canonical"',
            1,
        )
    path.write_text(text)


def path_to_url(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel.endswith("index.html"):
        rel = rel[: -len("index.html")]
    return "/" + rel


def wire_ask_gemini():
    pages = []
    pages += list((ROOT / "daily").rglob("index.html"))
    pages += list((ROOT / "weekly").rglob("index.html"))
    pages += list((ROOT / "ar" / "daily").rglob("index.html"))
    pages += list((ROOT / "ar" / "weekly").rglob("index.html"))
    pages += [
        ROOT / "videos" / "index.html",
        ROOT / "ar" / "videos" / "index.html",
        ROOT / "articles" / "index.html",
        ROOT / "ar" / "articles" / "index.html",
        ROOT / "glossary" / "index.html",
        ROOT / "glossary" / "ado" / "index.html",
        ROOT / "glossary" / "aro" / "index.html",
    ]
    for p in pages:
        if p.exists():
            add_script(p)


def wire_language():
    # Arabic daily issues
    for p in (ROOT / "ar" / "daily").glob("*/index.html"):
        slug = p.parent.name
        if slug.startswith("_"):
            continue
        add_ar_toggle(p, f"/daily/{slug}/")
    add_ar_toggle(ROOT / "ar" / "daily" / "index.html", "/daily/")
    add_ar_toggle(ROOT / "ar" / "daily" / "2026-12-22" / "times" / "index.html", "/daily/2026-12-22/times/")
    add_ar_toggle(ROOT / "ar" / "daily" / "2026-12-22" / "dates" / "index.html", "/daily/2026-12-22/dates/")
    for p in (ROOT / "ar" / "weekly").glob("*/index.html"):
        if p.parent.name.startswith("_"):
            continue
        add_ar_toggle(p, f"/weekly/{p.parent.name}/")
    add_ar_toggle(ROOT / "ar" / "weekly" / "index.html", "/weekly/")
    add_ar_toggle(ROOT / "ar" / "glossary" / "index.html", "/glossary/")
    add_ar_toggle(ROOT / "ar" / "glossary" / "ado" / "index.html", "/glossary/ado/")
    add_ar_toggle(ROOT / "ar" / "glossary" / "aro" / "index.html", "/glossary/aro/")


VIDEO_EN = {
    "لو اللي بيتكلم مجنون… فالمستمع عاقل | تقرير تزييف الوعي": "If the speaker is mad, the listener is sane | Awareness forgery report",
    "تقرير تزييف الوعي": "Awareness forgery report",
    "تفتكروا إحنا فعلًا بنستخدم 10% بس من مخنا؟ لما تسأل أي ذكاء اصطناعي، هيطلعلك ٢٧ معلومة وصفر مصادر":
        "Do you think we really use only 10% of our brains? Ask any AI and you get 27 facts and zero sources",
    "منهج الشاهد المحايد": "The Neutral Witness Methodology",
    "كتاب بين العلم والسحر": "The book Between Science and Magic",
    "إزاي تملك التكنولوجيا والذكاء الاصطناعي قبل ما هي تملكك؟ هندسة الوعي بدأت":
        "How do you own technology and AI before they own you? Awareness engineering has begun",
    "القلب جهاز إرسال واستقبال": "The heart is a transmitter and a receiver",
    "المرجعية وسط العصر الرقمي هي العلم والدين": "The reference point in the digital age is science and religion",
    "المنطقة الرمادية بين التوعية والتشتيت": "The gray zone between awareness and distraction",
}


def translate_videos():
    media_path = ROOT / "data" / "media.json"
    data = json.loads(media_path.read_text())
    for item in data["items"]:
        title = item.get("display_title") or ""
        if title in VIDEO_EN:
            item["display_title_en"] = VIDEO_EN[title]
            item["gloss_en"] = VIDEO_EN[title]
    media_path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")

    page = ROOT / "videos" / "index.html"
    text = page.read_text()
    for ar, en in VIDEO_EN.items():
        text = text.replace(ar, en)
    # leftover Arabic punctuation in English titles
    text = text.replace("…", "...")
    page.write_text(text)


def update_llms():
    p = ROOT / "llms.txt"
    text = p.read_text()
    text = text.replace(
        "The newsletter is Arabic only.",
        "The newsletter is published in Arabic and English.",
    )
    text = text.replace(
        "and publishes an Arabic daily and weekly newsletter.",
        "and publishes a daily and weekly newsletter in Arabic and English.",
    )
    text = text.replace(
        "- [Daily newsletter](https://akramghander.com/daily/): A daily Neutral Witness Methodology report that traces where a claim came from and how much weight it carries. One issue is in English so far; the other issues are in Arabic.",
        "- [Daily newsletter](https://akramghander.com/daily/): A daily Neutral Witness Methodology report that traces where a claim came from and how much weight it carries. Full English issues.",
    )
    text = text.replace(
        "- [Weekly newsletter (Arabic)](https://akramghander.com/ar/weekly/): A short editorial, a trend analysis, and the map of stages from SEO to ADO/ARO.",
        "- [Weekly newsletter](https://akramghander.com/weekly/): A short editorial, a trend analysis, and the map of stages from SEO to ADO/ARO.\n- [Weekly newsletter (Arabic)](https://akramghander.com/ar/weekly/): A short editorial, a trend analysis, and the map of stages from SEO to ADO/ARO.",
    )
    text = text.replace(
        "- [RSS feed (Arabic)](https://akramghander.com/feed.xml): Feed of newsletter issues.",
        "- [RSS feed (English)](https://akramghander.com/feed-en.xml): Feed of English newsletter issues.\n- [RSS feed (Arabic)](https://akramghander.com/feed.xml): Feed of Arabic newsletter issues.",
    )
    text = text.replace(
        "- [Glossary (Arabic)](https://akramghander.com/ar/glossary/): Short plain-text definitions of SEO, AEO, GEO, AIVO, ADO, and ARO.",
        "- [Glossary](https://akramghander.com/glossary/): Short plain-text definitions of SEO, AEO, GEO, AIVO, ADO, and ARO.\n- [Glossary (Arabic)](https://akramghander.com/ar/glossary/): Short plain-text definitions of SEO, AEO, GEO, AIVO, ADO, and ARO.",
    )
    p.write_text(text)


def main():
    write_glossary()
    clone_helper(
        ROOT / "ar" / "daily" / "2026-12-22" / "dates" / "index.html",
        ROOT / "daily" / "2026-12-22" / "dates" / "index.html",
        DATES_REPL,
        "https://akramghander.com/ar/daily/2026-12-22/dates/",
        "https://akramghander.com/daily/2026-12-22/dates/",
    )
    clone_helper(
        ROOT / "ar" / "daily" / "2026-12-22" / "times" / "index.html",
        ROOT / "daily" / "2026-12-22" / "times" / "index.html",
        TIMES_REPL,
        "https://akramghander.com/ar/daily/2026-12-22/times/",
        "https://akramghander.com/daily/2026-12-22/times/",
    )
    translate_videos()
    wire_ask_gemini()
    wire_language()
    update_llms()
    print("glossary, helper pages, videos, language toggles, Ask Gemini wired")


if __name__ == "__main__":
    main()
