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
| `/articles/` · `/ar/articles/` | Start here (featured articles + TV interview), then articles by topic. Page JSON-LD: interview VideoObject + ItemList of Article |
| `/research/` · `/ar/research/` | Research first (Zenodo papers, ORCID, OSF), then deep research: articles, then books |
| `/self-development/` · `/ar/self-development/` | Self-development as behavior modification, followed by a «Work & studies / أعمال ودراسات» section (`#work`: B.Top card and a coming-soon placeholder). `/work/` and `/ar/work/` redirect here |
| `/prompt-engineering/` · `/ar/prompt-engineering/` | Prompt engineering, tied to the book and «خريطتي الذهبية» |
| `/links/` · `/ar/links/` | Official links (LinkedIn is not a visible button) |
| `/media/` · `/ar/media/` | Redirect to `/articles/` · `/ar/articles/` (meta refresh + canonical; Start here + TV interview now live on the Articles page) |
| `/en/` and `/home/` | Redirect to `/` |
| `/ask-and-solve/` | Redirect to `/self-development/` |

A single B.Top link (`https://btop-ads-coder.github.io/`) sits in the header and footer. There is no marketing or business section.

Person `@id` remains `https://sites.google.com/view/akram4life/#person` until an approved cutover. Visible X links stay a placeholder until a handle is chosen.


## Media data layer (articles, videos, reels)

- `data/media.json` is the single source of truth. `build.py` renders `/articles/` and `/videos/` (EN + AR), their page JSON-LD and the research page rows from it. Do not edit those pages by hand.
- Per item: `display_title`, `topic` (nwm / ai / aware / other), `featured` + `featured_group` (Start here block), `hidden`, `expires` (YYYY-MM-DD; hidden automatically on builds after that date), `needs_review`, plus `original_title` as the platforms published it.
- `python3 scripts/pull_feeds.py` (dry run) / `--write` reads the Substack, Medium and YouTube feeds and only ADDS new items, with `hidden: true` and `needs_review: true`. It never edits an existing item (hidden ones included), so cleaned text cannot come back.
- To publish a new item: set `hidden: false`, `needs_review: false`, fix `display_title` and `topic`, run `python3 build.py`, check `git diff --stat` (build.py can turn the Anomaly Files landings into redirects; restore them if it does), commit and push.
- `.github/workflows/link-check.yml` checks every external link weekly (Mondays) and opens or updates one GitHub issue titled "Broken external links (weekly check)".
