# Review of `CLAUDE.md` — 2026-12-15

Feedback on the project's `CLAUDE.md` — the contract every session follows when it adds or
maintains a topic. **`CLAUDE.md` was not changed by this review.** Companion to
`feedback/2026-12-15-editorial-review.md` (the review of the topic pages), which supplies much of
the evidence; its item IDs (`SITE-01`, `FIX-02`, `D-1` …) are cited where they apply.

- **Reviewed:** `CLAUDE.md` as last changed on 2026-09-27 (commit `b8c39ba`), 179 lines. Line
  numbers below refer to that version.
- **Method:** the file was read against what the repo actually does — all 21 pages, the template,
  `tests/check_site.py`, `ARCHITECTURE.md`, `LEARNINGS.md`, `PROMPT.md` and the 14 memory files —
  and each rule was tested where a test was possible.

---

## Outcome — applied 2026-12-15

**All 32 items are done**, on the reviewer's recommendations for the eight decisions that were the
owner's to make (they are listed in `BACKLOG.md` so each can be reversed). `CD-9`, a line about
the reader, is the one thing left: only the owner can write it.

What changed: `CLAUDE.md` (rewritten), `templates/topic-template.html`, `tests/check_site.py` and
its self-tests, `index.html` (the search filter only), `ARCHITECTURE.md`, `README.md`,
`LEARNINGS.md`, and a new `BACKLOG.md`. **No topic page was edited.**

Where the result differs from what this document proposed:

| Item | Proposed | Done instead, and why |
|---|---|---|
| `CM-03` | Pills on everything except Tools, link directories and cross-links | No exception for link directories. A checker cannot tell a directory from a paper, and an exception it cannot see is how the pill rule drifted in the first place |
| `CM-04` | `Last updated` = last reviewed; no bump for a cross-link row or a moved URL | Bumped when the page's own rows are added to, replaced or re-verified; never for a reciprocal cross-link row. The label says "updated", and a corrected URL is an update |
| `CM-05` | Tags under 60 words; every query matches the start of a word | Ceiling of 80 words — at 60, 17 of 21 cards failed on day one. Only queries of three characters or fewer match word starts; longer ones stay substring matches, or `chain` would no longer find "blockchain" |
| `CM-09` | A course gets one row, in Courses | One row — in Courses if the row links the course's own site, in Videos if it links only a lecture playlist; never both. The first wording would have moved more than a dozen lecture playlists out of Videos |
| `CM-10` | End the note with an access phrase | Same, but `Free.` is written only where a reader would expect to pay, so it does not appear on every preprint |
| `CM-13` | About 12 rows a section and 45 a page; in-page navigation | 15 and 60. At 45, ten pages failed on day one — the same mistake as the old "2–4 sentences". Navigation is a site change and stays with the owner (`BACKLOG.md`) |
| `CM-26`, `CM-27` | A leaner `ARCHITECTURE.md` and a lighter reading load | A new topic now adds table rows instead of a paragraph and edits no counts. But the file is **longer** (about 2,950 → 3,370 words) because it gained the search rule and the checker's design, and `CLAUDE.md` went from 179 to about 320 lines. Session-start reading went up, not down |
| `CM-30` | Eleven structural checks | Twelve: a sibling linked from a prerequisites box must also have a cross-link row |
| `CM-31` | Warnings for six drifted rules | Five are warnings, plus section and page size. Duplicate URLs across pages and tag coverage are a `--report` instead: both need a reader's judgement and could never reach zero |

Added without being asked for here: "British spelling in running prose", which is what 18 of the
21 pages already do (editorial review, `SITE-12`).

**State of the site against the new contract:** 0 problems; 158 house-style warnings (81 pills,
43 notes, 8 descriptions, 16 cross-link orders, 3 oversized sections, 7 cards with too many tags).
Working those down is the editorial review's job, not this document's.

**Still untested:** whether the new wording steers a session well. The next new topic is the
test; expect to adjust.

---

## How to use this document

1. Every item has an ID and a checkbox. Line references look like `CLAUDE.md:86`.
2. Items marked 👤 need the owner's decision first; they are collected in Part G. Four of them are
   the same decisions the editorial review raised (`D-1` to `D-4`).
3. **Draft wording** blocks are proposals to adapt, not text to paste. They are written to show
   the size and tone a rule should have; check each against the decision it depends on.
