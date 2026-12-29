# Guide for the uploader (تيكو): adding to النشرة

Scope: this guide covers ONLY the newsletter section of akramghander.com.
You may add or edit files ONLY in these places:

  ar/daily/        (daily posts, posts.json)
  ar/weekly/       (weekly issues, issues.json)
  feed.xml         (one RSS feed for both)
  sitemap.xml      (add <url> entries only)

Do not touch any other file. Do not run build.py. Do not edit _template.html (copy it).
Publish only content that Akram has approved. Never write "B.Top" (no name, no logo) anywhere in this section.
This file is public (the site is served with .nojekyll, so every repo file is reachable by URL). It holds no secrets.

---------------------------------------------------------------------------
A. Add a DAILY post
---------------------------------------------------------------------------
One post per day. Folder name = date (YYYY-MM-DD, Africa/Cairo date). This name is also the "slug".

1. Create the folder and copy the template:
     mkdir ar/daily/2026-12-05
     cp ar/daily/_template.html ar/daily/2026-12-05/index.html      (the date above is only an example)

2. In ar/daily/<date>/index.html replace EVERY {{TOKEN}}. Tokens appear in several places
   (title, meta, JSON-LD schema, page body). Replace all occurrences.

   {{TITLE}}            article title (plain text)
   {{DESCRIPTION}}      one-sentence summary (plain text, no line breaks). Same text as "excerpt" in posts.json
   {{SLUG}}             the folder name, e.g. 2026-12-05
   {{DATE_ISO}}         2026-12-05
   {{DATE_AR}}          Arabic display date, e.g. ٥ ديسمبر ٢٠٢٦
   {{READING_MINUTES}}  whole number, words / 180 rounded up, minimum 1 (digits only, used in the schema too)
   {{KEYWORDS}}         the tags, comma separated, e.g.  AEO, GEO
   {{BODY_HTML}}        the article body as HTML: <p>...</p>, <h2>...</h2>, <ul>..</ul>, <blockquote>..</blockquote>
   {{SOURCES_LI}}       one line per source/inspiration:
                          <li><a href="https://example.com/page" rel="noopener">اسم المصدر</a></li>
                        Every post needs at least one link in المصدر / الإلهام.

   JSON-LD note: {{TITLE}}, {{DESCRIPTION}} and {{KEYWORDS}} also sit inside a JSON string. Do not put a double
   quote (") or a backslash in them. Do not use « » guillemets or long dashes (— –) in Arabic text: drop the marks, and write .. instead of a dash. Keep them on one line.

3. DELETE the line that starts with <meta name="robots" content="noindex, nofollow"> (it is only for the template),
   and delete the HTML comment at the top of <article> that begins "TEMPLATE for".
   Keep the author block, the signature أ.غ .. أرشيف NWM and the subscribe menu (اشترك card, nl-sub-card) as they are.

4. Add the post to ar/daily/posts.json. It is a JSON array; the page sorts newest first by "date".
   Add one object per post:
     {
       "title": "<same as {{TITLE}}>",
       "date": "2026-12-05",
       "slug": "2026-12-05",
       "excerpt": "<same as {{DESCRIPTION}}>",
       "tags": ["AEO", "GEO"]
     }
   Separate objects with commas. Check it:   python3 -m json.tool ar/daily/posts.json > /dev/null

5. Add an <item> to feed.xml, directly below the line "<!-- ITEMS: ... -->" (newest first), and set
   <lastBuildDate> to the current time (RFC 822, +0200):
     <item>
       <title>TITLE</title>
       <link>https://akramghander.com/ar/daily/2026-12-05/</link>
       <guid isPermaLink="true">https://akramghander.com/ar/daily/2026-12-05/</guid>
       <pubDate>Sat, 05 Dec 2026 08:00:00 +0200</pubDate>
       <dc:creator>أكرم غندر</dc:creator>
       <category>اليومي</category>
       <description>DESCRIPTION (plain text; escape & as &amp; and < as &lt;)</description>
     </item>
   Escape &, < and > in every text value. Check it:   python3 -c "import xml.dom.minidom as m; m.parse('feed.xml')"

6. Add a sitemap entry in sitemap.xml just before </urlset>. Keep the two-space indent on <url>:
     <url>
       <loc>https://akramghander.com/ar/daily/2026-12-05/</loc>
       <lastmod>2026-12-05</lastmod>
       <changefreq>never</changefreq>
     </url>

7. Final checks before commit:
     grep -c "{{" ar/daily/2026-12-05/index.html        -> must print 0
     grep -ci "noindex" ar/daily/2026-12-05/index.html  -> must print 0
     grep -ci "b.top" ar/daily/2026-12-05/index.html    -> must print 0
   Then commit to main and push. After about a minute check https://akramghander.com/ar/daily/2026-12-05/ returns 200.

---------------------------------------------------------------------------
B. Add a WEEKLY issue
---------------------------------------------------------------------------
Folder name = ISO week: YYYY-Www (example: 2026-W49). This is also the "slug" and {{ISSUE_ID}}.

1. mkdir ar/weekly/2026-W49 ; cp ar/weekly/_template.html ar/weekly/2026-W49/index.html

2. Replace EVERY {{TOKEN}} in the copy (same JSON-LD note as above):
   {{TITLE}}  {{DESCRIPTION}}  {{KEYWORDS}}  {{READING_MINUTES}}  as in the daily guide
   {{ISSUE_ID}}              2026-W49
   {{DATE_ISO}}              publication date, e.g. 2026-12-06
   {{DATE_AR}}               Arabic display date
   {{EDITORIAL_HTML}}        short editorial (افتتاحية), <p> paragraphs
   {{TREND_ANALYSIS_HTML}}   تحليل الاتجاه, <p> paragraphs
   {{WHERE_MAP_MOVES_HTML}}  closing إلى أين تتحرك الخريطة, <p> paragraphs
   {{SOURCES_LI}}            <li><a href="URL" rel="noopener">name</a></li> per source

3. The map (الخريطة). The SVG strip is fixed: stages SEO ← AEO ← GEO ← AIVO ← ADO/ARO (SEO on the right,
   movement goes left). Do not edit the strip itself. Each news item of the week is ONE dot on its stage
   plus ONE one-line comment:

   a) In the SVG, inside <g id="dots">, add one group per item (number items 1, 2, 3, ... in order):
        <g class="dot-g" data-item="1" data-stage="GEO"><circle class="dot" cx="350" cy="120" r="14"/><text class="dot-n" x="350" y="120">1</text></g>
      cx (and the text x) by stage:   SEO 620 | AEO 485 | GEO 350 | AIVO 215 | ADO/ARO 80
      cy (and the text y) slots, first dot of a stage at the bottom, then upward:  120, 90, 60, 30
      (max 4 dots per stage; if a stage has more news, merge items.)
      The template contains one placeholder dot (item 1 on GEO). Move or delete it. If a week has no
      dot for a stage that is fine.

   b) In <ol class="wmap-items"> add one <li> per item, same number, with a one-line comment:
        <li data-stage="GEO"><span class="n">1</span><span class="st">GEO</span><span>سطر تعليق واحد</span></li>
      Delete the placeholder <li> that contains {{ITEM_1_COMMENT}} if you do not use it.
      The comment should name the news and why it sits on that stage. One line, plain text.

