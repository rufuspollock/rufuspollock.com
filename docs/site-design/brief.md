# Site design brief: rufuspollock.com

Status: agreed by Rufus 2026-12-10 ("yes reading system look… move ahead"). Decisions are in the last section. Process: the `designing-look-and-feel` skill (brief, research, mood board, mockups, select, build, cycle).

## Goal

Replace the stock Flowershow look (`theme: lessflowery`, no `custom.css`) with a design of the site's own, so that rufuspollock.com reads as a long-term home for thinking and writing "of the quality of gwern.net or similar" (project note, 2025-05-12), and shows off what Flowershow can do: knowledge graph, backlinks, contents, search.

## Who it's for

In order of priority. Where two pull against each other, the higher one wins.

1. **Readers of an essay or paper**, arriving from a link or search. They need a page that is a pleasure to read at length, on a phone as much as a desktop.
2. **People looking Rufus up** (collaborators, funders, journalists, event hosts). They need to see who he is and what he has made within a screen or two.
3. **Garden wanderers and returning readers.** They need ways to move sideways (backlinks, graph, related notes, tags) and to see what is new (recent writing, RSS).
4. **Rufus.** New notes must look right with only `created:` in the frontmatter. No per-page hand styling for ordinary pages.
5. **Flowershow prospects.** The showcase comes from polish, not from how many features are on show. A feature appears only where it serves readers 1 to 3.

## Kinds of page and what each needs

| Kind | Examples | Needs |
|---|---|---|
| Home | `/` | Portal and garden in one. Who Rufus is, the areas of work, ways in to writing and projects, a sign of life (recent posts). Today it is a long prose page under a stock hero. |
| Essay or paper | La Dolce Vita essay (24 notes), Open source software and government (21 notes) | Reading System essay mode: sidenotes, chapter labels, drop caps, contents, reading progress. |
| Note | `Zak Stein.md`, most of the root | Calm prose, good type, backlinks visible, growth stage line (🌱 🌿 🌳), small graph of neighbours. |
| Bookmark, book, film | `Atomic Habits.md`, clippings | As a note, plus a clear mark of type and the source link. |
| Index and list | `/writings`, `/blog`, `/projects`, tag pages | Scannable lists with dates and type; a feed that looks edited, not dumped. |
| Project | `/projects/*`, `catalog.html` | Status, links, related notes. |
| Log and changelog | `/logs`, `/changelog` | Date as identity; dense and quiet. |
| TAO | `/tao` with its sidebar | Sidebar navigation must keep working. |
| About, Now, Contact | | Plain, personal, a good photograph. |
| Stub | a note of two lines | Must not look broken or empty: short pages need as much care as long ones. |
| Post | pages using `layout: post` | A separate page structure in Flowershow (`article.post-page`, `.post-header`); must be styled too. |
| 404 and search results | | In the design, not stock. |

Across all kinds, the design must cover what goes inside a page: portraits and other images, diagrams, the audio player, YouTube embeds, callouts, tables, code.

**Identity** is in scope: wordmark, favicon, and the social card shown when a link is shared (see `ux-patterns/seo-preview-images/`). Rewriting the home page's text is **not** in scope unless Rufus says so; restructuring it into a portal is.

## The feel (draft, for Rufus to correct)

**2026-12-12:** Rufus said the site does not have the feel yet. A second draft, written from his own words, is in `feel.md` and awaits his correction; the first draft below stands until he agrees the new one.

No feel has been written down for this site yet, and the skill puts it before any visual. A first attempt, built on the tension the home page itself names: rigorous inquiry and inner life, "inner and outer transformation".

- **Phrase:** "Clear mind, open heart." The exactness of a scholar's page with the stillness of a contemplative one.
- **Notes:** (1) Reading comes first: the page is paper, the type is the design. (2) Rigour and wonder together: an economist's footnotes beside a Zen notebook, neither apologising for the other. (3) Portal and garden: a clear front door, then paths that wander. (4) Built to last decades: nothing that will look dated in five years.
- **Not:** a stock Quartz or Obsidian Publish garden (the likeliest failure), a SaaS landing page, a default docs theme, a Substack clone, new-age pastel.