4. Priorities: `P1` the rule is contradicted by the site or misleads a session · `P2` a gap that
   has already cost consistency · `P3` wording, upkeep and tidiness.
5. Changing `CLAUDE.md` is a contract change. Do it in one commit, update the template and
   `ARCHITECTURE.md` in the same commit where a rule touches them, and run both checker commands.

---

## Verdict

The file works where it is **specific, shows the exact shape, and is checked**; it has drifted
where it **gives a number with no mechanism, or leaves a choice open**.

Eighteen structural rules that `check_site.py` does *not* enforce were tested by hand on all 21
pages: section names and order, description first, no leftover placeholders or template comments,
favicon, meta description, footer, `<title>` pattern, a source and a note on every row,
cross-links last in Further Reading, no scripts or external assets on topic pages, card title
matching the page title, lower-case tags. **Zero violations.** The cross-link format, with its
four numbered differences and an example, has held through 110 rows.

What drifted is everything stated as an adjective or a bare number:

| Rule | `CLAUDE.md` says | The site does |
|---|---|---|
| Description | "2–4 sentences" (`:17`, `:57`) | 4–16 sentences, 136–370 words; one page of 21 is within the limit |
| Notes | "one line each" (`:83`, `:150`) | medians of 22 to 42 words by page; 43 notes over 45 words |
| Level pill | "optional per row but encouraged" (`:86`) | mandatory in practice in five sections (665 of 665 rows), three conventions in the other two |
| Search tags | "related terms a user might type" (`:133`) | 36 to 113 words per card; 14 cards carry tags the page has nothing on |
| `Last updated` | "today's date" / "bump" on a reciprocal link (`:61`, `:107`) | 10 of the 11 pages dated 7 December were not reviewed that day |

The second weakness is scope. The file describes one job — "when the user gives a topic" — and
the two most recent sessions were a link refresh and an editorial review. Rules those sessions
needed exist only in memory files, where the next session may not read them.

---

## Start here

| # | Item | Why first |
|---|---|---|
| 1 | `CM-01`, `CM-02` 👤 | Length limits no page meets; every new page copies the longest recent one |
| 2 | `CM-03` 👤 | Pills: one rule instead of three conventions, plus a definition of the levels |
| 3 | `CM-08` | No rule on overlap between pages; the rule later sessions followed is only in a memory file |
| 4 | `CM-12` | No freshness rules; twelve stale or wrong statements reached live pages |
| 5 | `CM-07` | Only one workflow; refreshes and reviews are improvised |
| 6 | `CM-05` 👤 | The tag rule and the frozen search script work against each other |
| 7 | `CM-23` | Housekeeping depends on a file that is not in the repo |
| 8 | `CM-30` | Eleven rules could be machine-checked today at no cost |

---

## Part A — Rules the site no longer follows

- [x] **CM-01 · P1 · 👤 · Description length (`CLAUDE.md:17–18`, `:57`).**
  "2–4 sentences" appears twice and the template encodes it as two paragraphs of "one or two
  sentences". Actual descriptions run to 370 words; on a phone the first resource appears up to
  3.4 screens down (`SITE-03`). The limit is ignored because it has no check, and because each
  session models its page on the previous one — so length only ever ratchets up.
  **Proposal:** decide the real limit (`D-2`), state it in words as well as sentences, say what
  the description is *for*, and add a checker warning.
  > *Draft wording:* **Description block:** at most two short paragraphs, about 180 words in
  > all. Paragraph one says what the topic is; paragraph two says why it matters and what the
  > page covers. History, names and dates belong in the notes of the rows that carry them. The
  > checker warns above 200 words.

- [x] **CM-02 · P1 · 👤 · Note length (`CLAUDE.md:83`, `:150`).**
  "One line" is not a measurable unit in HTML, and the newest pages write 40- to 60-word notes
  that summarise a paper's results (`SITE-04`). The rule also says what a note should do — "say
  *why* a resource is worth it" — and that half is the part worth keeping.
  **Proposal:** replace "one line" with a countable limit and a test of content.
  > *Draft wording:* **Notes:** one or two sentences, about 35 words at most. Say why this
  > resource and not another — what it does better, who it suits, what it costs. Do not
  > summarise its findings; a figure belongs in a note only when it is the reason to read the
  > thing.