4. Delete the noindex meta line and the "TEMPLATE for" HTML comment, as in the daily guide.

5. Add the issue to ar/weekly/issues.json (JSON array, same fields as posts.json):
     { "title": "...", "date": "2026-12-06", "slug": "2026-W49", "excerpt": "...", "tags": ["GEO"] }

6. feed.xml item: same as the daily item but with
     <link> and <guid>:  https://akramghander.com/ar/weekly/2026-W49/
     <category>الأسبوعي</category>

7. sitemap.xml entry: same as daily with <loc>https://akramghander.com/ar/weekly/2026-W49/</loc>

8. Same final checks (no "{{", no "noindex", no "b.top"), commit, push, verify 200.

---------------------------------------------------------------------------
C. Rules and notes
---------------------------------------------------------------------------
- Never invent content. Only publish what Akram approved. Facts need a real source link.
- The index pages (ar/daily/index.html, ar/weekly/index.html) are static; they read posts.json / issues.json
  in the browser and show a clean empty state when the array is empty. Never edit them.
- Dates: use the Africa/Cairo date. posts.json "date" and the folder name must match.
- To fix or remove a post: edit or delete its folder, then update posts.json / issues.json, feed.xml and
  sitemap.xml to match.
- The subscribe menu keeps بالإيميل as قريبًا until Akram connects Kit; the single wiring point is EMAIL_FORM.action in assets/js/subscribe.js. Leave the block as it is.
- Author schema (Person أكرم غندر, ORCID) is already in the templates. Do not change it.

---------------------------------------------------------------------------
C. Daily SECTIONS and تحديث المعلومة boxes (added 2026-12-13, Akram)
---------------------------------------------------------------------------
Every daily post carries ONE section in its posts.json entry: "section": "tech" | "anomalies" | "witness"
(تكنولوجيا / خوارق / شاهد محايد). After adding the post, run (from the newsletter workspace):
     python3 /workspace/akram-newsletter/sections.py sync /workspace/akram-site
It adds the small section label inside the post's .nl-meta (no article text changes) and regenerates the hub
ar/daily/index.html, the نشرة اليوم block on ar/prompt-engineering/, ar/anomaly-files/ and ar/research/, the section
<category> in feed.xml and the lastmod of those pages in sitemap.xml. Do not edit those generated regions by hand
(NL:HUB / NL:SECTION markers). So the uploader may also touch those files (generated by that script only).

تحديث المعلومة box: only inside the issue whose story it updates (same story), and always collapsed:
  <aside class="nl-update" aria-label="تحديث المعلومة"><details><summary>تحديث المعلومة</summary><div class="nl-upd-body">...</div></details></aside>
An update about a different story goes with that story (for anomalies: its card in خوارق الأسبوع), not as a box in an unrelated issue.