## What exists already

- **Reading System v0.1** in `~/src/rufuspollock/ux-patterns/reading-system/` (`reading.css`, `reading.js`, demo at https://claude.ai/artifact/L9JyqBYN941wu8ofFJGYAo). Grew from the Essay and Paper Pages research (58 teardowns in `ux-patterns/essay-pages/`) and the In Tech We Trust mockups.
- **Rufus's verdicts** (2026-10-26): Magazine and Academic have the most personality; keep the red "Chapter N" label above the title, red as accent, Magazine drop caps ("a little OTT, but liked"); never indented paragraphs; footnotes and numerals small and light.
- **Plan for applying it here:** `docs/plans/2026-10-27-reading-system.md` (bead "Apply Reading System styling", `rp-5og`), not started. Proposed there: Magazine adapted (Cormorant Garamond headings, Newsreader body, Instrument Sans labels, red `#c8281e`), in three tiers (every page by CSS, essays by opt-in script, flagship papers as standalone HTML). Its open questions were never answered.
- **Gap:** all of that is the article page, and the verdicts were given on an essay mockup. Nothing yet designs the home page, navigation, footer, index pages, or how graph and backlinks look. That is the new design work in this brief.

## What's fixed

- Flowershow stays as the publisher; Markdown in git stays as the source. Styling goes in `custom.css` (repo root, loads after the theme), fonts and site-wide scripts through `head` in `config.json` (premium), full-page layouts through `layout: plain`.
- The information architecture (root, `/logs`, `/projects`, `/changelog`) and filename rules in `docs/conventions.md` do not change.
- For **essay pages**, the Reading System decisions are settled and are not reopened: Magazine type, red accent, chapter labels, house rules. For the rest of the site they are the starting assumption, not a fixed point: a direction may keep them or argue for a change.
- Changes to Flowershow itself are allowed where the site needs them (Rufus controls it), but each is listed and agreed first, not assumed.
- URLs and redirects do not change.

## Flowershow features to bring in

From the Flowershow reference docs (config file, class reference), checked 2026-12-10:

| Feature | Switch | Design work |
|---|---|---|
| Backlinks | `showBacklinks` (on by default) | Style `.page-backlinks-*` as part of the end matter of every note. |
| Knowledge graph | No config key in the docs; the theme has `.graph-mini-panel` and `.graph-modal` hooks. Needs checking in the Flowershow app. | Where it sits (note pages, a garden page, the home page) and how it is coloured. |
| Contents | `showToc`, `toc.style`: `panel` or `rail` | Rail restyled to match the Reading System; hidden on essay pages where sidenotes take the margin. |
| Search | `enableSearch` (premium) | Placement in the nav. |
| Sidebar | `showSidebar`, `sidebar.paths` | Keep for `/tao`; decide for the rest. |
| Lists | `<List />` with list, grid, compact, people, magazine variants | Index pages and the home page's recent writing. |
| Dark mode | `theme.defaultMode`, `theme.showModeSwitch` | Dark values for the tokens, or switch off. |
| Also | `showBreadcrumbs`, `showReadingTime`, `showTags`, `enableRss`, `showComments` (giscus) | Decide each: on or off. |

## Stages

1. **Brief** (this file). Rufus reviews; a fresh subagent has critiqued it.
2. **Capability check** (an hour): on a test page, confirm how the graph is switched on and where it can sit, what `<List />` can show, whether a home page can be a portal without hand-written HTML, and what the `post` layout emits. Anything that needs a Flowershow change is listed.
3. **Mood board, small**, within hours of the brief being agreed: 4–6 references and 1–2 anti-references, the current site as "before". One page, pictures only, about half of them not websites (printed books, commonplace books, journals). Then Rufus's reaction, then widen where it points.
4. **Research of parts**, alongside the board and steered by the reaction: measured teardowns of home pages, navigation, index pages, and graph and backlinks. In `research/`, not on the board. Existing `ux-patterns` teardowns are a start, not the boundary.
5. **Directions named**, on their own page: 3–5 readings of the feel, shortlist of 2–3 with a recommendation.
6. **Specimens**: the 2–3 directions as cards side by side (wordmark, nav, headline, standfirst, swatches, type, one signature component). Each direction varies named axes: page ground, navigation, density, imagery, how graph and backlinks appear. Rufus picks or blends.
7. **Mark**: 4–6 wordmark and favicon options, and the social card.
8. **Full pages**, for the chosen direction only: home, a note with backlinks and graph, an index page, a stub, with real content. The essay page is already chosen (Reading System Magazine).
9. **Build**, each step shippable: (a) type and prose `custom.css` on every page, with dark mode decided in the same step; (b) nav, footer, backlinks, graph, lists; (c) home page; (d) essay mode on two pilot essays; (e) roll out.
10. **Cycle.** Problems found in use go back to the mood board or specimens.

Essay mode, 9(d), depends on nothing above and can start once the brief is agreed. Whether 9(a) also goes early is question 3.

## Done when

- **Pages checked**, each at 390 and 1440 wide, light and dark, with paired before and after screenshots in `screenshots/`: `/`, `/Zak+Stein` (note), the La Dolce Vita essay and `/open-source-software-and-government` (essays), `/writings` and `/blog` (index), one project page, `/logs`, `/changelog`, a tag page, `/tao`, `/projects/catalog.html`, a stub, a `layout: post` page, the 404.
- On each, the fonts, colours and spacing computed in the browser equal the tokens of the selected direction, and nothing from the stock theme shows through.
- Backlinks show on note pages; the graph is reachable wherever the selected design puts it.
- The two pilot essays have sidenotes, chapter labels and drop caps on desktop, and tap-to-open notes on a phone.
- A test note published with only `created:` in its frontmatter passes the same check with no extra work.
- Body text and links meet WCAG AA contrast in both modes; the site loads no more than three font families and eight font files.
- Wordmark, favicon and social card are live.
- Rufus has reviewed the live site and said yes; fixes to the Reading System are ported back to `ux-patterns`.

## Folder

- `brief.md`: this file.
- `moodboard/`: the board page, raw captures, and the full candidate list (kept, held, dropped).
- `mockups/`: directions, specimens, marks and full pages.
- `research/`: measured teardowns of parts (home, nav, index, graph and backlinks).
- `screenshots/`: before and after.

`docs/` is excluded from publishing (`contentExclude`), so none of this appears on the site. Tasks are in Beads under the epic named in `README.md`.

## Decisions (Rufus, 2026-12-10)

- **Starting design: the Reading System look.** "yes reading ssystem look… i think reading system is pretty good… (maybe not quite enough distinctiveness but already a lot better)." So it goes on the whole site now, not essays only; the mood board and directions that follow are about adding distinctiveness on top of it, not replacing it.
- **Feel:** the brief's feel is accepted ("i like your brief b4 you had of feel"). Working phrase "Clear mind, open heart"; the first draft's phrase was "A scholar's garden". Rufus did not say which wording; neither is reopened unless he does.
- **The earlier options** he remembered are the In Tech We Trust mockups: three styles (Academic, Magazine, Personal) on one essay. v1 https://claude.ai/artifact/TdyivbY61BVeSmkKSieeEH, v2 https://claude.ai/artifact/HSKsnGU9JmQJn1MedRrNrA, written up with his verdicts in `~/src/rufuspollock/ux-patterns/essay-pages/mockups/in-tech-we-trust/README.md`. The research board behind them: https://claude.ai/artifact/PVtWUxMDeaWh8bi15bBeW9.
- **Not the starting design:** the Research Flowershow theme (`~/src/life-itself/design/research-flowershow-theme/`, Inter, Claude-viewer look). Its `house.js` (footnote cards, contents rail) is working Flowershow code worth borrowing from.
- **Dark mode** (agent default, not yet confirmed): dark values are designed, as the October plan recommended.
- **Home page text** (agent default): restructure, do not rewrite.
