# Projects catalog

The `/projects` page is generated. Brief and decisions: `docs/site-design/catalog.md`.

- **Data (source of truth):** `projects/initiatives.json`. One line per initiative: `slug`, `title`, `line`, `theme` (policy, sensemaking, renaissance, design), `role`, `start`, `end`, `status` (active, independent, complete, archived), `url`, `page` (a note on this site), `from` (parent slug), `tier` (1 major, 2 notable, 3 small), `featured` (the six shown first), `check`.
- **Involvement** (for `status: independent`): `lead_end` is the last year Rufus led it (bar solid until then); `involved_end` the last year of lesser involvement (bar lighter until then, dashed after). With neither, the bar is solid for the first two years, then dashed.
- **Unconfirmed facts:** `check: true` means the years are an estimate (printed with "c.") and role or lineage may be too; a list (`["involved_end"]`) names the doubtful fields only. Remove `check` once Rufus confirms.
- **Build:** `node scripts/build-projects.mjs` rewrites `projects/index.md`, the year classes at the end of `custom.css`, and the long-view chart in any page listed in the script's `EMBEDS` that has `<!-- longview:start -->` / `<!-- longview:end -->` markers (the timeline page). Then `python3 docs/site-design/home/build-home.py` for the home page chart, which reads the same file.
- **Style:** the CATALOG section of `custom.css`, scoped to `.catalog`. No inline styles and no script on the page (Flowershow's Markdown drops `style` attributes): bar positions come from classes `y2004…` and `w1…`. Theme colours are the `--th-*` variables.
- **Preview locally:** wrap the body of `projects/index.md` in `<div class="rendered-mdx is-plain">` in an HTML file that links `/custom.css`, and serve the repo root.
- **Who owns what:** this file's data and the long-view chart belong to the catalog; the timeline page (now, recent, this year) embeds the chart. Agreed with Rufus 2026-12-11.

The earlier screenshot gallery (`projects/catalog.html`, `catalog.css`, `catalog-assets/`, built in the planning repo from `portfolio/catalog-data.json`, 18 items, September 2026) is no longer linked from `/projects`. It is still published at `/projects/catalog.html` until Rufus decides whether to redirect or delete it.
