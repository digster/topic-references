# CLAUDE.md — Topic References

This repo is a **personal study-resources site**. The user gives a *topic*; you produce a page
that opens with a short description of that topic and then lists curated, real resources (books,
papers, articles, videos, courses, further reading) to study it further.

This file is the **contract** for adding and maintaining that content, and it stands on its own:
nothing outside this repo is needed to follow it. Two habits explain its shape. Where a rule has a
number in it, `tests/check_site.py` counts for you. Where a rule shows an example, copy the
example's shape exactly.

---

## Golden rules

1. **No build step, ever.** Plain HTML + one shared `styles.css` + a tiny inline `<script>` on the
   landing page. No frameworks, bundlers, npm, or JSON-fetch rendering. The site must work by
   double-clicking `index.html` (`file://`) and on GitHub Pages alike.
2. **Description first, and short.** Every topic page opens with a plain-language overview (what
   it is + why it matters) before any resources. On a phone the reader scrolls past it to reach
   the list, so it has a limit — see *Page anatomy*.
3. **Real, verified links only.** Search for and fetch every URL with whatever tools the session
   provides, combined with your own knowledge of canonical resources. **Open and verify every URL
   before including it** — title, author, edition, not just a `200`. Drop anything dead or
   uncertain: a short list of real links beats a long list of guesses. The one exception is a
   blocked link that earns a label — see *Unverified links* under *A resource row*.
4. **Paid is fine — quality is the only filter.** If a resource is one of the best ways to learn
   the topic, list it even though it costs money, say so in the note, and link a free equivalent
   alongside it when a real one exists. Never drop a seminal paper or a definitive book because it
   sits behind a paywall.
5. **Never pad, and choose.** Omit any section you can't fill with good links. A page is a
   selection, not a bibliography: at the size ceiling (*Page anatomy*), adding a row means cutting
   the weakest one.
6. **Free copies must be legitimate.** Link a single paper or essay hosted by its author, a
   university or a public archive. Never link a scan of an in-print book or chapter, or a copy
   marked for personal use only; link the publisher or journal record and state the cost.
7. **Write nothing that expires silently.** Date every status claim ("as of December 2026"), never
   leave a note-to-self in reader-facing text, and link annual reports at their evergreen address
   with the year in the source line.

---

## Which job is this?

| The user asks for… | Follow |
|---|---|
| a new topic | *Adding a topic*, all six steps |
| a refresh, or a page for a slug that already exists | *Refreshing a page* |
| work on a document in `feedback/` | *Acting on a feedback document* |
| an opinion or a plan, with no change to the site | *Advice only* |

**Slugs are permanent.** The site is static, so an old URL cannot redirect. Do not rename, split
or remove a page without the owner's decision; it is listed in `BACKLOG.md` when one is pending.

### Adding a topic

**1. Scope first.**
- Slug = kebab-case of the topic's name: `Graph Neural Networks` → `graph-neural-networks`. The
  page lives at `topics/<slug>.html`.
- Read the sibling pages the topic borders. Decide what this page owns and what stays with them,
  and say so in a clause of the description.
- **One home per resource.** A resource is a full row on one page only — the page whose subject it
  is. Elsewhere, mention it in a note or rely on the cross-link. A hinge work may be a row on two
  pages if each note says what that page takes from it.
- If the topic's name has materially different scopes, ask the user once before researching.

**2. Research and verify.**
- Prefer primary and authoritative sources. Aim for a spread of levels and formats.
- **A `200` is not verification.** Confirm the live page is the resource you mean. Recycled URLs,
  soft redirects to home pages and plausible-but-wrong IDs have all shipped before. `LEARNINGS.md`
  has the techniques for bot walls; if none of them works, follow *Unverified links* below.
- **Freshness.** Your own knowledge is older than today. For every row, search for what changed
  since: a newer **edition**, the current course **term**, a **rename**, a **shutdown**, a
  **death**, a change in legal or release **status**. For a product or a repo, read its page and
  README for a retirement notice, and search "<name> shut down": the link answers `200` long after
  the thing has closed.
- **Read the document, not its title.** Open a free copy past page one, and check who translated it.

**3. Write the page** by copying `templates/topic-template.html` to `topics/<slug>.html`, filling
every `{{PLACEHOLDER}}` and following *Page anatomy*. Remove the template's comments: topic pages
carry none — this file and the template are the documentation.

**4. Link it from the landing page** — one card, placed as *Landing page* describes.

**5. Verify** — everything in *Verification*.

**6. Housekeeping and the closing report** — *Housekeeping*.

### Refreshing a page
1. Run `uv run tests/check_site.py --online` and note every non-OK result for the page.
2. Work the freshness list (step 2 above) on every row, not only the flagged ones.
3. Bring the page up to this contract: `uv run tests/check_site.py --warnings <slug>` should list
   nothing when you finish.