- [x] **CM-03 · P1 · 👤 · Level pills (`CLAUDE.md:86–87`).**
  Three problems in two lines.
  1. "Optional per row but encouraged" leaves the choice to each session. In the first five
     sections every one of 665 rows has a pill, so the real rule there is "always". In Tools and
     Further Reading, eight pages pill everything, eight pill nothing and five are mixed
     (`SITE-01`). The memory files call "no pill" an "AI-cluster convention" that two AI-cluster
     pages do not follow.
  2. The row example (`:77–85`) shows a pill, and the template omits it in exactly those two
     sections. The two sources disagree and neither says so.
  3. The levels are never defined. Four resources carry a different level on two pages
     (`SITE-06`).
  **Proposal (after `D-1`):**
  > *Draft wording:* **Level pill.** Required on every external row in Books, Papers, Articles,
  > Videos, Courses and Further Reading; never on Tools rows, link directories or cross-links.
  > Levels are judged against the page's own prerequisites box: **Beginner** needs nothing
  > beyond it; **Intermediate** assumes the page's beginner material; **Advanced** assumes
  > working knowledge or graduate-level maths. A resource listed on two pages may differ by one
  > level only if the pages' prerequisites differ.

- [x] **CM-04 · P2 · 👤 · What `Last updated` means (`CLAUDE.md:38–39`, `:61`, `:107`).**
  Line 107 tells a session to bump a sibling's date when it adds a reciprocal cross-link. The
  World Models session re-dated six pages that way without reviewing them. A reader — or a later
  session deciding what to refresh — cannot tell a reviewed page from a touched one: Blockchain
  and Layer 2 were both last reviewed in September, but one says 09-25 and the other 12-07.
  **Proposal:** make the date mean "the resource list was last reviewed", and stop bumping it for
  a cross-link row. Record URL-only fixes in the memory file. The alternative — two dates on the
  page — costs a template, CSS and checker change for little gain.
  > *Draft wording:* `Last updated` is the date the page's resources were last **reviewed** —
  > links checked, editions and status claims confirmed. Set it when you create or refresh a
  > page. Do not change it when you only add a reciprocal cross-link or correct a moved URL.

- [x] **CM-05 · P2 · 👤 · Search tags and the frozen filter (`CLAUDE.md:133–137`).**
  The tag rule says to include "synonyms, acronyms, and related terms a user might type". The
  next bullet forbids touching the filter, which is a plain substring match. Together they
  produce two faults.
  - **Tags that promise nothing.** "Related terms" has no boundary, so cards have grown to 113
    tag words and name products, people and subtopics the page never covers (`SITE-08`).
  - **Acronyms that match everything.** A substring match cannot tell a word from a fragment:

    | Query | Cards matched (of 21) | Why |
    |---|---|---|
    | `ai` | 16 | blockch**ai**n, on-ch**ai**n, tr**ai**ning, constr**ai**nt … |
    | `ga` | 12 | backpropa**ga**tion, dele**ga**tion, a**ga**inst … (plus real words: gas, games) |
    | `art` | 10 | sm**art**, st**art**ing, ch**art**er, B**art**hes … |
    | `eth` | 6 | t**eth**er, som**eth**ing, Honn**eth**; also "ethics" on the AI and Critical Theory cards |
    | `rag` | 4 | sto**rag**e, arbit**rag**e, leve**rag**e |
    | `law` | 1 | scaling **law**s on Transformers — not the bank, DAO or NFT pages, which cover actual law |

    `LEARNINGS.md` records the symptom ("`ppo` already matches 'support'") but the contract still
    tells authors to add acronyms.
  **Proposal:** tighten the tag rule now; decide separately whether to allow one change to the
  filter so that each query word must match the *start* of a word in the card. That is about five
  lines and keeps the script generic. Simulated on today's cards it cuts `ai` from 16 matches to
  the 6 cards tagged `ai`, `rag` from 4 to 1 and `ppo` from 3 to 1, and leaves real queries
  (`attention`, `q-learning`, `world model`) unchanged.
  > *Draft wording:* **`data-tags`:** a tag is either another name for the topic (synonym,
  > acronym, spelling variant) or the name of something a row on the page actually covers. Do
  > not repeat words already in the card's title or description, and do not add a term the page
  > has no resource for. Aim for under 60 words. After adding a card, try three distinctive
  > queries and one acronym.

