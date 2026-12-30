# Backlog

The one list of open items. Add to it and tick things off here; memory files record what a
session did, not what is still open. Detailed work lists with item IDs live in `feedback/` — this
file points at them instead of copying them.

## Decisions for the owner

- [x] **In-page navigation** (editorial review `D-3`, `SITE-15`). Approved and done 2026-12-16:
  fixed section `id`s and a jump list on every page, checked by check 19.
- [ ] **Should Data Structures and Algorithms stay isolated?** (`D-5`). Three edges have been
  deferred since September. Editor's view: add DSA ↔ AI (the AI page names it as a prerequisite);
  leave out DSA ↔ RL and DSA ↔ GA/GP.
- [ ] **Move the AI page's six safety rows to a new AI Safety page?** (`D-6`, `AI-02`).
- [ ] **Which new topics next?** (`D-7`) — see *Topic ideas* below.
- [ ] **Genetic Algorithms and Genetic Programming: retitle or split?** Slugs are now permanent,
  so a split would mean new pages beside the existing one. Editor's view: keep one page.
- [ ] **Add the six left-out resources that fill a gap?** (2026-12-30) DreamBooth (Generative AI); DAgger and
  Weng's exploration post (RL); Depth Anything V2 and RAFT (Computer Vision); Boykis on embeddings (LLMs).
  None needs a higher ceiling. Reasons in `memory/2026-12-30.md`.
- [ ] **A line or two about the reader** for `CLAUDE.md` (`CD-9`): what you already know, whether
  you prefer books to video, how much paid material you want. Every level judgement is made
  without it today.
- [x] **Per-page ceilings for broad topics?** Approved 2026-12-16: 15 / 60 stay the default and
  the owner raises a page's ceiling in `CEILING_EXCEPTIONS` (`tests/check_site.py`), with a reason.
  Generative AI is the first: 75 rows a page, 30 in Papers, where its audio, video and 3D papers
  are back. Robotics is the second (2026-12-29): 61 rows, for ORB-SLAM3, Drake and the Arduino
  documentation. Other pages near a ceiling are not candidates unless the same test applies.
- [x] **Links that block every script?** Decided 2026-12-29: keep one that is really worth it, labelled
  `(link could not be verified)` in its source line; the rest wait under *Needs a real browser*. The
  rule is in `CLAUDE.md` (*Unverified links*). Pages take it up when they are next refreshed.
- [ ] **Two links fail every sweep** for known reasons — the Sokal page on `physics.nyu.edu`
  (certificate chain) and the ImageNet PDF on `image-net.org`. Replace them with equivalents that
  verify, or accept them as standing exceptions (`SITE-17`).

### Decided on the editor's recommendation — say if any should be reversed

Applied on 2026-12-28 with the content review (`RULE-01`):

- Every video and article is dated: a year, or `maintained`, `ongoing`, `annual` or `undated`. The
  checker warns (`DATED_SECTIONS` in `tests/check_site.py`).
- The cost of a resource goes in the note's last sentence, but no longer in fixed words.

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

- [x] `feedback/2026-12-28-content-review.md` — a fact-check of the notes against their sources; all
  45 items acted on the same day. Its *Outcome* table lists where the result differs.
- [x] `feedback/2026-12-15-editorial-review.md` — acted on 2026-12-16 (its *Revision 3* section
  has the summary). Everything it leaves open is listed in this file.
- [x] `feedback/2026-12-15-claude-md-review.md` — every item applied on 2026-12-15.

## House-style debt

None: `uv run tests/check_site.py` reported 0 warnings on 2026-12-16 (158 when the limits were
introduced). Keep it at zero — a page you add or refresh must come out clean.

## Calendar — dated items not yet due

From the editorial review's Part B, and the 2026-12-28 content review. Each needs a look on or after
its date.

- [ ] **After 2027-01-03** — Blockchain page: the CLARITY Act lapses when the Congress ends; recheck
  the MiCA note's "no market-structure law".
- [ ] **After 2026-12-31** — LLM page: Simon Willison's "2025: The year in LLMs"; replace or pair
  it with his 2026 review once published (`CAL-01`).
- [ ] **After 2027-01-05** — GA/GP page: *Algorithms for Optimization* 2nd ed. is out; update
  edition, year and whether the PDF stays free (`CAL-02`).
- [ ] **Around 2027-01-26** — Ethereum's Glamsterdam upgrade (enshrined PBS, state repricing):
  update the forks note (Ethereum), the description and Danksharding note (Layer 2), the MEV rows
  (DeFi) and the PBS mention (DAOs) once it ships (`CAL-03`).
