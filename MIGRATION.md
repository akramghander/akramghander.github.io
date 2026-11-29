# Migration plan — Google Sites → GitHub Pages

Status on 29 November 2026, Africa/Cairo (UTC+2): **local draft only**. Do not create the GitHub repository, push, or change live accounts until Akram approves.

Intended public URL after approval: `https://akramghander.github.io`  
Current live hub (leave up until cutover): `https://sites.google.com/view/akram4life`

The GitHub account `akramghander` already exists and already points at this identity (0 public repos at last check). A new username is not required.

---

## 1. Repo layout (this folder is the working copy)

Publish **this directory as the repository root** of a public repo named `akramghander.github.io` (GitHub user site).

```
akramghander.github.io/          ← repo root = this folder
  index.html                     Arabic home
  404.html
  .nojekyll                      skip Jekyll processing
  robots.txt
  sitemap.xml
  README.md
  MIGRATION.md
  build.py                       regenerate pages (not required on Pages itself)
  schema/person.json             JSON-LD graph (must stay in lockstep with the article pack)
  assets/css/site.css
  assets/img/…
  assets/files/…                 Anomaly Files sample pages
  en/index.html
  links/index.html
  ar/… and en/…                  book, research, media, ask-and-solve pages
  home/index.html                alias → /
  ar/index.html                  alias → /
```

Do not add a `CNAME` file until a custom domain is actually attached.

Keep `_preview/` out of the public site (already listed in `.gitignore` and disallowed in `robots.txt`). `build.py` can stay in the repo; it is not served as a page.

---

## 2. GitHub Pages settings (Akram must sign in)

After he approves the draft:

1. Sign in to `github.com/akramghander`.
2. Create a **public** repository named exactly `akramghander.github.io`.
3. Upload or push this folder to the `main` branch. (No one should do this until he says so.)
4. Open **Settings → Pages**.
5. Source: **Deploy from a branch**.
6. Branch: `main`, folder: `/ (root)`.
7. Save. The site will appear at `https://akramghander.github.io`. HTTPS is automatic on `*.github.io`.
8. Tick **Enforce HTTPS** if it is not already on.
9. No custom domain in this phase.

Publishing from a **private** repo would require a paid GitHub plan. A public personal/research site is allowed; GitHub Pages is not for ecommerce or SaaS.

Optional later, still under this account: a profile README in a repo named `akramghander/akramghander` (ORCID, NWM DOI, site URL) and a public NWM repo connected to Zenodo. Those are identity extras, not required to put the hub online.

---

## 3. Redirect / canonical strategy from Google Sites

Google Sites **cannot send an HTTP 301**. Plan for a notice, not a server redirect.

**On the new GitHub Pages site (already in this draft):**

- Every page has `<link rel="canonical">` pointing at the matching `https://akramghander.github.io…` URL.
- `sitemap.xml` and `robots.txt` use that origin.
- `/home/` and `/ar/` exist as aliases to the Arabic home, so old Sites paths have a clean counterpart.

**On the old Google Sites hub (only after Pages is live and approved):**

- Leave the Sites site up. Do not delete it.
- Add a **native text block** at the top of the homepage (and, if practical, Official Links):

  > انتقل الموقع إلى: https://akramghander.github.io  
  > This site has moved to https://akramghander.github.io

- A meta-refresh embed is optional and is **not** a 301. Prefer a large, obvious link.
- Do not promise that Google will transfer ranking from the Sites URL.

**Inbound links to update in one approved pass after Pages is live:**

- ORCID website URL  
- GitHub profile “blog” field  
- Substack / Medium about lines  
- Linktree  
- YouTube about links line  
- Any other profile that still points at `sites.google.com/view/akram4life`

Until that pass, the Person schema `url` and `@id` stay on the old hub (see below).

---

## 4. Person `@id` swap (do this last, same day, both copies)

