# Catalog of initiatives: brief

Status: agreed and built on branch `claude/projects-catalog-80aecd` (2026-12-11); decisions at the end. Part of the site design epic (`rp-8td`, task `rp-8td.8`). Process: the `designing-look-and-feel` skill. The look is settled (Reading System, see `brief.md`), so this brief covers content, structure and presentation only.

## Goal

Replace the thin `/projects` page (a bare list of ten links plus a link to a separate gallery) with one page that shows what Rufus has started and built over more than 20 years, so a visitor can see the range, find the one thing they came for, and understand how it hangs together.

Rufus (2026-12-11): "a proper catalog / overview of my initiatives / projects (you could pull some of this from ~/src/rufuspollock/planning). also are there cools [tools] to visualize or present..."

## Who reads it and what they want

In priority order; where two pull against each other, the higher wins.

1. **Someone looking Rufus up** (funder, collaborator, event host, journalist). Wants the big picture in one screen: the six things that matter (the `featured` entries, shown first, across themes), his role, and proof of scale and staying power. Reads the top, scans the rest.
2. **Someone who knows one project** (a CKAN user, a Life Itself resident, a Flowershow customer). Wants to find it fast, then see "what else did this person make?" and how their project connects to the others.
3. **A journalist or researcher checking facts.** Wants dates, role and a link for each item, stated plainly.
4. **Rufus and his agents.** One data file to edit; the page and the home page both come from it.

## What each entry carries

| Field | Why | Shown |
|---|---|---|
| Name | | always |
| One line | what it is, in plain words; no slogans | always |
| Role | founder, co-founder, creator, author, board member | always |
| Years | start, and end if finished | always |
| Status | active · independent (carries on without Rufus) · complete · archived | always, quietly |
| Link | the live site, and the note on this site where one exists | always |
| Theme | one of the home page's four areas | as grouping |
| Grew out of | the parent initiative (CKAN ← Open Knowledge Foundation); shown only where Rufus has confirmed the link | a quiet line on the entry |
| Tier | 1 major, 2 notable, 3 small or archival | sets size and order |
| Picture | a site screenshot | tier 1 only, and only where a current one exists |

Pictures: the old gallery leads with 18 screenshots. They suit recent products but there are none for the older work, some include cookie banners, and they date fast. Proposal: screenshots for a few featured items only; text carries the rest.

## Grouping

By the four areas already on the home page, in this order: tools for sensemaking; paradigm change and a second renaissance; information policy and open knowledge; systemic design and social innovation. Within a theme: tier, then start year. Each initiative sits in one theme.

## Scope

2004 to now. First draft of the data: 38 initiatives in `projects/initiatives.json` (10 major, 15 notable, 13 small or archival), six of them marked `featured`.

- **In:** organisations founded or co-founded, software and standards created, books and courses, campaigns and public roles, public sites.
- **Out:** private and household projects, internal Life Itself management, investments, ideas not yet public, anything in the planning repo not already public. No names of other people, except public credit where leaving it out would mislead (for example the author of a book a site is about). No money or health matters.
- **Existing `/projects` notes:** archival ones with public facts are entries (tier 3) linking to their note; the rest (working notes, plans) stay as notes and are listed plainly at the foot of the page.
- **Not this page's job:** what Rufus did when, year by year (the timeline/changelog page). The catalog is about the initiatives themselves; both pages read the same data file.

## What is fixed

- Site style: Reading System (`custom.css`): Cormorant Garamond, Newsreader, Instrument Sans, red `#c8281e`.
- The page lives at `/projects` (`projects/index.md`), inside the normal site navigation.
- Data in one file in this repo: `projects/initiatives.json`. A small script (`scripts/build-projects.mjs`) writes the page's HTML from it, so the page works without JavaScript and is readable by search engines. This repo becomes the source of truth; the planning repo's `catalog-data.json` (18 items, five fields) is retired with a pointer.
- The old gallery `/projects/catalog.html` either redirects to `/projects` or stays as an unlinked archive (decision below).

## Open questions for Rufus

1. **Years and roles.** 23 entries carry my estimate of a year, role or lineage (marked `check: true`). They need his eye before publishing.
2. **What is missing or should go.** Candidates left out for lack of public facts: Open Data Handbook, Global Open Data Index, Open Economics, Open Knowledge Festival, fellowships (Shuttleworth, Ashoka), Datapressr, 2RCon, Seeds of Renaissance publications, Wiser Societies (the next book).
3. **Presentation**: see the options page; recommendation there.
4. **Old gallery**: redirect it to `/projects` (recommended) or keep it.

## Done-check

- `/projects` shows every initiative in the data file with name, line, role, years, status and link, grouped by theme.
- A visitor can tell within one screen what the major initiatives are and that the work spans 2004 to now.
- Reads well at 390 and 1440 wide; screenshots saved in `docs/site-design/screenshots/`.
- No entry states a fact Rufus has not confirmed.
- The home page can show a slice (tier 1) from the same file.
- `docs/catalog.md` documents how to update.

## Decisions (Rufus, 2026-12-11)

- **Presentation:** option A (six featured, then everything by theme) "with expansion to B": a six-line timeline that opens to all initiatives. "C i don't like but i do like the genealogical aspect".
- **Timeline bars** are coloured by theme "so you can see my focus". Where he is no longer involved the bar should "become lighter color and then even dashed so org exists but i am not involved" (Open Knowledge Foundation is the case in point).
- **Long view consolidated here** ("yes consolidate"): one data file and one long-view chart, owned by the catalog; the timeline page keeps now, recent and this year and embeds the chart.
- **Not settled, to keep experimenting:** he prefers "the classic rectangular timeline compared to landing page" but likes the genealogy and "being able to see a lot"; in the long run the home page and this page should be consistent, the home page perhaps a simplified version of the same visualisation. Tracked in Beads under `rp-8td.8`.
- **Still open:** the data check (years, roles, lineage), pictures, the old gallery, and what a fuller catalog entry should carry ("we may want more of a catalog").
