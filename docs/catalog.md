# Projects: data model and catalog

Every project or initiative is one page in `projects/`. The page's frontmatter is the source of truth; the `/projects` catalog, the timeline chart, the home page chart and `projects/initiatives.json` are all generated from it. Brief and design decisions: `docs/site-design/catalog.md`.

## Add a project

1. Create `projects/<Name>.md` (natural-language file name, as everywhere on the site) from the template below.
2. Run `node scripts/build-projects.mjs`. It stops with a plain message if a field is missing or wrong.
3. Run `python3 docs/site-design/home/build-home.py` to refresh the home page chart (`index.md`). It shows tier 1 and 2 only, so a tier 3 project changes nothing there.
4. Commit everything the two scripts changed.

```markdown
---
created: 2026-12-11
title: "Name as shown"
description: "One line: what it is, in plain words."
theme: sensemaking
role: "Founder"
start: 2026
end:
status: active
homepage:
from:
tier: 3
tags: [project]
---

<!-- project:start -->
<!-- project:end -->

Anything you want to say about it: story, role, outcome, links.
```

To change a project, edit its fields and run the script again. To take a page out of the catalog but keep it, remove `theme`: it then shows under "Notes and smaller experiments". A page in `projects/` with no `theme` is an ordinary note and needs none of these fields.

## Fields

Write each field on one line as `key: value`. Put text in double quotes.

| Field | Needed | Meaning |
|---|---|---|
| `title` | yes | Name shown in the catalog and as the page heading. Defaults to the file name. |
| `description` | yes | The one line shown under the name, in the catalog and at the top of the page. |
| `theme` | yes | Area of work: `policy`, `sensemaking`, `renaissance` or `design`. Having this field is what puts a page in the catalog. Titles and order of the themes are at the top of the script. |
| `role` | yes | Rufus's part, a few words: "Founder", "Co-founder; board member to 2008". |
| `start` | yes | Year it began. The timeline starts at the earliest one. |
| `end` | no | Year it ended. Leave empty if it carries on. A `complete` project with no `end` shows its start year only (a book: "2018"). |
| `status` | yes | `active` (Rufus still works on it), `independent` (it carries on without him), `complete` (finished as intended, such as a book or a board term) or `archived` (stopped or shelved). |
| `homepage` | no | Its own site, such as `https://ckan.org/`. |
| `from` | no | The project it grew out of: that page's file name without `.md`, such as `"Open Knowledge Foundation"` (capitals do not matter). Gives "Grew out of" and "Led to" on both pages. |
| `tier` | no | `1` major (shown as a card), `2` notable (shown in the list), `3` small (shown in the "Also" line). Defaults to 3. |
| `featured` | no | `true` for the few shown first on `/projects` and in the short timeline (six today). Needs `tier: 1`. |
| `lead_end` | no | For `status: independent`: last year Rufus led it. The bar is solid until then. |
| `involved_start` | no | For `status: independent`: the year Rufus came back in a lesser role, such as a board seat, after a gap. The bar is dashed between `lead_end` and this year. Leave out if there was no gap. |
| `involved_end` | no | For `status: independent`: last year of lesser involvement. The bar is lighter until then and dashed after (the organisation carries on without him). With no `lead_end` either, the bar is solid for two years, then dashed. Example, Open Knowledge Foundation: `start: 2004`, `lead_end: 2015`, `involved_start: 2018`, `involved_end: 2020`. |
| `pause_start`, `pause_end` | no | For a project that stopped and was picked up again: the last year before the pause and the year it resumed. Nothing is drawn in between. Example, Reports That Matter: `start: 2016`, `pause_start: 2018`, `pause_end: 2025`. Not used with `status: independent`. |
| `milestones` | no | Moments worth marking on the bar, each a year then a few words: `["2018 published"]`. Shown as a diamond on the timeline (the words on hover) and in the facts block. |
| `check` | no | Facts awaiting Rufus's confirmation. `true`: the years are an estimate, printed with "c."; role or lineage may be too. A list such as `[involved_end]` names the doubtful fields only (and is passed into `initiatives.json` as a list). Remove once confirmed. |
| `slug` | no | Short id used in `initiatives.json` and by the home page chart. Defaults to the file name in lower case with hyphens. Set it only to keep an old id stable. |
| `shot` | no | Name of a screenshot in `projects/catalog-assets/` (without `.webp`), shown on the project's page. |

Other frontmatter on a page (`created`, `tags`, `code`, anything else) is left alone.

## What the script writes

`node scripts/build-projects.mjs` reads every `projects/*.md` that has a `theme` and rewrites:

- `projects/index.md`: the catalog page. Never edit by hand.
- The facts block on each project page, between `<!-- project:start -->` and `<!-- project:end -->`: role, years, status, site, what it grew out of and led to. Text outside the markers is yours and is never touched.
- `projects/initiatives.json`: the same data in one file, read by `docs/site-design/home/build-home.py` for the home page chart. Generated: do not edit.
- The long-view chart in any page listed in the script's `EMBEDS` that has `<!-- longview:start -->` / `<!-- longview:end -->` markers (the timeline page, once it is merged; skipped with a message until then).
- The year classes at the end of `custom.css`.

## Style and preview

- Timeline key: solid = leading it; faded = less involved (such as a board seat); dotted outline = it carries on without Rufus; blank = paused; diamond = milestone.
- Bar widths use classes `yrs1…`, never `w1…`: Flowershow's own styles define `.w1`… as small fixed widths and override ours (this squashed every bar on the live site until 2026-12-13, while local previews looked right).
- Styles: the CATALOG section of `custom.css` (scoped to `.catalog`) and the PROJECT PAGE FACTS section (scoped to `.proj`). No inline styles and no script (Flowershow's Markdown drops `style` attributes): bar positions come from classes `y2004…` and `w1…`. Theme colours are the `--th-*` variables.
- Preview locally: wrap the body of `projects/index.md` in `<div class="rendered-mdx is-plain">` in an HTML file that links `/custom.css`, and serve the repo root.
- Who owns what: the project data and the long-view chart belong to the catalog; the timeline page (now, recent, this year) embeds the chart. Agreed with Rufus 2026-12-11.

## History

- 2026-12-11: the old `project/` folder (16 pages from the earlier site) was folded into `projects/`, with redirects from `/project/*` in `config.json`. Text carried over is marked "From the earlier version of this site". Two of those pages (Crowdcrafting, OpenTrials) have no `theme` yet, so they are notes, not catalog entries, until Rufus says what his role was.
- 2026-12-11: the screenshot gallery (`projects/catalog.html`, `catalog.css`) was removed and redirects to `/projects`. Its screenshots stay in `projects/catalog-assets/` and appear on project pages through `shot`. The gallery was built in the planning repo from `portfolio/catalog-data.json`; do not sync it here again.
