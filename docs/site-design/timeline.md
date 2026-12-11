# Timeline brief: what Rufus is doing and has done

Status: **built on branch `claude/timeline-4b65f8`, 2026-12-11, awaiting Rufus's review; not published.** Rufus decided ("yes consolidate", relayed by the catalog session): the long-view chart and its data belong to the projects catalog (`projects/initiatives.json`, `scripts/build-projects.mjs`); this page keeps Now, Recent weeks and the year, and embeds the chart between `<!-- longview:start -->` and `<!-- longview:end -->` in `timeline.md`. So the sections below on a separate long-view data file and on choosing a presentation are superseded; the draft entries that are not initiatives went to the catalog session as `timeline-long-view-entries.json`. As built: `timeline.md` (`layout: plain`), `data/timeline.json` (now and year lines, hand-edited), `scripts/build-timeline.mjs` (reads the data file and `changelog/*.md`), TIMELINE section in `custom.css`, preview with `docs/site-design/timeline/preview.mjs`, screenshots `screenshots/timeline-*.jpg`. Review page with references and three sketches: see "Review page" at the end. Task: Beads `rp-8td.6`. Process: the `designing-look-and-feel` skill. Parent brief: [brief.md](brief.md).

Rufus's words (2026-12-11): "a better timeline / changelog of what i am up to and doing especially given my development of proper changelog recently but also zooming out looking at the last 10-25y".

## Goal

One place on rufuspollock.com that answers "what is Rufus up to, and what has he done?" at two zoom levels: the last few weeks, and the last 25 years. The two should read as one thing seen at different magnifications, not two unrelated pages.

## Who it's for

In order. Where two pull against each other, the higher one wins.

1. **People looking Rufus up** (collaborators, funders, journalists, event hosts). They want the arc in under a minute: the phases, the organisations, the book, what he does now. Today that is buried in the prose of `/about`.
2. **Returning readers and friends.** They want "what's new since I last looked": this week, this month.
3. **Rufus.** One file to edit for the long view; the recent view fed by the changelog he already keeps, with no second place to update.
4. **Landing page and project catalog** (sibling work). They need something to link to for "when": the landing page links here for the arc, and each timeline entry links to its catalog or project page for "what", so descriptions live in one place.

## What each zoom level must show

| Zoom | Span | Grain | Must show | Source |
|---|---|---|---|---|
| Now | today | a handful of lines | The 4–6 things in focus | `now.md` (stale: last updated Feb 2026) |
| Recent | last 6–8 weeks | one line per project per week | What shipped, by week, newest first; link to the full digest | `changelog/YYYY-MM-DD.md` |
| This year | 2026 | one line per month or quarter | The few things worth remembering from the year | hand-picked from the digests, in the timeline data file |
| Long view | c.2000 to now | one line per entry, grouped by era | Phases, roles, organisations, projects, books, key writing, fellowships; overlaps visible | the timeline data file |

Each long-view entry has: start year (end year if it ended), a title of a few words, a kind (role, organisation, project, book, writing, fellowship, education), an optional link (to the catalog or project page first, else the outside site), and an optional era.

## Where it lives (recommendation)

