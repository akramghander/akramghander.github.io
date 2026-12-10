# Akram Ghander — public hub (local draft)

Static replacement for [sites.google.com/view/akram4life](https://sites.google.com/view/akram4life). Built to be published later as the GitHub Pages user site `https://akramghander.github.io` from the existing account `github.com/akramghander`.

**This folder is a local draft only.** Nothing has been pushed, no GitHub repository has been created, and no live account has been changed. Do not publish until Akram approves the exact pages.

Display name everywhere: **Akram Ghander | أكرم غندر — مهندس الوعي**. The phrase “Awareness Engineer” is not used.

## Preview locally

```bash
cd /workspace/hub-site
python3 -m http.server 8080
```

Then open `http://127.0.0.1:8080/` (English home, the default) and `http://127.0.0.1:8080/ar/` (Arabic). `/en/` redirects to `/`.

To regenerate pages after a schema or copy change:

```bash
python3 /workspace/hub-site/build.py
```

If `/workspace/anchor-article/schema.json` exists, the builder embeds that file **verbatim** as the page JSON-LD so the site and the anchor article share the same Person `@id`, `name`, `alternateName`, and `sameAs`. Otherwise it refuses to invent a second graph.

## Layout

| Path | Page |
|---|---|
| `/` | English home (default) |
| `/ar/` | Arabic home |
| `/videos/` · `/ar/videos/` | مهندس الوعي — videos, each by title with a direct link |
| `/books/` · `/ar/books/` | Books and buying, plus a placeholder page viewer |
| `/books/between-science-and-magic/` · `/ar/books/…` | Science and Magic (buy links + related videos) |
| `/anomaly-files/` · `/ar/anomaly-files/` | Anomaly Files landing (static HTML, hand-maintained; AR page has the reel). `/books/anomaly-files/` redirects here |
| `/books/from-matrix-to-faith/` · `/ar/books/…` | From the Matrix to Faith (coming soon, December 2026) |
| `/articles/` · `/ar/articles/` | Articles, each by title with a direct link |
| `/research/` · `/ar/research/` | Research first (Zenodo papers, ORCID, OSF), then deep research: articles, then books |
| `/self-development/` · `/ar/self-development/` | Self-development as behavior modification, followed by a «Work & studies / أعمال ودراسات» section (`#work`: B.Top card and a coming-soon placeholder). `/work/` and `/ar/work/` redirect here |
| `/prompt-engineering/` · `/ar/prompt-engineering/` | Prompt engineering, tied to the book and «خريطتي الذهبية» |
| `/links/` · `/ar/links/` | Official links (LinkedIn is not a visible button) |
| `/media/` · `/ar/media/` | Combined articles + videos (kept for old URLs) |
| `/en/` and `/home/` | Redirect to `/` |
| `/ask-and-solve/` | Redirect to `/self-development/` |

A single B.Top link (`https://btop-ads-coder.github.io/`) sits in the header and footer. There is no marketing or business section.

Person `@id` remains `https://sites.google.com/view/akram4life/#person` until an approved cutover. Visible X links stay a placeholder until a handle is chosen.
