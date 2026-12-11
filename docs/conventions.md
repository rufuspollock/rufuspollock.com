---
title: Site Conventions
created: 2026-08-30
---

# Site Conventions

Single source of truth for how this site's content is structured. Repo-only —
excluded from publishing via `contentExclude` in `config.json`. The reader-facing
narrative and rationale live in `info-architecture-for-this-site.md` (published).

`AGENTS.md` is the 30-second version for agents; this file is the full reference.

## Structure

Three buckets. Everything else is a mistake waiting to be collapsed.

```
/            ← everything: notes, essays, concepts, ideas, books, films
/logs        ← daily log only; the date IS the identity (logs/2026-05-10.md)
/projects    ← discrete scoped work with its own lifecycle
```

New content → root. No decision required.

**Exception: large topics.** A topic with many sub-files (e.g. `wto/`) may have
its own folder for overflow storage, but the root entry (`wto.md`) still exists
and is the primary page. Folder = size management, not taxonomy.

**Exception: `/changelog`.** A second date-identity folder, added 2026-09-18 —
weekly project-activity digests (`changelog/YYYY-MM-DD.md`, Monday-dated,
listed at `/changelog`), genuinely distinct from `/logs`' personal daily
journal (different content, different register — not a taxonomy split like
the dead `blog/`/`post/`/`ref/` folders). Mirrors the source planning repo's
own `changelog/` convention. A deliberate fourth bucket, confirmed by Rufus,
not drift.

Do not create new type-based folders (`blog/`, `notes/`, `ref/`, `post/`,
`works/`, `nonfiction/`, …). Those five names were the same concept; they are dead.

## Filenames

Natural language, Wikipedia-style sentence case. Capitalize the first word and
proper nouns; other words lowercase.

```
Anna Karenina.md          not  anna-karenina.md
Superintelligence.md
Economics.md
Wise society.md
```

- No type suffix — type is a tag.
- No date in filename — goes in `created:` frontmatter. Exception: daily logs.
- No author/year suffix — goes in frontmatter.
- Disambiguation only when genuinely needed: `Anna Karenina (1997 film).md`.
- Existing kebab-case files: leave as-is, not worth migrating.
- URLs: Flowershow slugifies (`/Anna+Karenina`) and rewrites `[[wikilinks]]`
  automatically.

## Frontmatter

Minimum at capture time:

```yaml
---
created: YYYY-MM-DD
---
```

Add `tags` when known. For books/films/articles, `title:` carries the full
display title:

```yaml
# Superintelligence.md
title: "Superintelligence by Nick Bostrom (2014)"
tags: [book]
```

Nothing else is required at capture time. Don't block capture on metadata.

For published posts, add `date: YYYY-MM-DD` for the publication date. Flowershow
shows `date` in the page header; `created` alone does not display a date. Keep
`created` for when the piece was first written; the two dates can differ.

For a clean URL independent of the filename, set `permalink: /what-is-valueception`
(for example). Flowershow redirects the original filename URL to the permalink
permanently, preserving existing links and wiki links.

## Type tags

```yaml
tags: [post]        finished, polished — appears on the blog feed
tags: [stub]        fragment or WIP
tags: [bookmark]    link / clipping from elsewhere
tags: [book]        book entry
tags: [film]        film entry
tags: [article]     paper or essay by someone else
tags: [essay]       an original argued piece (mine), long or short
```

Tags compose: `[book, stub]` for a book note in progress, `[essay, draft]` for a
half-written essay.

## Growth stage (essays)

Essays carry a growth stage, recorded **only as a tag**. Scoped to essays for now — books, films, and bookmarks have
their own lifecycle and don't use this ladder.

| Tag     | Meaning                                        |
|---------|-----------------------------------------------|
| `stub`  | captured, not yet written up                   |
| `draft` | first pass; argument roughed in, gaps flagged  |
| `post`  | finished and polished; on the blog feed        |

**No status line in the body** (Rufus, 2026-12-10). Do not open an essay with `🌿 **Draft** — …` or similar: it is not what a reader wants to read first. An essay opens with a clear lede (a concrete, striking fact or claim), then a nut graf (what the piece argues and why it matters). Older essays may still carry an emoji status line; remove it when you next edit them.