- **A new page, `/timeline`**, holding all four zooms in one scroll.
- **Order:** a compact map of the eras first (the first audience wants the arc without scrolling past weeks of changelog), then now and the latest five weeks, then the long view in full.
- **`/changelog` stays** as the full weekly detail. The timeline's recent section shows the latest weeks in short and links there.
- **`/now` stays** as the short prose snapshot and gains a link to `/timeline`. Later it could be folded into the top of the timeline; not in this build.
- **`/about`** keeps the bio and links to `/timeline` for the arc. The long paragraphs of dated history there can be cut once the timeline exists (a later edit, Rufus's call).
- The site's information architecture is unchanged: `/timeline` is one root page, not a new bucket.

## The data

- **One file: `data/timeline.yml`** (YAML, so it is easy to edit by hand). Eras at the top, then entries.
- **Rendering:** a small script (`scripts/build-timeline.mjs`) turns the file into the HTML inside `timeline.md`, so the page works without JavaScript and search engines see it. Whoever edits the data runs the script (an agent, usually). Alternative if the build step annoys: a page script that reads the file in the browser.
- **No second place to keep up:** the now lines and the hand-picked "this year" lines live in the same data file, and the `changelog-rollup` skill runs the build script after writing each weekly digest, so the recent section never goes stale on its own.
- **Project pages already carry `start:` and `end:`** in 14 of 27 cases. The build script can warn when the data file and a project page disagree; it does not merge them (one source for the timeline).

## Finding: the recent feed has a gap

- The public weekly digest has 4 weeks: 31 Aug, 7 Sep, 14 Sep, 16 Nov. Eleven weeks since 31 Aug have none.
- The raw material exists: about 230 per-project changelog entries dated September to December 2026 across roughly 30 repos (largest: CRM 44, Life Itself planning 31, Seeds of Renaissance website 22, design 14, skills 10).
- So the recent zoom can be full, but only after a backfill with the `changelog-rollup` skill. Some repos are private or internal (family, CRM, ops), so each digest needs a pass for what is public. Proposed as its own task, after this brief is agreed.
- `now.md` is ten months old. A refresh from the current planning focus is a five-minute job once Rufus says what is in focus.

## Long-view entries (draft, for Rufus to correct)

Confidence: **sure** (a dated source in this repo), **likely** (one outside source), **check** (sources disagree or memory only). Full source notes: the fact file in the session notes folder (`timeline-long-view-facts.md`).

### Eras

| Years | Era | One line |
|---|---|---|
| to 2004 | Cambridge, mathematics | Maths at Cambridge; first websites; early activism on trade and software patents. |
| 2004–2010 | Economist and Open Knowledge founder | Founds Open Knowledge Foundation; PhD and fellowship in economics; research on copyright and public information. |
| 2010–2015 | Open data goes global | CKAN, OpenSpending, School of Data; government transparency; Shuttleworth and Ashoka fellowships. |
| 2015–2019 | Datopian and The Open Revolution | Hands over Open Knowledge; builds Datopian and DataHub; publishes the book. |
| 2016–now | Life Itself | The turn to wiser, weller ways of living: hubs, research, Second Renaissance. |
| 2023–now | Building with AI | Flowershow, DataHub rebuilt, AI-assisted writing and tooling; "Wiser Societies" in progress. |

Era names and boundaries are my reading; the last two overlap on purpose. Weak points: Datopian carries on past 2019, and 2019 to 2023 sits under Life Itself alone.

### Entries

| Years | Entry | Kind | Confidence |
|---|---|---|---|
| c.1999 | First personal website; pages on the WTO | project | likely |
| to 2004 | Mathematics at Cambridge (double first) | education | sure (end year: check) |
| 2003–2007 | Policy adviser, Creative Commons UK | role | sure |
| 2003–2005 | Campaign against the EU software patents directive | project | likely |
| 2004 | Founds Open Knowledge Foundation | organisation | sure |
| 2004–2008 | Masters, then PhD in Economics, Cambridge | education | sure |
| 2004–2006 | Director, FFII UK | role | check (Wikipedia says 2005–06) |
| 2005–2008 | Co-founds Open Rights Group; on the board to 2008 | organisation | sure |
| 2005 | The Open Definition | project | likely |
| 2005–2010 | Campaign against copyright term extension for sound recordings | project | sure (project page) |
| 2006 | *The Value of the Public Domain* (IPPR) | writing | sure |
| 2006? | CKAN, first versions | project | check (2005, 2006 or 2007) |
| 2007–2010 | Mead Fellow in Economics, Emmanuel College, Cambridge | fellowship | sure |
| 2007–2009 | *Forever Minus a Day?* papers on optimal copyright term | writing | sure |
| 2007–2012 | Weaving History, Microfacts, TimeMapper | project | sure (project page) |
| 2007? | Where Does My Money Go? | project | check |
| 2008 | PhD awarded | education | sure |
| 2008 | Trading Funds report on public sector information, for the UK government | writing | sure |
| 2010 | UK Government Public Sector Transparency Board | role | sure (end year: check) |
| 2010 | Study of the EU public domain, for the European Commission | writing | sure |
| 2010–2013 | Shuttleworth Fellow | fellowship | sure (end year: check) |
| 2011 | YourTopia | project | sure |
| 2011? | OpenSpending | project | check |
| 2012 | Ashoka Fellow | fellowship | likely |
| 2012? | School of Data; first Open Knowledge Festival, Helsinki | project | check |
| 2013 | Open Knowledge Labs; Frictionless Data and Data Packages | project | likely |
| 2015 | Hands over leadership of Open Knowledge | role | likely (month, and the President role: check) |
| 2014 or 2015 | Founds Datopian (first called Viderum; renamed 2019) | organisation | check |
| 2015 or 2016 | Co-founds Life Itself | organisation | check (project page says 2015, Wikipedia 2016) |
| 2016 | Reports that Matter | project | sure (project page) |
| 2016 | *Why Open Source Software Matters for Government* | writing | sure |
| 2017 | DataHub relaunched | project | likely |
| 2018 | *The Open Revolution* published | book | sure |
| ? | Life Itself hubs (Berlin, Bergerac) | project | check: no dates found |
| ? | Flowershow | project | check: no dates found |
| 2024 | Second Renaissance | project | likely |
| 2025 | Over the Mountains | project | sure |
| 2025–2026 | DataHub rebuilt; DataHub Commons | project | likely |
| 2026 | Collective Action course; Sutras; Reason Commons | project | sure (changelog) |
| in progress | *Wiser Societies* (book) | book | sure |

### Questions for Rufus

1. **Datopian:** founded 2014 or 2015? Show the Viderum name?
2. **Life Itself:** 2015 or 2016?
3. **Open Knowledge:** what year did you stop leading it, and are you still President? When did CKAN, Where Does My Money Go?, OpenSpending and School of Data start?
4. **Flowershow and the Life Itself hubs:** start years?
5. **Personal thread:** do you want non-work entries (Zen practice, the move to France, places lived)? None are in the draft; private sources were not used for them.
6. **Missing:** which things that matter to you are not here?

## Ways to present it

Three options, sketched with the draft entries on the review page. They differ in what the long view looks like; all three put now and recent first.

| | A. Ledger | B. Bands | C. Zoom |
|---|---|---|---|
| Idea | Year in the margin, one line per entry, era headings. | A chart: one bar per role, organisation and project across 2000–2026. | One column on a stretching time scale: weeks, then months, then years, then eras. |
| After | Stephen Wolfram's timeline; gwern.net's changelog | Joseph Priestley's *Chart of Biography* (1765) | Buster Benson's Life in Weeks (the grain, not the grid) |
| Best at | Reading and scanning; phones; links | Showing overlap and how long things lasted | Joining recent and long view into one experience |
| Weak at | Overlap is invisible | Phones; needs care to stay legible | The middle (2019–2025) is thin unless filled by hand |

A and C are close: C is A's list turned newest-first and run on from the changelog. So the real choices are list or chart, and which end comes first.

**Recommendation: a blend.** At the very top a small B chart of only the eras and organisations (about eight bars) as the map and the way to jump; then now and the latest five weeks; then A's ledger, newest era first. On a phone the chart becomes a plain list of eras.

Guessed for the sketches only, not facts: Flowershow from 2022, maths from 2000, OpenSpending to 2015, Transparency Board to 2012. All carry a red ? on the page.

## Overlap with the projects catalog (open, Rufus to decide)

Noted 2026-12-11 from the catalog session (branch `claude/projects-catalog-80aecd`, brief `docs/site-design/catalog.md`). Its `/projects` page has a bar timeline of initiative spans from 2004, which is this brief's long view, and its `projects/initiatives.json` (38 initiatives with start, end, theme, lead and involvement end) would duplicate the years in `data/timeline.yml`.

Rufus's feedback there, his words: prefers "the classic rectangular timeline compared to landing page"; likes "the genealogical aspect" and "being able to see a lot"; wants bars coloured by theme "so you can see my focus"; where he is no longer involved the bar should "become lighter color and then even dashed so org exists but i am not involved"; home page and that page "consistent in design".

What that means here, if he agrees to the catalog session's proposed split:

- **One data file for initiative spans:** `projects/initiatives.json`. `data/timeline.yml` keeps only what is not an initiative: roles, fellowships, education, books, writing, plus the now and this-year lines.
- **One long-view chart, built once**, used on `/projects`, `/timeline` and (simplified) the home page. His feedback points to Bands (option B) as that chart, coloured by theme, fading and dashed after he steps back.
- **This page owns** Now, Recent and This year, and lays the non-initiative entries alongside the shared chart.
- He is also considering merging the two sessions.

## What's fixed

- Reading System look: Cormorant Garamond, Newsreader, Instrument Sans, red `#c8281e`; new rules go in a marked section of `custom.css`.
- No captions or credits under images by default (design principles).
- No timeline library (TimelineJS and the like): plain HTML and CSS, an inline SVG at most.
- Private planning material is not published. Only clearly public facts.

## Done-check

- `/timeline` exists on this branch with all four zooms, from `data/timeline.yml`.
- Every entry marked "check" above is either confirmed by Rufus or left out.
- Checked at 390 and 1440 wide, with screenshots in `docs/site-design/screenshots/`.
- `/now`, `/about` and `/changelog` link to it.
- Rufus has seen it. Not merged or published without his yes.

## Review page

Private artifact with the references and the three sketches: https://claude.ai/artifact/BnGDLQAZiKajsfRAUsCTZX