4. Set `Last updated`, verify, do the housekeeping.

### Acting on a feedback document
Documents in `feedback/` are work lists with item IDs. Work by ID. Tick an item `[x]` when it is
done, or strike it through with a one-line reason. Verify every item marked `[Lead]` before acting
on it, and treat a named candidate resource as unverified until you have checked it yourself.
Leave items marked 👤 for the owner.

### Advice only
Answer the question. Change nothing on the site. Log the prompt and record the conclusion in the
memory file, so the next session does not re-derive it.

---

## Page anatomy

### Description and prerequisites
- **Description:** at most two short paragraphs, about 180 words in all (the checker warns above
  200 words or at a third paragraph). Paragraph one says what the topic is; paragraph two says why
  it matters and what the page covers. History, names and dates belong in the notes of the rows
  that carry them.
- **`Good to know first` box:** only if there are real prerequisites. It may link a sibling page —
  `<a href="deep-learning.html">the deep learning page</a>`, bare filename, same tab — provided
  that sibling also has a cross-link row at the end of the page.
- **Jump list:** right after the description, one link per section the page has, in page order.
  Each section's `<section>` carries a fixed `id`, and the link uses a fixed label: `books` Books ·
  `papers` Papers · `articles` Articles · `videos` Videos · `courses` Courses · `tools` Tools ·
  `further-reading` Further reading. Copy the template's `<nav class="jump-list">` and delete the
  links for the sections you deleted; the checker compares the two.

### Resource sections (keep this order; every section is optional)
| Section | Use for |
|---|---|
| 📚 Books | textbooks, definitive references |
| 📄 Papers & Primary References | papers, and documents that define or decide something |
| ✍️ Articles & Blog Posts | explainers, essays, deep-dive posts |
| 🎥 Videos & Talks | talks, lecture recordings, stand-alone video series |
| 🎓 Courses & Tutorials | structured courses, interactive books, guided tutorials |
| 🔧 Tools & Interactive | software, playgrounds, visualizers, dashboards, reference docs |
| 🔗 Further Reading / Going Deeper | whatever lies beyond the page's main arc |

**Where things go** — the cases that have gone three ways before:
- Reference documentation for something you *use* (a library, a toolchain, a dashboard) → Tools.
- A document that *defines or decides* something — a specification, standard, statute, ruling,
  regulator's guide, or a project's own maintained account of how it works → Papers & Primary
  References.
- A guided tutorial → Courses & Tutorials, even when it lives on a documentation site.
- A course gets **one row**. A row that links the course's own site (notes, assignments) goes in
  Courses, and its note links the recordings. A row that links only a lecture playlist goes in
  Videos. Never list one course in both.
- Further Reading is by purpose, not format: adjacent subfields, surveys, critiques, reference
  lists — whatever kind of thing they are.

Within a section, **order by learning path** (gentle intro → hands-on → primary source → deep
dives), not alphabetically. **Size:** about 15 rows in a section and 60 external rows on a page is
the ceiling (the checker warns above both). Only the owner raises a page's ceiling, and only where
the topic spans distinct sub-areas that each have their own canonical sources — not because good
resources exist. A raised ceiling is an entry in `CEILING_EXCEPTIONS` in `tests/check_site.py`,
with its reason and date; never add or widen one yourself, and `--report` shows how much of each
is used.

### A resource row
```html
<li class="resource-item">
  <a class="res-title" href="URL" target="_blank" rel="noopener">Title (2nd ed.)</a>
  <span class="res-source">— Author, Publisher (2024)</span>
  <span class="level" data-level="beginner|intermediate|advanced">Level</span>
  <p class="resource-note">Why this and not another. Paid.</p>
</li>
```
- **Every external link** — title links and links inside notes — is `target="_blank"
  rel="noopener"`.
- **Source line:** `— Author(s), Publisher or Venue (Year)`. The edition goes in the title; the
  translator goes in the source line when the work is translated. A talk is `— Speaker, Event
  (Year)`; a tool is `— Maker, what it is`. A paper keeps its full title, subtitle included.
- **Date every video and article.** A talk or a post is a snapshot, so its source line gives a year,
  or one word saying why there is none: `(maintained)` kept current · `(ongoing)` still being added
  to · `(annual)` · `(undated)` no date given, or none could be verified. An encyclopedia entry takes
  the year of its last revision: `(rev. 2024)`. The checker warns when both are missing. In other
  sections only living documentation may omit the year.