- [x] **CM-06 · P3 · Template comments (`CLAUDE.md:64` against the template's own header).**
  `CLAUDE.md` says to remove the template's HTML comments; the template says "or keep the section
  markers if you find them helpful". No page keeps any. **Proposal:** delete the template's
  exception so both say the same thing, and add half a line of reason ("topic pages carry no
  comments; the template and this file are the documentation") — the owner's general conventions
  ask for detailed comments in code, and a session holding both rules should not have to guess.

---

## Part B — Situations the file does not cover

- [x] **CM-07 · P2 · Only one workflow (`CLAUDE.md:7`, `:33`).**
  The file calls itself "the contract for how to add content" and has a single workflow. Of the
  last eight sessions, three did something else: an advice-only question, a refresh driven by the
  link sweep, and a review. Each improvised its own procedure.
  **Proposal:** keep "add a topic" as the main workflow and add three short ones.
  - **Refresh a page** — run the sweep, work the freshness checklist (`CM-12`), re-verify changed
    rows, set `Last updated`.
  - **Act on a feedback document** — read `feedback/`, work by ID, tick items off, verify every
    `[Lead]` before acting, leave 👤 items alone.
  - **Advice only** — no site changes; still log the prompt and the conclusion.
  - [x] 👤 **Rename, split or remove a page** needs a policy, not just a workflow. The site is
    static, so an old URL cannot redirect, and the checker fails any page not linked from the
    landing page, so a redirect stub would have to appear as a card. Until that is decided the rule
    should be
    "slugs are permanent" — which bears on the open GA/GP split question.

- [x] **CM-08 · P1 · No rule on overlap between pages.**
  Nothing says what to do when a resource already sits on a sibling page. The Transformers and
  LLM pages share 11 identical rows (`SITE-05`). Later sessions adopted "one shared URL per
  sibling at most" — a good rule that exists only in `memory/2026-12-07.md`. Nor does the
  workflow include a scope step, though the Critical Theory session had to ask the user which of
  three scopes they wanted before it could start.
  **Proposal:** add a step before research.
  > *Draft wording:* **Scope first.** Read the sibling pages the new topic borders. Decide what
  > this page owns and what stays with them, and say so in the description's last sentence. If
  > the topic's name has materially different scopes, ask the user once before researching.
  > **One home per resource:** a resource is a full row on one page only — the page whose
  > subject it is. Elsewhere, mention it in a note or rely on the cross-link. A hinge work may
  > be a row on two pages if each note says what that page takes from it.

- [x] **CM-09 · P2 · The section taxonomy has no rules for the hard cases (`CLAUDE.md:66–75`).**
  The table gives one line per section and the pages have settled the edge cases differently.
  - **Official documentation** is in Tools on some pages, Papers on others and Courses on a
    third: of 25 rows titled "… Documentation", "… docs" or "User Guide", 17 are in Tools, 6 in
    Papers and 2 in Courses.
  - **A course with recorded lectures** is listed twice — once in Videos, once in Courses — on
    four pages (CS 188, MIT 6.006, CS231n, CS336). *Zero to Hero* is a Video on one page and a
    Course on two.
  - **"Primary References"** means papers, specs and RFCs in the table. On the finance, crypto
    and humanities pages it also means statutes, regulators' guides, court rulings, EIPs and
    lecture transcripts — a sensible extension that the table does not license.
  - **Further Reading** holds books, papers and videos on most pages, so it is defined by
    purpose, not format; the table's "next steps, surveys, related topics" does not say that.
  - Only Tools is marked "*(optional)*", although line 66 makes every section deletable.
  **Proposal:** add a short decision list under the table.
  > *Draft wording:* **Where things go.** Reference documentation for a tool → Tools. A
  > specification, standard, statute, ruling or regulator's guide → Papers & Primary
  > References. A course gets one row, in Courses, with its lecture playlist linked from the
  > note; Videos is for single talks and stand-alone series. Further Reading is by purpose, not
  > format: anything beyond the page's main arc, whatever kind of thing it is.

- [x] **CM-10 · P2 · The row shape leaves four things open (`CLAUDE.md:77–87`).**
  1. **Source line.** The example reads "Author / Publisher / Year"; pages write "Author,
     Publisher (Year)", and about ten Books and Papers rows that are not living documentation
     have no year (`SITE-10`). In Tools the source is an organisation on some pages ("— Uniswap
     Labs") and a description on others ("— in-browser, no setup"); the template says "What it
     is".
  2. **Cost and access.** Golden rule 4 says to disclose cost but gives no vocabulary or
     position. The pages use "Free …" as the first words 51 times, "Paid." as the last word 41
     times, "Paid" mid-note 30 times and first 8 times, plus "paywalled" (20), "open access"
     (7), "free to audit" (5), "subscription" (4) and "metered" (2).
  3. **Note links.** 140 secondary links sit inside 121 notes — one external row in seven — for
     free copies, companion code and successors. The contract never mentions them: when to use
     one instead of a row, or that they need the same verification and the same
     `target`/`rel`.
  4. **Editions and translators.** The humanities pages name edition and translator in every
     source line, and say why in the prerequisites box. It is a good convention with no rule
     behind it.
  > *Draft wording:* **Source line:** `— Author(s), Publisher or Venue (Year)`. Put the edition
  > in the title — `(3rd ed.)` — and the translator in the source line where the work is
  > translated. For Tools, give the maker, then what it is. **Access:** end the note with one of
  > `Free.` · `Free online; print is paid.` · `Paid.` · `Paywalled; free copy: <link>.` ·
  > `Metered paywall.` · `First module free; the rest is paid.` **Note links:** use one for a
  > free copy, companion code or a direct successor — at most two per note. Verify them like
  > any row.

- [x] **CM-11 · P2 · Policies that live only in `LEARNINGS.md` or in memory files.**
  These are editorial policy, not hard-won tricks, and a session that skims `LEARNINGS.md` for
  bot-wall advice may never see them.
  - **The free-copy rule** (`LEARNINGS.md`, under *PDFs*): link single papers hosted by the
    author, a university or a public archive; never scans of in-print books or copies marked for
    personal use. `CLAUDE.md:52` points at it but does not state it. It is the one rule here with
    a legal edge, and it belongs with the golden rules.
  - **What to leave out.** The memory files' "Dropped after checking" lists apply the same
    unwritten criteria: unofficial re-uploads, uploaders who cannot be identified, self-published
    titles of unknown quality, single-lecture slide decks, quotes known only from press coverage.
  - **Say whose interest a source serves.** The crypto pages flag it consistently ("published by
    a Bitcoin company", "investor-published and therefore optimistic"). No rule asks for it.
  - **Carry the strongest critique.** Blockchain, NFTs, DeFi, Structuralism and Critical Theory
    each include the case against. It is the site's best editorial habit and it is unwritten, and
    unwritten habits lapse: the crypto cluster carries its critics but never mentions FTX
    (`CRY-01`).
  - **Claims in notes come from the source.** Recent sessions took every figure from the
    abstract or the page itself. `CLAUDE.md:151` says only "verify it or leave it out".
  **Proposal:** add a short *Editorial standards* section holding these five.

- [x] **CM-12 · P1 · No freshness rules.**
  The editorial review lists twelve corrections to live pages (`FIX-01` to `FIX-12`). Nearly
  all fall into six kinds the contract could name: a newer **edition**, a course **term**, a
  **rebrand**, a product or project **shut down**, a person who has **died**, a law or upgrade
  whose **status** changed. `LEARNINGS.md` mentions several, scattered. Three related habits are
  unaddressed:
  - **Instructions to the editor in reader-facing text** — "check whether it has since been
    finalised" is on the bank page (`FIX-02`).
  - **Undated status claims** — "its docs site was offline in September", "is due in January".
  - **Dated URLs for annual publications** — the AI Index is linked by year on one page and by
    its evergreen address on another (`CAL-06`).
  And one about the author: a model's own knowledge ends months before the day it writes, and the
  pages make claims about the present.
  > *Draft wording:* **Freshness.** Your own knowledge is older than today: for every row,
  > search for what changed since — a newer edition, the current course term, a rename, a
  > shutdown, a death, a change in legal or release status. Write nothing that expires
  > silently: date any status claim ("as of December 2026"), never leave a note-to-self in a
  > note, and link annual reports at their evergreen address with the year in the source line.

- [x] **CM-13 · P2 · 👤 · No guidance on page size.**
  "Never pad" sets a floor on quality but nothing limits length. Pages have grown from 22
  external rows to 60; one Papers section has 28 rows in a single list; the longest page is 27
  phone screens (`SITE-15`). "Curated" implies choosing, and the contract never asks a session to
  cut. **Proposal:** a soft ceiling — for instance about 12 rows per section and 45 per page —
  with the instruction to cut the weakest row when adding beyond it, and in-page navigation if
  the owner wants long pages (`D-3`).

- [x] **CM-14 · P2 · Cross-link details (`CLAUDE.md:89–109`).**
  - **Order is unspecified.** Rows are appended in the order siblings were created; only one
    page matches the landing-page order (`SITE-02`). One sentence fixes it: "order cross-link
    rows as the landing page orders their cards".
  - **"Symmetric within a family" is looser than the checker.** `check_reciprocity` requires
    *every* row-level cross-link to be answered, family or not. Say that: "every cross-link is
    reciprocal".
  - **Links in the prerequisites box (`D-4`).** Seven boxes name a sibling page without linking
    it (`SITE-16`). The checker already allows a bare sibling link anywhere on the page and
    counts only resource rows for reciprocity — so this needs a sentence in `CLAUDE.md`, not a
    code change. 👤
  - **Where edge decisions are recorded.** The contract does not say. In practice each session
    appends a paragraph to `ARCHITECTURE.md` (see `CM-26`).
  - **Two words for one idea.** "Family" (`:106`) and "cluster" (`:112`) are used for the same
    grouping; `ARCHITECTURE.md` says the clusters are read off the cross-link graph. Pick one
    term or define both.

---

## Part C — Statements that are stale, or will be

- [x] **CM-15 · P3 · The cluster list (`CLAUDE.md:121–122`).** "Today they are: AI & machine
  learning → crypto & blockchain → …" duplicates the comments in `index.html` and the table in
  `ARCHITECTURE.md`, so a new cluster means three edits. Point at `index.html` as the source of
  truth and drop the list.
- [x] **CM-16 · P3 · A count (`CLAUDE.md:129–130`).** "the site's one cross-family link" will be
  wrong the day a second bridge is added. `LEARNINGS.md` has the rule: "Don't hard-code counts".
- [x] **CM-17 · P3 · Tool names (`CLAUDE.md:42`, `:52`).** "Use `WebSearch` / `WebFetch`" names
  tools of one environment; in this session `WebFetch` was not available as a tool at all. Say
  "search and fetch with whatever the session provides" and leave the techniques to
  `LEARNINGS.md`.
- [x] **CM-18 · P3 · README (`CLAUDE.md:143`).** "Update `README.md` if the topic list … changes"
  — the README has no topic list. It does still call Transformers "a sample topic … feel free to
  delete it" (`SITE-18`).
- [x] **CM-19 · P3 · File map (`CLAUDE.md:170–179`).** Omits `ARCHITECTURE.md`, `README.md`,
  `PROMPT.md`, `memory/` and the new `feedback/`. A session looking for "where do reviews live"
  finds nothing.
- [x] **CM-20 · P3 · Mechanics that belong in `ARCHITECTURE.md` (`CLAUDE.md:131–132`).** The grid's
  CSS and column counts are repeated from `ARCHITECTURE.md`. Keep the consequence ("source order
  is the grouping; no headings in the grid") and drop the mechanics.
- [x] **CM-21 · P3 · Partial list of checks (`CLAUDE.md:161–162`).** Omits two of the checker's
  nine checks (the form of relative links, and the same URL twice on a page). Point to the
  docstring in `tests/check_site.py` instead of copying it.
- [x] **CM-22 · P3 · Framing (`CLAUDE.md:7`).** "The contract for how to add content" — it is
  also the contract for maintaining it.

---

## Part D — Housekeeping (`CLAUDE.md:139–145`)

- [x] **CM-23 · P2 · The section depends on a file outside the repo.**
  The heading reads "(per the user's global conventions)" and the five bullets assume them. A
  session without that global file — another tool, another person, the "AI model later" these
  feedback documents are written for — does not learn the format of `PROMPT.md` or a memory
  file, that it should read the last two memory files, when to add to `LEARNINGS.md` (the project
  file never says), that screenshots must be deleted, or which identity to commit with.
  **Proposal:** state each convention here in a line. The contract should stand on its own.

- [x] **CM-24 · P2 · `PROMPT.md` and `memory/` record the same thing twice.**
  The rule says "append the user's prompt". Entries are in fact 1.6 to 2.6 KB each: the prompt
  plus a summary that repeats the memory file. Memory files range from 2 KB to 27 KB.
  > *Draft wording:* **`PROMPT.md`:** date, a one-line title, and the prompt verbatim — nothing
  > else. **`memory/YYYY-MM-DD.md`:** what changed, what was verified and how, what was dropped
  > and why, what is still open. Keep it under about 150 lines; put reusable lessons in
  > `LEARNINGS.md`, not here.

- [x] **CM-25 · P2 · 👤 · Open items are copied forward by hand.**
  Eight of the 14 memory files carry a "carried over" list. The DSA page's open questions appear
  in seven files, the GA/GP split in five, the same checker ideas in four.
  Each session must find and re-copy the list, and an item drops out the first time one forgets.
  **Proposal:** one `BACKLOG.md` (owner decisions, browser checks, new-topic ideas, checker
  ideas), named in `CLAUDE.md` as the place to add and tick off. Memory files then say only what
  that session added or closed.

- [x] **CM-26 · P2 · When to update `ARCHITECTURE.md` (`CLAUDE.md:142`).**
  "If the change is structural (new section type, new file, layout change)" does not say whether
  a new topic counts. Every session has decided it does, and has added a paragraph of edge
  reasoning, pair counts and grid-row arithmetic. The cross-link section is now about 1,200 of
  the file's 2,950 words — the AI family alone is one 550-word bullet — and the file carries
  numbers ("55 as of 2026-12-07", "ten pages") that every new topic must edit.
  **Proposal:** name exactly what a new topic updates — the cluster table and one row per
  accepted or rejected edge in an edge table — and stop recording counts and grid arithmetic.

- [x] **CM-27 · P3 · Reading load.** A session that follows the conventions reads `CLAUDE.md`,
  `README.md`, `ARCHITECTURE.md`, `LEARNINGS.md` and the last two memory files before it starts:
  about 65 KB, roughly 16,000 tokens, and growing with every topic. `CM-24` to `CM-26` are the
  cure; a line in `CLAUDE.md` giving each file a budget would hold it.

- [x] **CM-28 · P2 · The verification list has fallen behind practice (`CLAUDE.md:155–168`).**
  Every recent session did more than the list asks, and the extra steps caught real faults.
  - **Phone width.** A 375px check found a 58px overflow in September. Not in the list.
  - **What to do with sweep results.** Sessions explain every non-OK result on the page they
    changed, and report findings on *other* pages instead of fixing them unasked. Neither rule is
    written.
  - **Cloud browser quirk.** `LEARNINGS.md` explains how to run the browser check behind the
    session proxy; the list should point there.
  - **Clean-up.** Screenshots must be deleted; `.gitignore` only hides them.

- [x] **CM-29 · P3 · What to tell the user at the end.**
  The contract ends at "generate a commit message". Sessions have converged on a useful closing
  report — what was added, what was dropped and why, what could not be verified from here, what
  needs the owner. Make it a rule so a short session does not skip it.

---

## Part E — Enforcement

The pattern in the verdict suggests a rule of thumb for the file itself: **a rule with a number
in it should have a check.**

- [x] **CM-30 · P2 · Lock in what already holds.** These contract rules are unenforced and
  currently met on all 21 pages, so adding them to `check_site.py` costs nothing today:

  | Rule | `CLAUDE.md` | Checked? | Met today? |
  |---|---|---|---|
  | Section headings are the seven named ones, in order | `:66–75` | no | yes |
  | Description comes before any resource section | `:17` | no | yes |
  | No `{{PLACEHOLDER}}` left | `:56` | no | yes |
  | No template comments left | `:64` | no | yes |
  | Favicon, meta description and footer present | `:62` | no | yes |
  | `<title>` is "`<h1>` — Topic References" | template | no | yes |
  | Every row has a source and a note | `:77–85` | no | yes |
  | Cross-links are in Further Reading, after external rows | `:90–91` | no | yes |
  | No script, image, iframe or external asset on a topic page | `:153` | no | yes |
  | Card title equals page title; tags are lower-case | `:116–119` | no | yes |
  | One card per page | `:112` | linkage only | yes |

- [x] **CM-31 · P2 · Add warnings for the rules that drifted,** once their limits are decided:
  description length (`CM-01`), note length (`CM-02`), pill convention (`CM-03`), cross-link
  order (`CM-14`), tag count and tag coverage (`CM-05`), the same URL on two pages (`CM-08`).
  Warnings, not failures — the existing pages will not pass on day one.

- [x] **CM-32 · P3 · Say in `CLAUDE.md` which rules are checked.** A session trusts a green
  checker. One line — "the checker covers structure and links; length, level and editorial
  rules are yours" — tells it where its own attention has to go.

---

## Part F — Suggested shape for a revised file

Not a rewrite — an outline to show where the additions above would sit. The file need not grow
much: Parts C and D take text out as Parts A and B put text in.

1. **What this repo is** — three lines, as now.
2. **Golden rules** — the five that exist, plus the free-copy rule (`CM-11`) and "write nothing
   that expires silently" (`CM-12`).
3. **Workflows** — add a topic (with a scope step first, `CM-08`); refresh a page; act on a
   feedback document; advice only (`CM-07`).
4. **Page anatomy** — description (`CM-01`), sections and where things go (`CM-09`), the row
   shape with source, access wording and note links (`CM-10`), levels (`CM-03`), cross-links
   (`CM-14`).
5. **Landing page** — the card, the tag rule (`CM-05`), cluster placement; mechanics moved to
   `ARCHITECTURE.md` (`CM-15`, `CM-20`).
6. **Editorial standards** — what to leave out, whose interest a source serves, the strongest
   critique, claims from the source (`CM-11`).
7. **Verification** — browser at two widths, both checker modes, how to treat the results,
   clean-up (`CM-28`), and which rules the checker does not cover (`CM-32`).
8. **Housekeeping** — self-contained (`CM-23`), with formats and budgets (`CM-24` to `CM-27`) and
   the closing report (`CM-29`).
9. **File map** — complete (`CM-19`).

Two principles for the wording, both drawn from what held and what drifted:

- **Show the shape.** The cross-link rule works because it is an HTML example plus four numbered
  differences. Give the access wording, the source line and the level definitions the same
  treatment — an example, not an adjective.
- **Give the reason.** The rule against headings in the grid has never been broken, and it is
  the only prohibition in the file that explains what would go wrong. Where a rule exists to
  protect the reader on a phone, or a later session's reading load, say so.

---

## Part G — Decisions for the owner 👤

| ID | Decision | Editor's recommendation | Same as |
|---|---|---|---|
| CD-1 | Length limits for descriptions and notes (`CM-01`, `CM-02`) | Two paragraphs / 180 words; two sentences / 35 words | `D-2` |
| CD-2 | One pill rule, and level definitions (`CM-03`) | Pill everything except Tools, directories and cross-links | `D-1` |
| CD-3 | What `Last updated` means (`CM-04`) | "Last reviewed"; no bump for a cross-link row | — |
| CD-4 | Allow one change to the search filter (`CM-05`) | Yes: match from the start of a word | — |
| CD-5 | Links in the prerequisites box (`CM-14`) | Allow; no checker change needed | `D-4` |
| CD-6 | Policy for renaming, splitting or removing a page (`CM-07`) | Slugs are permanent until a redirect approach is chosen | — |
| CD-7 | A single `BACKLOG.md` (`CM-25`) | Yes | — |
| CD-8 | A soft ceiling on page size; in-page navigation (`CM-13`) | About 45 rows a page; add navigation | `D-3` |
| CD-9 | A line or two about the reader | Optional — see below | — |

**On CD-9.** The file says the site is "personal" but nothing about the person: what they
already know, whether they prefer books to video, how much paid material they want. Every level
judgement and every "best first book" is made without that. Two sentences from the owner would
steer more choices than any rule in this review.

---

## Appendix — evidence

- **Unenforced rules, tested by hand:** the eleven rows of the table under `CM-30` (eighteen
  separate tests), 21 pages, 0 violations.
- **Pills:** 665 of 665 external rows in Books, Papers, Articles, Videos and Courses carry one.
  Tools and Further Reading: see `SITE-01`.
- **Tags:** words per card range from 36 (Transformers) to 113 (World Models); median 73.
- **Note links:** 140 inside 121 of 854 external rows.
- **Search simulation:** substring matching against word-start matching on the 21 cards —
  `ai` 16 → 6, `ga` 12 → 8, `art` 10 → 4, `go` 9 → 4, `eth` 6 → 4, `rag` 4 → 1, `ppo` 3 → 1;
  `nlp`, `attention`, `q-learning` and `world model` unchanged.
- **Session-start reading (bytes, measured before this review was logged):** `CLAUDE.md`
  10,657 · `README.md` 3,612 · `ARCHITECTURE.md` 19,669 · `LEARNINGS.md` 15,621 · last two memory
  files 15,409 — total 64,968. `PROMPT.md` is a further 44,507.
- **Memory files:** 14, from 2,176 to 26,981 bytes; 8 contain a "carried over" list.
- **Not tested:** whether the draft wordings read well to a model in practice. They should be
  tried on the next new topic and adjusted.