- [ ] **January 2027** — course terms: CS 188 (`/fa26/`, `/sp27/` already exists), CS221, CS234,
  CS 185/285, CS224R, CS231n, CS336, Penn CIS 6280 (`CAL-04`; `--report` lists them). Robotics page:
  MIT's *Underactuated Robotics* and CMU 16-745 usually run in spring.
- [ ] **January–February 2027** — Blockchain page: the Chainalysis crime report links the 2026
  edition; Chainalysis has no evergreen URL (`CAL-05`).

- [ ] **At the next Robotics refresh** — is the printed *SLAM Handbook* out (the editors' page said
  early 2026, still unlinked in December)? Has Hugging Face finished its Robotics Course? Is there a
  paper for Physical Intelligence's π1?

## Leads not yet checked

- [ ] Bank page: "the RBI still licenses no standalone neobanks" (`CAL-07`).
- [ ] ZK page: do the RISC Zero and SP1 notes still describe each project fairly (`ZK-05`)?
- [ ] Source-line years for *The MoonMath Manual* and *Open Data Structures* — neither site
  states one (`SITE-10`).
- [ ] Critical Theory: an official recording on Habermas or the later generations (`CT-02`).
- [ ] Single-row Videos sections on DeFi, Layer 2, NFTs and DAOs: add one only if a strong,
  verified talk turns up (`SITE-14`).

- [ ] Bank page: the Fed's payment-account proposal (May 2026) and the FDIC custodial-deposit rule are
  both "not final as of December 2026". Recheck at the next refresh.
- [ ] Superlatives: Machine Learning, the bank page, GA/GP and NFTs lean on them most (`--report`).
  Reword when a page is next refreshed (`ED-05`).

## Needs a real browser

Links that cannot be verified from a cloud session.

- [ ] Upload years for four videos marked `undated`: Princeton's Lecture 1 (Blockchain), *Walter
  Benjamin* by Then & Now (Critical Theory), and the Sugrue and Salmon talks (Structuralism).
- [ ] `structuralism-and-post-structuralism.html` — JHU handle `1774.2/66902` (Derrida recordings).
- [ ] `computer-vision.html` — the ImageNet CVPR 2009 PDF on `image-net.org`.
- [ ] `starting-a-new-bank.html` — the OCC de novo chartering link (redirects scripts to the home
  page).
- [ ] `critical-theory.html` — a publisher or library page for Horkheimer's *Critical Theory:
  Selected Essays*; and whether Peter Gordon's 2019 Adorno Lectures are in English.
- [ ] `data-structures-and-algorithms.html` — is Hoare's *Quicksort* free to read at OUP?
  OpenAlex says so (`FIX-07`).
- [ ] `ethereum-and-smart-contracts.html` — is CryptoZombies still maintained (`ETH-04`)? Its
  home page showed untranslated template text ("translation missing") on 2026-12-15.
- [ ] `deep-learning.html` — an author-hosted copy of the LSTM paper to replace the CMU course
  copy at a semester-scoped URL (`DL-04`); JKU's server was unreachable from here.
- [ ] `data-structures-and-algorithms.html` — Runestone's *Problem Solving with Algorithms and Data
  Structures using Python* as a free interactive on-ramp (`DSA-03`); bot-walled from here. (The
  free copy of Dijkstra (1959) is settled: CWI hosts it, `FREE-04`.)
- [ ] `critical-theory.html`, `structuralism-and-post-structuralism.html` — can the five JSTOR
  articles be read free with a personal JSTOR account? If so, say "Free with registration."
  (`SITE-11`).
- [ ] `genetic-algorithms-and-genetic-programming.html` — `rednuht.org` reset every connection on
  2026-12-16 (DNS still resolves); it answered the day before.
- [ ] Three pages with no `<title>` that the checker now warns on: the two politybooks.com pages
  (client-rendered; confirmed earlier by ISBN) and Teachable Machine.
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

- [x] `--online` lists retirement and renaming notices, READMEs included; `--report` lists one title
  at two addresses and superlatives per page — done 2026-12-28 (`RULE-02` to `RULE-04`).
- [x] "One moment, please..." titles are a bot wall; HTTPS probe for `http://` links; a
  staleness report; warnings for meta refreshes and tiny title-less pages — done 2026-12-16
  (`TOOL-01`, `-07`, `-08`, `-09`).
- [x] Cross-page duplicate report, pill check, cross-link order, length warnings, tag coverage —
  done 2026-12-15 (`--warnings`, `--report`).