- **Level pill:** required on every external row except in Tools, where it is never used. Judge
  the level against this page's own prerequisites box: **Beginner** needs nothing beyond it;
  **Intermediate** assumes the page's beginner material; **Advanced** assumes working knowledge of
  the topic or graduate-level maths. A resource listed on two pages keeps one level unless the
  pages' prerequisites differ.
- **Note:** one or two sentences, about 35 words (the checker warns above 45). Say why this
  resource and not another — what it does better, who it suits. Do not summarise its findings; a
  figure belongs in a note only when it is the reason to read the thing. Give the reason, not the
  superlative: "the clearest" in every third note tells a reader nothing. Mark one starting point a
  page.
- **Access:** if reading it costs money, or a reader would expect it to, say so in the note's last
  sentence, in plain words. The usual forms: `Paid.` · `Free online; print is paid.` · `Paywalled;
  free copy: <link>.` · `Metered paywall.` · `Free with registration.` · `First module free; the
  rest is paid.` A sentence that says more is fine (`Paid; the code is free on GitHub.`). Never write
  `Free.` on a blog post or a preprint.
- **Note links:** a link inside a note is for a free copy, companion code or a direct successor —
  two at most. Verify it like any row.
- **Unverified links:** when a site refuses `curl`, the checker and `WebFetch` alike, keep the row
  only if it is really worth it: it does a job no other row on the page does, no address that can be
  verified would serve, and the work itself is confirmed elsewhere (Crossref, Open Library, the
  publisher's listing in a search index). End its source line with `(link could not be verified)`.
  Any other blocked link goes to `BACKLOG.md` for a browser check. Never label a dead link, and
  remove the label once someone has opened the page.

### Cross-linking to other topic pages
When a sibling page is a genuine next step, add it as a row at the **end of 🔗 Further Reading**,
after every external row. A cross-link row differs from an external row in four ways — get all
four right:

```html
<li class="resource-item">
  <a class="res-title" href="machine-learning.html">Machine Learning</a>
  <span class="res-source">— on this site</span>
  <p class="resource-note">One line on where this takes the reader next.</p>
</li>
```
1. Bare sibling filename — never `./slug.html` or `../topics/slug.html`.
2. **No** `target="_blank" rel="noopener"` — internal links open in the same tab.
3. No `level` pill.
4. `— on this site` verbatim as the source.

- **The test:** link only pages that are actually a next step for each other. A shared field is
  not enough.
- **Every cross-link is reciprocal.** Add the matching row on the sibling, with a note written
  from that page's point of view, not the same sentence reversed.
- **Order** the cross-link rows as the landing page orders their cards.
- **Record the decision.** Each edge you add, and each one you considered and rejected, gets one
  row in the edge tables in `ARCHITECTURE.md`.

### `Last updated`
The date the page's own resources were last added to, replaced or re-verified. Set it to today
(`YYYY-MM-DD`) when you create or refresh a page or change its rows. **Do not change it when your
only edit is a reciprocal cross-link row** — that edit is about the other page, and bumping the
date for it makes every page look freshly reviewed.

---

## Landing page

Add **one card** to `#topic-grid` in `index.html`:
```html
<a class="topic-card" href="topics/<slug>.html" data-tags="lowercase tags">
  <h3>Topic Title</h3>
  <p>One-line description.</p>
</a>
```
- The `<h3>` is the page's `<h1>`, word for word.
- **`data-tags`** feed the search filter. A tag is either another name for the topic (synonym,
  acronym, spelling variant) or the name of something a row on the page actually covers. Do not
  repeat words already in the card's title or description, and do not add a term the page has no
  resource for — a search that lands on a page with nothing on the subject is worse than no
  result. Keep it under about 80 words.
- **Placement.** Cards are grouped by **cluster**, not alphabetically; an HTML comment above each
  group names it, and those comments are the list of clusters. A page belongs with the pages it
  cross-links. Within a cluster, order by learning path. A topic with no cross-links goes in the
  standalone group at the end; a new area starts a new cluster with its own comment. Where one
  cluster's page is the next step from another's, keep the two cards adjacent.
- **No headings inside `#topic-grid`.** The grid flows in source order, so adjacency is the whole
  grouping mechanism; and the filter only toggles `.topic-card`, so a heading would be left
  stranded above hidden cards.
- **The filter script is generic and frozen.** It reads every `.topic-card`, so a new card needs
  no JavaScript change. Queries of three characters or fewer match the start of a word; longer
  ones match anywhere. Do not change it without the owner's say-so.

---

## Editorial standards
- **Leave out:** unofficial re-uploads, uploads whose owner you cannot identify, self-published
  titles of unknown standing, single-lecture slide decks, and quotes known only from press
  coverage.
- **Say whose interest a source serves** when it has one — a vendor, an investor, an advocate.
- **Carry the strongest critique.** Where a topic is contested, the best case against it belongs
  on the page.
- **Claims in notes come from the source itself** — its abstract, its own page — not from memory
  or from coverage of it. If you're unsure a claim is correct, verify it or leave it out. Quotation
  marks go only around words copied from the source.
- Tone: concise, neutral, helpful. British spelling in running prose; titles and names as
  published. Semantic headings and meaningful link text (never "click here").
- No external CSS, JavaScript or CDNs. Everything is self-contained.

---

## Verification

- **`uv run tests/check_site.py`** — run after every change; fast and offline. It must report no
  problems. Its docstring lists exactly what it enforces: page structure, link form, cross-link
  rows and reciprocity, landing cards.
- **House-style warnings.** The same run counts the rules that can be counted (description and
  note length, pills, dates, cross-link order, section and page size, tag count). Older pages still have
  some. A page you create or refresh must have none — list them with
  `uv run tests/check_site.py --warnings <slug>`.
- **`--report`** lists URLs and titles that are rows on more than one page, notes that lean on a
  superlative, and tag words a page never mentions. Read them for your page; they need judgement,
  so they are not warnings.
- **`--online`** fetches every external URL — run it when you add or refresh resources. `FAIL` is
  dead, `ERROR` could not connect, `WARN` redirected elsewhere or the live title no longer matches,
  `SKIP` is bot-walled (see *Unverified links*). A `WARN` is a prompt to look, not proof of a problem.
  `NOTICES` lists pages and READMEs that announce their own end or a new name: act on each one that
  the row's note does not already mention.
  Explain every non-OK result on the page you changed in the memory file. Report findings on
  *other* pages to the user and add them to `BACKLOG.md`; do not fix them unasked.
- **In a browser, at 1280px and 375px:** on the landing page, cards render, the count updates, an
  acronym and a distinctive query find the new card, and a nonsense query shows the no-matches
  line. On the topic page, the description is first, each jump-list chip lands on its section,
  pills are coloured, the back link works and nothing overflows sideways. The theme is
  deliberately fixed light — there is no dark mode to check. `LEARNINGS.md` says how to run a
  browser in a cloud session. Delete any screenshots.
- **What the checker cannot judge is yours:** whether a link is the right resource, whether a
  level is fair, whether a note says why, whether the page overlaps a sibling, whether the critics
  are there.
- If you change the checker, add a self-test and run `uv run tests/test_check_site.py`.

---

## Housekeeping

**At the start of a session** read `README.md`, `ARCHITECTURE.md`, `LEARNINGS.md`, `BACKLOG.md`
and the two most recent files in `memory/`.

**At the end**, each file gets one kind of thing:

| File | What goes in it |
|---|---|
| `PROMPT.md` | Date, a one-line title, and the user's prompt verbatim. Nothing else. |
| `memory/YYYY-MM-DD.md` | What changed; what was verified and how; what was dropped and why. About 150 lines a session at most. |
| `BACKLOG.md` | Every open item: owner decisions, browser checks, topic ideas, checker ideas. Add and tick them here — never copy open items into a memory file. |
| `LEARNINGS.md` | A pitfall that cost time and will recur, stated as a pattern with one example. |
| `ARCHITECTURE.md` | For a new topic: the cluster table and the edge tables, nothing else. Otherwise only when structure changes (template, stylesheet, checker, a new top-level file). No counts that the next topic would have to edit. |
| `README.md` | Only when usage or commands change. |

- **Commits.** In a local session, write a commit message for the user and do not commit. In a
  remote cloud session, commit and push to the session's branch, using the author identity of the
  repo's existing commits. Never list Claude as author or co-author.
- **Closing report.** Tell the user what was added or changed, what was dropped and why, what
  could not be verified from here, and what now needs their decision.
- **Reading load.** Every session reads the files above before it starts, so keep them lean:
  tables over prose in `ARCHITECTURE.md`, patterns over anecdotes in `LEARNINGS.md` (merge or
  prune before it passes about 250 lines), and this file under about 350.

---

## File map
```
index.html                      landing page (cards + search filter)
styles.css                      shared styles for all pages
topics/<slug>.html              one page per topic
templates/topic-template.html   skeleton to copy for new topics
tests/check_site.py             structure checks, house-style warnings, link health (uv run)
tests/test_check_site.py        self-tests for the checker
ARCHITECTURE.md                 why the site is built this way; cluster and edge tables
LEARNINGS.md                    link-verification pitfalls — read before researching resources
BACKLOG.md                      the one list of open items and pending owner decisions
feedback/                       dated reviews: work lists with item IDs
memory/                         dated summaries of each session's work
PROMPT.md                       log of the prompts that shaped the repo
README.md                       what the site is and how to preview, check and deploy it
```