Current Person `@id` (in `/workspace/anchor-article/schema.json` and embedded on every page of this draft):

`https://sites.google.com/view/akram4life/#person`

That is intentional: the site and the anchor article share one identifier while the live hub is still the Google Site.

**After** `akramghander.github.io` is approved and live, and the Sites notice is in place, change **both** of these in one pass:

1. `/workspace/anchor-article/schema.json` (or its successor)
2. The hub’s embedded JSON-LD (`python3 build.py` after the article file is updated, so they stay identical)

Suggested new values:

- Person `@id`: `https://akramghander.github.io/#person`
- Person `url`: `https://akramghander.github.io/`
- Book `@id`: `https://akramghander.github.io/#book-science-and-magic`

Add `sameAs` entries for the **old** URLs (`https://sites.google.com/view/akram4life` and the old `#person` id) so existing citations still resolve. Do not invent a second Person.

A custom domain, if he later buys one, is a second swap of the same kind (or is attached to Pages first, then `@id` moves to the domain). Cloudflare Pages is only worth considering at that stage (apex DNS, real 301s, `_headers`).

---

## 5. Schema lock and known differences (for review)

This draft imports `/workspace/anchor-article/schema.json` **verbatim**. A rebuild on 29 November 2026 confirmed the HTML JSON-LD matches that file exactly.

Visible pages still follow the site brief where the article graph is broader or still pending a decision:

| Topic | Visible site | JSON-LD (article file, used as-is) |
|---|---|---|
| X handle | Placeholder only: no `x.com` link. “Handle to be confirmed (@AkramGhander3 / @akramghander)” | `sameAs` currently includes `https://x.com/AkramGhander3` |
| Preprints on the Research page | The three named papers: NWM v2 `23126628` (concept `22133791`), Space Weather v4 `24474058`, Conditional Resonance v2 `22141871` | The graph also includes *Subjectively available time* (`22798972` / `22798973`) |
| Space Weather title | The shorter verified title (no parenthetical) | The graph still has the longer registered title with the parenthetical subtitle |
| Unified bio | Native identity block uses the approved home intro + NWM summary + ORCID | `description` is the article pack’s longer unified bio |

If Akram wants those four items identical, update the article `schema.json` first, then rerun `build.py`.

---

## 6. Cutover checklist

### A. Akram reviews (no login yet)

- [ ] Walk the local preview (Arabic + English, desktop + mobile).
- [ ] Approve or correct the native identity block, book copy, research DOI list, and official links.
- [ ] Choose the public X handle, **or** leave the visible placeholder and decide whether JSON-LD should keep `x.com/AkramGhander3` until the move is done.
- [ ] Confirm Conditional Resonance should stay linked (this draft links it).
- [ ] Confirm Gumroad and `akramghander5@gmail.com` may remain on the book / links pages.
- [ ] Approve this migration plan.

### B. Needs Akram’s GitHub login (after approval)

- [ ] Sign in as `akramghander`.
- [ ] Create the public repo `akramghander.github.io`.
- [ ] Push or upload this folder to `main`.
- [ ] Enable Pages from `main` / root and confirm HTTPS.
- [ ] Open `https://akramghander.github.io` and check the live pages once.

### C. Needs Akram’s approval (and in some cases his login) after Pages is live

- [ ] Add the move notice on the Google Sites homepage (and Official Links). This needs access to the Sites editor.
- [ ] Update inbound profile URLs (ORCID, GitHub blog field, Substack, Medium, Linktree, YouTube about). Each is a separate signed-in change.
- [ ] Swap Person `@id` / `url` (and the Book `@id`) in the article schema and rebuild the site, same day.
- [ ] Only later: custom domain, or Cloudflare, if he wants one.

### D. Do not do now

- Do not push, create the repo, or change live profiles.
- Do not delete the Google Site.
- Do not put “Awareness Engineer” on any page.
- Do not add a `CNAME` or buy a domain unless he asks.