## Content conventions

- Markdown with YAML frontmatter.
- Wiki-style links: `[[Anna Karenina]]`.
- YouTube embeds: `![[https://www.youtube.com/watch?v=VIDEO_ID]]`.
- **No audio or video files in this repo** (Rufus, 2026-12-06: the repo will run out of space). Host media outside git and link or embed it. `media/trump-neo-fascism-crisis-of-modernity.mp3` is a stopgap until an external media host exists.
- Do not use legacy embed formats: `{{< youtube … >}}`, `[embed]…[/embed]`, raw
  `<iframe>` or `<object>`.

## Images

- Store locally in `images/<page-slug>/` (kebab-case folder and filename), not
  hotlinked. Convert to `.webp`, sized for display at 2× (e.g. 640px wide for a
  320px slot): `cwebp -q 80 -resize 640 0 in.jpg -o out.webp`.
- Portraits are tall: use `<img src="images/…" alt="…" width="320" />`, not
  `![]()`, so they don't fill the screen.
- Caption in one italic line directly below, saying what the image shows: subject, artist or photographer, date, and where it hangs if that matters. No licence and no Commons link in the caption (Rufus, 2026-12-06):
  `*The St Bartholomew's Day Massacre, Paris, 24 August 1572. Painting: François Dubois (c. 1572–84), Musée cantonal des Beaux-Arts, Lausanne.*`
- Public domain and CC0 images need no credit line. If a licence requires attribution (CC BY, CC BY-SA, OGL), put one italic credits line at the end of the page, not in the caption.
- Finding a portrait of a person: take the Wikipedia infobox image, then read
  its Commons file page for licence and author. Prefer free licences; fair use
  is acceptable for a commentary note.

## Person notes

A note about a person (thinker, author, researcher) lives at root as
`<Full Name>.md`. Model on `Christopher Alexander.md` and `Michael Levin.md`:
status line, optional portrait, one-paragraph who/why, why I care, then
sections. Pick the depth first (quick stub by default, or researched stub) —
see the `research-note` skill in
[life-itself/skills](https://github.com/life-itself/skills/tree/main/skills/research-note).

## Publishing

- GitHub-connected: Flowershow rebuilds on push to `main`.
- `config.json` holds site config. Never guess keys — fetch the schema:
  `https://flowershow.app/docs/reference/config-file.md`.
- `contentExclude: string[]` — paths not published and not reachable by URL
  (`/docs` is excluded).
- `contentHide: string[]` — published but hidden from nav and search.
- `redirects` — old URL → new URL, one entry per moved page.
- When a `post` ships, log it in the promotion inbox in the content repo
  (`life-itself/content`, `promotion-inbox.md`) so it can be promoted
  elsewhere: link, hook, suggested channels.

## Projects

Every project or initiative is one page in `projects/`, and its frontmatter is the data: `title`, `description`, `theme`, `role`, `start`, `end`, `status`, `homepage`, `from`, `tier`. A page with a `theme` is in the `/projects` catalog; the catalog page, the timeline chart and the home page chart are generated from these fields with `node scripts/build-projects.mjs`. Full schema, template and lifecycle: `docs/catalog.md`.

## Related

- `info-architecture-for-this-site.md` — published rationale + key decisions.
- `AGENTS.md` — short agent-facing version.
- `kmojis.md` — published guide to knowledge-work / task emojis (distinct from
  the old growth-stage emojis).
- `docs/plans/` — dated design and migration docs.
- `research-note` skill (life-itself/skills) — workflow for notes about a
  person or field, quick stub to researched note.

## Site style and essay mode

The look is the Reading System (Magazine) in `custom.css`; brief and decisions in `docs/site-design/brief.md`. Every page gets it with no frontmatter.

Long essays and papers (many footnotes, real sections) can switch on **essay mode**: footnotes become margin notes (tap to open on phones), drop caps after section headings, a reading progress line. Add to the frontmatter:

```yaml
scripts: /js/reading.js
```

For a red "Chapter N" label above each `##`, only when the `##`s really are chapters:

```yaml
scripts:
  - /js/reading-chapters.js
  - /js/reading.js
```

