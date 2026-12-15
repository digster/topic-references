# Backlog

The one list of open items. Add to it and tick things off here; memory files record what a
session did, not what is still open. Detailed work lists with item IDs live in `feedback/` — this
file points at them instead of copying them.

## Decisions for the owner

- [ ] **In-page navigation** (editorial review `D-3`, `SITE-15`). Add `id`s to the seven section
  headings and a one-line jump list under the description? Touches the template, the stylesheet,
  the checker and all topic pages. No JavaScript.
- [ ] **Should Data Structures and Algorithms stay isolated?** (`D-5`). Three edges have been
  deferred since September. Editor's view: add DSA ↔ AI (the AI page names it as a prerequisite);
  leave out DSA ↔ RL and DSA ↔ GA/GP.
- [ ] **Move the AI page's six safety rows to a new AI Safety page?** (`D-6`, `AI-02`).
- [ ] **Which new topics next?** (`D-7`) — see *Topic ideas* below.
- [ ] **Genetic Algorithms and Genetic Programming: retitle or split?** Slugs are now permanent,
  so a split would mean new pages beside the existing one. Editor's view: keep one page.
- [ ] **A line or two about the reader** for `CLAUDE.md` (`CD-9`): what you already know, whether
  you prefer books to video, how much paid material you want. Every level judgement is made
  without it today.
- [ ] **Two links fail every sweep** for known reasons — the Sokal page on `physics.nyu.edu`
  (certificate chain) and the ImageNet PDF on `image-net.org`. Replace them with equivalents that
  verify, or accept them as standing exceptions (`SITE-17`).

### Decided on the editor's recommendation — say if any should be reversed

Applied on 2026-12-15 when the `CLAUDE.md` review was acted on. Each is one rule in `CLAUDE.md`
and, where it has a number, one constant in `tests/check_site.py`.

- Descriptions: two paragraphs, about 180 words. Notes: two sentences, about 35 words.
- Level pill on every external row except in Tools & Interactive.
- `Last updated` is not bumped for a reciprocal cross-link row.
- Search: a query of three characters or fewer matches the start of a word (one commit,
  `index.html` only — revert it alone if unwanted).
- The prerequisites box may link a sibling page.
- Slugs are permanent.
- Ceilings: 15 rows a section, 60 a page, 80 tag words a card.
- One home per resource; a course gets one row; British spelling in running prose.

## Open feedback documents

- [ ] `feedback/2026-12-15-editorial-review.md` — the review of all topic pages. Open; its
  *Revision* section says what changed after the contract was rewritten. Start with Part A.
- [x] `feedback/2026-12-15-claude-md-review.md` — every item applied on 2026-12-15.

## House-style debt

`uv run tests/check_site.py` counts the pages' distance from the current contract — 158 warnings
when the limits were introduced. The editorial review carries the work (`SITE-01` to `SITE-04`,
`SITE-08`, `SITE-15`). A page that is refreshed must come out with none; nothing obliges a sweep
of the rest.

## Needs a real browser

Links that cannot be verified from a cloud session.

- [ ] `structuralism-and-post-structuralism.html` — JHU handle `1774.2/66902` (Derrida recordings).
- [ ] `computer-vision.html` — the ImageNet CVPR 2009 PDF on `image-net.org`.
- [ ] `starting-a-new-bank.html` — the OCC de novo chartering link (redirects scripts to the home
  page).
- [ ] `critical-theory.html` — a publisher or library page for Horkheimer's *Critical Theory:
  Selected Essays*; and whether Peter Gordon's 2019 Adorno Lectures are in English.
- [ ] `data-structures-and-algorithms.html` — is Hoare's *Quicksort* free to read at OUP?
  OpenAlex says so (`FIX-07`).
- [ ] `ethereum-and-smart-contracts.html` — is CryptoZombies still maintained (`ETH-04`)?
- [ ] Nine `http://` links whose HTTPS versions did not connect from a cloud session
  (`incompleteideas.net`, `yann.lecun.com`, `gp-field-guide.org.uk`, `scholarpedia.org`,
  `joschu.net`) — `SITE-09`.

## Topic ideas

Ranked by how much the existing pages already point at each (editorial review, `NEW-01` to
`NEW-08`).

- [ ] AI Safety and Alignment
- [ ] Mechanistic Interpretability
- [ ] Cryptography
- [ ] Stablecoins
- [ ] Payments
- [ ] Mathematics for Machine Learning
- [ ] System Design, Databases or Operating Systems (would end DSA's isolation)
- [ ] Humanities: Semiotics; Marx and Western Marxism; Psychoanalysis

## Checker ideas

- [ ] Treat the page title "One moment, please..." as a bot wall (`SKIP`) — five false WARNs in
  the 2026-12-15 sweep (`TOOL-01`).
- [ ] In `--online`, probe the HTTPS version of every `http://` link (`TOOL-07`).
- [ ] A staleness report: term- and year-scoped URLs, dated status phrases in notes (`TOOL-08`).
- [ ] Warn on a live page with no `<title>`, or one titled "Redirecting…" (`TOOL-09`).
- [x] Cross-page duplicate report, pill check, cross-link order, length warnings, tag coverage —
  done 2026-12-15 (`--warnings`, `--report`).
