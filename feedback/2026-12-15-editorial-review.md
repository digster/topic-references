# Editorial review — 2026-12-15

An editor's read of all 21 topic pages, the landing page and the supporting docs, written as a
work list for a later session. **Nothing on the site was changed by this review.**

- **Baseline:** commit `1478d80` (21 pages, 964 resource rows — 854 external, 110 cross-links).
- **Checker on the review date:** offline `OK` (21 pages, 55 reciprocal pairs). `--online`:
  962 URLs — 889 OK, 10 WARN, 57 SKIP, 6 ERROR, **0 FAIL** (details in the appendix).
- **Method:** every page read in full; a cross-page audit script (duplicates, level pills, note
  and description length, search tags, spelling, link schemes); a link sweep; a browser pass at
  1280px and 375px; and live spot-checks of the claims most likely to have gone stale.

---

## Revision 3 — 2026-12-16, after acting on the review

Everything actionable in this document was done on 2026-12-16, in eight commits on the session
branch, and every addition was verified against its source first (arXiv and IACR abstracts and
comments, Crossref and OpenAlex for papers behind bot walls, the publisher's or author's own page,
YouTube oEmbed for owners). Ticked items are done; **"Rev. 3 — closed without change"** marks the
few where no candidate verified; **"Rev. 3 — open"** marks what is left, all of it also in
`BACKLOG.md`.

| Measure | Before | After |
|---|---|---|
| Checker problems | 0 | 0 (and 9 new structural checks pass) |
| House-style warnings | 158 | **0** |
| URLs that are a row on two or more pages | 20 | 9, each a deliberate hinge with its own note |
| Longest description | 370 words | under 200 on every page |
| First resource on a phone (worst page) | 3.4 screens | 2.2 screens |
| External rows on all pages | 854 | 877 — 72 links new to their page; 49 left one (*Appendix E*: one resource left the site) |

What is left is of three kinds: **owner decisions** (`D-5`, `D-6`, `D-7`, `GA-02`; `D-3` was
approved and done later the same day),
**dated items not yet due** (`CAL-01` to `CAL-05`), and **checks that need a real browser**
(`FIX-07`, `DL-04`, `ETH-04`, `DSA-03`, `SITE-11` JSTOR, `SITE-17`).

---

## Revision 2 — 2026-12-16, after the contract was rewritten

`CLAUDE.md` was rewritten on the evening of 2026-12-15, hours after this review
(`feedback/2026-12-15-claude-md-review.md` records how), and the checker now counts the rules this
review measured by hand. This document was then re-read against the new contract. **No finding is
withdrawn** — no topic page has been edited — but the rewrite settles three of the seven owner
decisions, turns several observations into rules, changes what some actions must respect, and
adds five items.

| What changed | Items |
|---|---|
| **Decided** — no longer waiting for the owner | `SITE-01` (pills), `SITE-03` and `SITE-04` (length), `SITE-16` (prerequisite links) |
| **Now a contract rule** — the action is "comply", not "consider" | `SITE-02` (cross-link order), `SITE-05` (one home per resource), `SITE-06` (one level per resource), `SITE-08` (tags), `SITE-10` (source line), `SITE-11` (access wording), `SITE-12` (spelling), `CAL-06` (evergreen URLs) |
| **Scope grew** | `SITE-01`: 81 rows, not 79 — the two Monoskop rows need a pill too. `SITE-03`: eight pages, not six. `SITE-08`: seven cards are over a new tag ceiling |
| **Action changed** — it must now fit a size ceiling | `FIX-10`, `GEN-01` to `GEN-03`, `LLM-02`, `STR-01`, `DEFI-01`, `DEFI-02`, `WM-03` |
| **New items** | `SITE-19` (one course, one row; where documentation goes), `SITE-20` (three sections over the ceiling), `SITE-21` (access wording), `SITE-22` (Tools source lines), `SITE-23` (tag words that repeat the card) |
| **Done** | two of the three bullets in `SITE-18`; `TOOL-02` to `TOOL-06` |
| **Moved to `BACKLOG.md`** | the open owner decisions (`D-3`, `D-5`, `D-6`, `D-7`), the browser checks in `SITE-17`, the remaining checker ideas |

The checker's count is now the progress measure for the house-style items: **158 warnings** on
the review date — 81 pills, 43 notes, 8 descriptions, 16 cross-link orders, 3 oversized sections,
7 over-tagged cards. `uv run tests/check_site.py --warnings <page>` lists one page's share, and
`--report` lists duplicate rows and unused tags.

Paragraphs marked **▸ Rev. 2** below are the additions; actions marked "decided in rev. 2" replace
the earlier wording.

---

## How to use this document

This is written for an AI model (or a person) working in this repo later. Read `CLAUDE.md` and
`LEARNINGS.md` first; they outrank anything here.

1. **Every item has an ID and a checkbox.** Tick it when done, or strike it through with a
   one-line reason if you decide against it. Work in the order of the *Start here* list, then by
   priority.
2. **Evidence labels say how far to trust an item.**
   - `[Checked]` — confirmed against a live source on 2026-12-15; the source is named.
   - `[Lead]` — the editor's knowledge or judgement, **not verified**. Confirm it before acting.
     The reviewing model's own knowledge stops around mid-2026, so leads about anything later are
     the weakest claims in this file.
3. **Candidate resources are named, not linked, on purpose.** A URL appears only where it was
   fetched on the review date. For everything else, find the URL yourself and verify it the
   `LEARNINGS.md` way (title, author, edition — not just a `200`). If a candidate does not
   verify, drop it; `CLAUDE.md`'s "never pad" rule still applies. A candidate list is a menu, not
   a quota: adding two strong rows beats adding six.
4. **Priorities:** `P1` wrong or misleading on a live page · `P2` stale, or a real gap in what a
   page promises · `P3` polish and consistency.
5. **Items marked 👤 need the owner's decision** before any edit (they change the contract, the
   template or the site's structure). They are collected in Part E; the ones still open are
   tracked in `BACKLOG.md`.
6. After any edit: set that page's `Last updated` if you changed its own rows — not when the only
   edit is a reciprocal cross-link row — keep cross-links reciprocal and in landing-page order,
   and run `uv run tests/check_site.py`. A page you have worked on should have no warnings left:
   `--warnings <page>`. Run `--online` for new or changed links.
7. **Every addition must fit the ceilings** in `CLAUDE.md`: about 15 rows a section and 60 a page.
   Where a page is at a ceiling, adding a row means cutting one — record which, and why.

### Deliberate choices — do not "fix" these

These look like inconsistencies but are recorded decisions (`ARCHITECTURE.md`, `memory/`):

- The AI page keeps its seven reinforcement-learning rows although an RL page now exists.
- *Attention Is All You Need* and DDPM sit on the Deep Learning page "for the map"; their notes
  say so.
- Omitted cross-links (RL ↔ Transformers/GenAI/CV, GA/GP ↔ Transformers/GenAI, World Models ↔
  ML/Transformers/GA/GP, ZK ↔ DeFi/NFTs/DAOs, L2 ↔ DAOs, Structuralism ↔ LLMs) were considered
  and rejected.
- Fixed light theme, no build step, no JS beyond the landing-page filter, no headings inside
  `#topic-grid`.
- Horkheimer's "Traditional and Critical Theory" is named, not linked (no legitimate free copy).

---

## Start here — the twelve highest-value items

| # | Item | Why first |
|---|---|---|
| 1 | `FIX-01` LLM page says *Hands-On LLMs* has "nearly a thousand illustrations" | Contradicts the Transformers page and the book's own site (275) |
| 2 | `FIX-02` Bank page note ends "check whether it has since been finalised" | An editor's to-do is showing to readers |
| 3 | `FIX-03` Ethereum page calls the Yellow Paper "the authority" | Its own repo says it is out of date since 2023 |
| 4 | `FIX-04` Deep Learning note says Nielsen's book site is "HTTP-only" | It now serves HTTPS |
| 5 | `FIX-05` DAO page describes Gitcoin as it was before its 2025 wind-down | Stale description of a listed tool |
| 6 | `FIX-06` ML page lists Géron's 2022 TensorFlow edition only | A PyTorch edition exists |
| 7 | `SITE-05` Transformers and LLM pages share 11 identical rows | The largest overlap on the site |
| 8 | `SITE-07` Recheck all 14 Coursera cost claims | Coursera replaced "audit" with a first-module preview |
| 9 | `CAL-03` Glamsterdam upgrade, tentatively 26 January 2027 | Touches four crypto pages |
| 10 | `CRY-01` No page in the crypto cluster mentions FTX | The Blockchain page promises "the case against" |
| 11 | `SITE-01` Level pills follow three different conventions | Decided in rev. 2: 81 rows to change, listed by the checker |
| 12 | `SITE-03` / `SITE-04` Descriptions and notes have outgrown the contract | Decided in rev. 2: 8 descriptions and 43 notes to trim |

---

## Part A — Corrections

- [x] **FIX-01 · P1 · `large-language-models.html` · Books · *Hands-On Large Language Models***
  The note says "Nearly a thousand illustrations". The Transformers page says "Over 275 custom
  diagrams" for the same book, and `llm-book.com` says "over 275 custom made figures".
  **Action:** correct the LLM page's figure. `[Checked: llm-book.com]`

- [x] **FIX-02 · P1 · `starting-a-new-bank.html` · Papers · FDIC custodial deposit accounts NPR**
  The note ends "Proposed in September 2024 — check whether it has since been finalised." That is
  an instruction to the editor, left in reader-facing text.
  **Action:** establish the rule's status (RIN 3064-AG07, 12 CFR Part 375) from the FDIC's
  Federal Register page and replace the sentence with a dated statement. A search on the review
  date found no final rule, and found separate 2026 FDIC proposals on custodial deposits (the
  brokered-deposit treatment, and removing Part 370) that may deserve a mention.
  `[Checked: no final rule found in a web search; search coverage was thin — confirm at fdic.gov]`

- [x] **FIX-03 · P1 · `ethereum-and-smart-contracts.html` · Papers · Ethereum Yellow Paper**
  The note says "it is the authority when the docs are ambiguous". The Yellow Paper repo's README
  now reads "Repository Currently Outdated": it covers the protocol only up to Shanghai (April
  2023) and points to the Python execution-layer specification as the maintained one.
  **Action:** reword the note to present the Yellow Paper as the historical formal spec (add the
  year to the source line — see `SITE-10`), and add the executable specs as the current authority:
  `ethereum/execution-specs` (rendered at `ethereum.github.io/execution-specs/`) and
  `ethereum/consensus-specs`. `[Checked: ethereum/yellowpaper README]`

- [x] **FIX-04 · P1 · `deep-learning.html` · Books · *Neural Networks and Deep Learning***
  The note ends "Note the site is HTTP-only." `https://neuralnetworksanddeeplearning.com/` now
  returns 200 and the `http://` URL redirects to it.
  **Action:** switch the link to HTTPS and delete that sentence. See `SITE-09` for four more
  links that can move to HTTPS. `[Checked: curl]`

- [x] **FIX-05 · P2 · `crypto-economics-and-daos.html` · Tools · Gitcoin**
  The note describes "quadratic funding running at scale for years … the largest live experiment
  in any mechanism on this page". Gitcoin closed its software arm in 2025: Gitcoin Labs and
  Grants Stack were wound down in May 2025 and Allo went into maintenance mode, while the Grants
  Program itself continues.
  **Action:** update the note to say what Gitcoin is now, and check that the link still lands on
  the grants programme and its published results. Check `wtfisqf.com` (same page, Articles) still
  works as described — it passed the link sweep. `[Checked: The Block, 2025-04-25; Gitcoin
  governance forum "Sunsetting Grants Stack [EoL May 2025]"]`

- [x] **FIX-06 · P2 · `machine-learning.html` · Books · Géron, *Hands-On Machine Learning***
  The page lists the 3rd edition (2022, Keras & TensorFlow). Géron has since published *Hands-On
  Machine Learning with Scikit-Learn and PyTorch* (O'Reilly), with notebooks at
  `github.com/ageron/handson-mlp`. The note's point — "Part I is the reason it's here" — carries
  over, and PyTorch matches what the Deep Learning page tells readers to learn.
  **Action:** lead with the PyTorch edition (verify its year and the O'Reilly URL; the cover image
  uses ISBN 9798341607972) and keep the TensorFlow edition's repo as a note link, or keep both in
  one row. `[Checked: the repo exists and its README names the book; year not confirmed]`

- [ ] **FIX-07 · P2 · `data-structures-and-algorithms.html` · Papers · Hoare, "Quicksort"**
  The note says "Paywalled at the publisher — the abstract is free". OpenAlex reports the article
  as open access (bronze) with a PDF on `academic.oup.com`.
  **Action:** open the article in a browser (OUP blocks scripts) and, if the PDF is free, rewrite
  the note. `[Checked: OpenAlex `doi:10.1093/comjnl/5.1.10`; not confirmed in a browser]`
  **Rev. 3 — open:** still needs a browser (OUP refuses scripts) — `BACKLOG.md`.

- [x] **FIX-08 · P2 · `zero-knowledge-proofs.html` · Courses · Circom**
  "Its docs site was offline in September 2026" reads as a temporary outage. `docs.circom.io`
  still does not resolve (NXDOMAIN) three months later.
  **Action:** drop the dated outage wording and state plainly where the documentation lives now;
  check whether iden3 has published the docs at a new address. `[Checked: dns.google]`

- [x] **FIX-09 · P2 · `ethereum-and-smart-contracts.html` · Books · *Mastering Ethereum***
  The source line reads "Antonopoulos, Wood et al. (2nd edition)" — no publisher or year, and it
  hides the people who wrote the new edition.
  **Action:** name the 2nd-edition authors (Carlo Parisi, Alessandro Mazza and Niccolò Pozzolini,
  with Antonopoulos and Wood), the publisher (O'Reilly) and the year (verify). The repo README
  says the book is CC BY-NC-ND for its first 12 months and CC BY-SA after — worth one clause.
  `[Checked: ethereumbook/ethereumbook README; year not confirmed]`

- [x] **FIX-10 · P2 · `world-models.html` · description and Videos**
  The page mentions Yann LeCun eight times as JEPA's champion but never says that he left Meta
  and founded AMI Labs, a world-model company that raised about $1.03bn in March 2026. The
  2026-12-07 session dropped the `ami labs` search tag because "the page doesn't cover it" —
  which is the gap. **Action:** add one clause to the description or to the LeCun ETH Zurich
  talk's note, with a verified source, then restore the tag.
  `[Checked: TechCrunch, 2026-03-09 and 2026-01-23]`
  **▸ Rev. 2:** the description is 370 words against a 200-word warning line, so the clause goes
  in the note of the LeCun ETH talk, not the description, and that note must stay within 45
  words. Restore the `ami labs` tag only while trimming the card from 113 tag words to the
  80-word ceiling (`SITE-08`).

- [x] **FIX-11 · P3 · `structuralism-and-post-structuralism.html` · Videos · Michael Sugrue**
  The note speaks of him in the present tense ("a professor who takes the ideas seriously").
  Sugrue died on 16 January 2024. `LEARNINGS.md` already has the rule ("People die; descriptions
  say 'is'"). **Action:** recast the sentence. His lecture series was recorded in 1992 for The
  Great Courses; if this lecture is from it (verify), the date is worth giving.
  `[Checked: date of death, New York Times obituary via web search]`

- [x] **FIX-12 · P3 · `generative-ai-beyond-llms.html` · landing-card tags**
  The card's tags include `veo`, but the page never mentions Veo. With Sora shut down, the page
  names no current text-to-video system besides Meta's Movie Gen paper. **Action:** either add a
  verified primary source for a current video model or remove the tag (see `GEN-02`).
  `[Checked: grep]`
  **▸ Rev. 2:** the contract now says a tag names something a row covers. Remove `veo` unless
  `GEN-02` adds a source — and that page is at the 60-row ceiling, so adding one means a cut.

---

## Part B — Refresh calendar

Dated items that will go stale on a known schedule. Each was current on the review date.

- [ ] **CAL-01 · after 2026-12-31 · `large-language-models.html`** — "2025: The year in LLMs"
  (Simon Willison). He has written one every year; the 2026 URL returned 404 on the review date.
  When it exists, replace the row or pair the two.
  **Rev. 3 — open:** not due until the 2026 review appears — `BACKLOG.md`.
- [ ] **CAL-02 · after 2027-01-05 · `genetic-algorithms-and-genetic-programming.html`** —
  *Algorithms for Optimization*: the note says "a second edition is due in January 2027".
  `algorithmsbook.com` gives 5 January 2027 (MIT Press, ISBN 9780262058162). Update the edition,
  year and whether the PDF is still free. `[Checked]`
  **Rev. 3 — open:** not due until 5 January 2027 — `BACKLOG.md`.
- [ ] **CAL-03 · around 2027-01-26 · four crypto pages** — Ethereum's Glamsterdam upgrade
  (enshrined proposer-builder separation, parallel execution, state repricing) is on testnets,
  with mainnet "expected … January 26, 2027 · date not yet confirmed". Once it ships:
  - `ethereum-and-smart-contracts.html`: the forks-timeline note lists upgrades "through …
    Pectra and Fusaka"; check the gas and contract-size statements.
  - `layer-2-and-scaling.html`: the description and the Danksharding note treat Fusaka as latest.
  - `decentralized-finance.html`: the MEV rows describe proposer-builder separation through
    MEV-Boost and relays; ePBS changes that picture.
  - `crypto-economics-and-daos.html`: the Ethereum Research note mentions PBS.
  `[Checked: ethereum.org/roadmap/glamsterdam, page updated 2026-12-02]`
  **Rev. 3 — open:** not due until Glamsterdam ships — `BACKLOG.md`.
- [ ] **CAL-04 · January 2027 · course terms** — rows that name a term:
  - `artificial-intelligence.html`: CS 188 links `/fa26/` (a `/sp27/` page already answers 200);
    CS221 links `/autumn2026/`.
  - `reinforcement-learning.html`: CS234 (Winter 2026), CS 185/285 (Spring 2026), CS224R (Spring
    2026).
  - `computer-vision.html`: CS231n (Spring 2026). `large-language-models.html`: CS336 (Spring
    2026).
  - `world-models.html`: Penn CIS 6280 (Fall 2026) — the note says slides "are posted as the
    semester runs"; the semester has ended.
  Follow `LEARNINGS.md`: prefer the current edition, date it, and date the public videos
  separately.
  **Rev. 3 — open:** not due until the January terms start — `BACKLOG.md`.
- [ ] **CAL-05 · January–February 2027 · `blockchain-and-cryptocurrency.html`** — the Chainalysis
  Crypto Crime Report row is labelled "annual" but links the 2026 introduction. The 2027 URL was
  404 on the review date.
  **Rev. 3 — open:** no evergreen URL exists (Chainalysis's report index returns 404) — `BACKLOG.md`.
- [x] **CAL-06 · around April 2027 · `artificial-intelligence.html` and
  `large-language-models.html`** — the AI page links "The 2026 AI Index Report" at a dated URL;
  the LLM page links the same report at the evergreen `hai.stanford.edu/ai-index`. Use one
  approach on both (evergreen URL, year in the source line). The AI page's "International AI
  Safety Report 2026" needs the same check.
- [ ] **CAL-07 · any refresh · status claims to re-verify**
  - `decentralized-finance.html`, Sky row: "MKR is being upgraded to SKY". `[Lead]`
  - `reinforcement-learning.html`: Murphy's *RL: An Overview* "(2024, revised through 2025)".
  - `world-models.html`: Marble pricing ("paid plans start at $20 a month") and the Genie 4
    access terms.
  - `genetic-algorithms-and-genetic-programming.html`: "Some 19,000 GP references"; TPOT
    "Recently rewritten".
  - `deep-learning.html`: D2L "Adopted at 500 universities".
  - `starting-a-new-bank.html`: "the RBI still licenses no standalone neobanks". `[Lead]`
  **▸ Rev. 2:** this is now golden rule 7 — link annual reports at their evergreen address with
  the year in the source line. Fix the AI page's dated AI Index URL now, without waiting for
  April; `CAL-05` (Chainalysis) follows the same rule if an evergreen address exists.
  **Rev. 3 — open:** done for Sky (status claim removed), Murphy (dated), TPOT (dated), D2L (claim removed), the GP bibliography (19,000 confirmed) and Genie 4; Marble pricing and the RBI claim remain — `BACKLOG.md`.

---

## Part C — Site-wide findings

### SITE-01 · P2 · Level pills follow three conventions — decided

Pilled rows / external rows, in the two sections where pages disagree:

| Convention | Pages | Tools | Further Reading |
|---|---|---|---|
| Pill everything | transformers, blockchain, ethereum, layer-2, zero-knowledge, nfts, daos, defi | all | all |
| Pill neither | artificial-intelligence, deep-learning, llms, computer-vision, gen-ai, rl, ga/gp, world-models | none | none |
| Mixed | machine-learning (Tools 1/3, Further 6/6), dsa (0/4, 6/6), bank (0/5, 4/4), structuralism (—, 5/6), critical-theory (—, 10/11) | | |

The template shows both sections without pills; `CLAUDE.md` calls the pill "optional per row but
encouraged". The memory files describe "no pill" as "the AI-cluster convention", but Transformers
and Machine Learning — both in that cluster — do not follow it.

- [x] **Action — decided in rev. 2.** `CLAUDE.md` now requires a pill on every external row
  except in Tools & Interactive, where none is used. There is no exception for link directories:
  a checker cannot tell a directory from a paper, and an exception it cannot see is how this rule
  drifted. The checker lists the **81 rows** — 44 pills to add (the 42 counted above plus the
  Monoskop row on each humanities page) and 37 to remove from Tools rows. Assign levels by the
  definitions now in `CLAUDE.md`, which are relative to each page's own prerequisites box.

### SITE-02 · P3 · Cross-link rows are in the order the siblings were created

Only one page (GA/GP) lists its cross-links in the landing page's cluster order. Elsewhere each
new sibling was appended last, so on the AI page *Genetic Algorithms* comes before *Computer
Vision* and *Reinforcement Learning*, and on the Blockchain hub *Zero-Knowledge Proofs* comes
after *DAOs*.

- [x] **Action — rule set in rev. 2.** `CLAUDE.md` now says: order cross-link rows as the landing
  page orders their cards. The alternative floated here (prerequisites first) was not adopted,
  because landing-page order is something the checker can verify; it warns on 16 pages.
  Reordering a page's cross-links does not change its `Last updated`.

### SITE-03 · P2 · Descriptions have outgrown the contract — decided

`CLAUDE.md`: "2–4 sentences, plain language". Actual:

| Page | Paragraphs | Sentences (approx.) | Words | First resource at (phone screens, 375px) |
|---|---|---|---|---|
| world-models | 3 | 16 | 370 | 3.4 |
| reinforcement-learning | 3 | 12 | 323 | 3.0 |
| computer-vision | 3 | 12 | 305 | 2.8 |
| deep-learning | 4 | 9 | 269 | 2.7 |
| genetic-algorithms-and-genetic-programming | 3 | 9 | 257 | 2.6 |
| critical-theory | 2 | 7 | 251 | 2.5 |
| *shortest:* transformers / crypto-economics-and-daos | 2 | 5–6 | 136–137 | 1.6–1.7 |

By a rough count only Data Structures and Algorithms (four sentences, 142 words) is within
the stated limit. The long descriptions are good prose, but on a phone a reader
scrolls up to three and a half screens before the first resource, on a site whose purpose is the
resource list.

- [x] **Action — decided in rev. 2.** The contract's limit is two paragraphs and about 180 words;
  the checker warns above 200 words or at a third paragraph. That is **eight pages, not six**:
  the six in the table plus Artificial Intelligence (221 words, three paragraphs) and Layer 2 and
  Scaling (214 words). Trim each. History that is cut from a description usually already lives in
  a row's note (Craik, Tolman, Dyna on World Models; the 1986/1998/2012 dates on Deep Learning).

### SITE-04 · P2 · Notes have drifted from one line to short abstracts — decided

House style: "Notes are one line each — say *why* a resource is worth it."

| Pages | Median note length |
|---|---|
| dsa, transformers, llms, gen-ai, ethereum | 22–25 words |
| most others | 25–30 words |
| critical-theory | 34 |
| reinforcement-learning | 36 |
| world-models | 42 |

Notes over 45 words: world-models 21, reinforcement-learning 10, critical-theory 6,
decentralized-finance 2, layer-2-and-scaling 2, ga/gp 1, bank 1. The long notes tend to summarise
the paper's findings rather than say why to read it — accurate, but it makes the newest pages
twice as long to scan as the oldest. World Models is 27 phone screens.

- [x] **Action — decided in rev. 2.** The limit is one or two sentences and about 35 words; the
  checker warns above 45, which is the same 43 notes. Trim them. The contract now also says what
  a note is not for — "Do not summarise its findings" — and where cost goes (`SITE-21`), so
  reword both in the same pass.

### SITE-05 · P2 · Transformers and LLM pages share 11 rows

Identical URLs appear as full rows on both pages: *Hands-On LLMs*, Raschka's *Build an LLM*,
*Speech and Language Processing*, *Attention Is All You Need*, *The Illustrated Transformer*,
3Blue1Brown ch. 5, Karpathy's *Let's build GPT*, *Zero to Hero*, the Hugging Face LLM Course,
*LLM Visualization* and the Transformer Circuits Thread. That is 11 of the Transformers page's 35
external rows. Later pages adopted "one shared URL per sibling at most" (World Models, RL); these
two predate it.

- [x] **Action:** give each shared resource one home and make the other mention a note link or
  drop it. Suggested split — architecture and mechanism stay on **Transformers** (*Illustrated
  Transformer*, 3Blue1Brown ch. 5, *Let's build GPT*, *LLM Visualization*, Transformer Circuits);
  using and training whole models stays on **LLMs** (*Hands-On LLMs*, Raschka, the HF course,
  SLP3). *Attention Is All You Need* may stay on both — it is the hinge paper and the DL page
  carries it too — but the LLM row could become a note link on the GPT-3 row. *Zero to Hero* is on
  three pages (DL, Transformers, LLMs): keep it on DL, where the note calls it "the best hands-on
  course in the field". Freed slots are an opportunity for `TRF-01` and `LLM-02`.
  **▸ Rev. 2:** "one home per resource" is now in the contract (*Adding a topic*, step 1), with
  the hinge-work exception this item assumed. `--report` lists all 20 URLs that are rows on more
  than one page. Besides the 11 here they are the overlaps listed under *Deliberate choices* and
  a few single shared rows (ViT on Computer Vision and Transformers, CLIP on Computer Vision and
  Generative AI, the NYU course on Deep Learning and World Models). For each, either make one a
  note link or make sure both notes say what that page takes from the work.

### SITE-06 · P3 · The same resource is described differently on different pages

| Resource | Disagreement |
|---|---|
| *Speech and Language Processing* | Advanced (Transformers) vs Intermediate (LLMs); "3rd ed., draft" vs "3rd ed. draft" |
| Hugging Face LLM Course | Beginner (Transformers) vs Intermediate (LLMs); "Hugging Face LLM Course" vs "The Hugging Face LLM Course" |
| Sutton & Barto | Advanced (AI) vs Intermediate (RL); "Richard Sutton & Andrew Barto" vs "Richard S. Sutton & Andrew G. Barto" |
| Spinning Up in Deep RL | Advanced (AI) vs Intermediate (RL) |
| *Understanding Deep Learning* | "Simon J.D. Prince" vs "Simon J. D. Prince" |
| *LLM Visualization*, Transformer Circuits | pilled on Transformers, unpilled on LLMs (part of `SITE-01`) |
| 3Blue1Brown ch. 5 | "(Ch. 5)" vs "(Deep Learning Chapter 5)" |
| AI Index | dated URL (AI) vs evergreen URL (LLMs) — see `CAL-06` |

- [x] **Action:** pick one title, source line and level per resource. A level may legitimately
  differ by page context, but then the notes should say why; otherwise align them.
  **▸ Rev. 2:** the contract now says a resource on two pages keeps one level unless the pages'
  prerequisites differ. `--report` flags the mismatches: six by level, five by title.

### SITE-07 · P2 · Recheck every Coursera cost claim

Coursera has replaced the audit option with a free preview of the first module on most courses,
and merged with Udemy in May 2026. Per-course access varies, so each row needs a look at its
enrolment page. `[Checked: Coursera blog "Introducing Coursera's new course preview experience";
per-course status not checked except where noted]`

- [x] `blockchain-and-cryptocurrency.html` — *Bitcoin and Cryptocurrency Technologies*: "free to
  audit".
- [x] `decentralized-finance.html` — *Decentralized Finance Infrastructure*: "Free to audit"
  (Courses) and "free companion course" (Books note).
- [x] `generative-ai-beyond-llms.html` — GANs Specialization: "free to audit".
- [x] `structuralism-and-post-structuralism.html` — *The Modern and the Postmodern*: "Free to
  audit".
- [x] `artificial-intelligence.html` — PGM Specialization: "Free to enrol; graded work and
  certificates are paid".
- [x] `machine-learning.html` — *Machine Learning in Production*: "Free to enrol"; Machine
  Learning Specialization: "Paid subscription".
- [x] `deep-learning.html` — Deep Learning Specialization: "Paid subscription with no free audit".
- [x] `reinforcement-learning.html` — RL Specialization: "no free audit".
- [x] `starting-a-new-bank.html` — Fintech Specialization: "cannot be audited free".
- [x] `data-structures-and-algorithms.html` — Algorithms Specialization: "Paid". *Algorithms,
  Part I / II*: "Free in full" — **still true** for Part I (`[Checked]`: the course FAQ says "All
  features of this course are available for free"); confirm Part II.

**▸ Rev. 2:** use the contract's access wording (`CLAUDE.md`, *A resource row*): `Free.` · `First
module free; the rest is paid.` · `Paid.`

### SITE-08 · P2 · Search tags that lead to a page with nothing on the subject

The landing-card tags were compared with each page's text. Synonyms and acronyms are fine; the
entries below are subjects a searcher would expect to find and will not. Each one is either a gap
to fill (cross-referenced) or a tag to remove.

| Page | Tags with no matching content | See |
|---|---|---|
| deep-learning | `double descent`, `transfer learning`, `fine-tuning` | `DL-02` |
| machine-learning | `clustering`, `svm` | `ML-03` |
| large-language-models | `function calling`, `vector search`, `context window`, `peft` | `LLM-02` |
| generative-ai-beyond-llms | `veo`, `midjourney`, `flux`, `imagen`, `dreambooth`, `lora`, `inpainting`, `upscaling`, `deepfakes` | `GEN-02`, `GEN-03` |
| ethereum-and-smart-contracts | `remix`, `vyper`, `viem`, `wagmi`, `web3js`, `slither`, `proxy`, `delegatecall` | `ETH-03` |
| layer-2-and-scaling | `scroll`, `linea`, `polygon`, `based rollup` (one passing mention) | `L2-02` |
| zero-knowledge-proofs | `kzg`, `ceremony`, `powers of tau`, `cairo`, `tornado`, `mixer` | `ZK-01`, `ZK-02` |
| nfts-and-digital-ownership | `cryptopunks`, `bored ape`, `pfp`, `blur`, `fxhash` | `NFT-02` |
| crypto-economics-and-daos | `retroactive funding`, `retropgf`, `constitutiondao`, `vecrv` | `DAO-03` |
| decentralized-finance | `balancer`, `yield farming`, `tvl` | `DEFI-02` |
| starting-a-new-bank | `upi`, `core banking`, `unit economics` (tagged, no resource) | `BANK-03` |
| structuralism-and-post-structuralism | `jakobson`, `differance`, `logocentrism` | `STR-02` |
| artificial-intelligence | `pddl`, `deep blue`, `gofai`, `agi` | `AI-01` |
| transformers | `chinchilla`, `scaling laws` — the papers are on the **LLM** page, whose card lacks both tags | move the tags |

- [x] **Action:** work through the table. Where the cross-referenced item adds a resource, keep
  the tag; otherwise delete it.
- [x] Move `scaling laws` and `chinchilla` from the Transformers card to the LLM card (or add them
  to both).

**▸ Rev. 2:** three things changed.
1. The tag rule is now in the contract — a tag is another name for the topic, or the name of
   something a row covers — so each entry in the table is a breach, not a judgement call.
2. There is a ceiling of about 80 tag words, and **seven cards are over it**: World Models 113,
   Reinforcement Learning 109, Computer Vision 102, Critical Theory 101, Deep Learning 98, GA/GP
   98, Structuralism 88. Removing unused and repeated words (`SITE-23`) should be enough.
3. The search filter now matches a query of three characters or fewer at the start of a word.
   `ai` returns 6 cards instead of 16, so no card needs its acronyms pruned to make search usable.

`--report` reproduces the table.

### SITE-09 · P3 · Five `http://` links can move to HTTPS

`[Checked: curl, 2026-12-15]` — the HTTPS URL returned 200 with the same content, or the HTTP URL
redirects to it:

- [x] `deep-learning.html` — `neuralnetworksanddeeplearning.com` (and remove "HTTP-only",
  `FIX-04`).
- [x] `artificial-intelligence.html` — `www-formal.stanford.edu/jmc/history/dartmouth/…` and
  `www.masfoundations.org`.
- [x] `genetic-algorithms-and-genetic-programming.html` —
  `www.genetic-programming.com/jkpdf/ijcai1989.pdf` and `gpbib.cs.ucl.ac.uk`.

Left alone: `incompleteideas.net` (four links), `yann.lecun.com`, `gp-field-guide.org.uk`,
`scholarpedia.org` and `joschu.net` did not connect over HTTPS from the review environment. That
is not proof they are HTTP-only (`LEARNINGS.md`: a host can refuse this environment) — try them
in a browser. The Deep Learning page's "HTTP-only host" remark on the LeCun PDF should be
re-tested at the same time.

### SITE-10 · P3 · Source lines without a year or publisher

`CLAUDE.md`'s row shape is "Author / Publisher / Year". Rows in Books and Papers that lack the
year (living documentation is exempt):

- [x] `ethereum-and-smart-contracts.html` — *Mastering Ethereum* (`FIX-09`); Yellow Paper (2014).
- [x] `starting-a-new-bank.html` — *The Bankers' New Clothes* (new and expanded edition — verify
  the year); *Payments Systems in the U.S.* ("3rd ed.", no year).
- [ ] `zero-knowledge-proofs.html` — *The MoonMath Manual*.
  **Rev. 3 — open:** no date on the publisher page — `BACKLOG.md`.
- [ ] `data-structures-and-algorithms.html` — *Open Data Structures*.
  **Rev. 3 — open:** no date on the site — `BACKLOG.md`.
- [x] `deep-learning.html` — *Dive into Deep Learning* (publisher given, year missing).
- [x] `transformers.html`, `large-language-models.html` — *Speech and Language Processing*: give
  the draft's release date, since the note sells it as "steadily rewritten".
- [x] `layer-2-and-scaling.html` — the Devconnect talk in Videos has no year; the note says "the
  current state of the scaling roadmap", which only holds if the reader knows when.
- [x] `ethereum-and-smart-contracts.html` — the Devcon SEA talk likewise.

**▸ Rev. 2:** the format is now fixed in the contract — `— Author(s), Publisher or Venue (Year)`,
edition in the title, translator in the source line; only living documentation may omit the year.

### SITE-11 · P3 · Cost flags

`CLAUDE.md` rule 4: say when a resource costs money.

- [x] `data-structures-and-algorithms.html` — *Grokking Algorithms*, *The Algorithm Design Manual*
  and *Introduction to Algorithms* are paid books with no cost flag (the other four books on the
  page have one).
- [x] ~~The flag's position varies: first word on newer pages ("Paid. The gentlest full book…"),
  last on older ones ("… Paid."). Pick one position site-wide.~~ **Rev. 2:** decided — last. The
  work is `SITE-21`.
- [ ] Five rows say "Paywalled on JSTOR" (four on Critical Theory, one on Structuralism). JSTOR
  lets a free personal account read a monthly allowance of articles online. If that still holds
  for these journals, say so — the contract's wording for it is `Free with registration.` `[Lead]`
  **Rev. 3 — open:** JSTOR refuses scripts — `BACKLOG.md`.

### SITE-12 · P3 · Spelling

The site writes British English almost everywhere ("optimisation", "normalisation", "licence").
Exceptions in running prose: `data-structures-and-algorithms.html` ("organizing", "optimizing",
"amortized"), `transformers.html` ("reorganized", "visualizations") and `starting-a-new-bank.html`
("productized", "authorizations").

- [x] **Action:** align the three pages. Leave titles, quotations and product names as published
  ("Decentralized Finance", "Specialization", "tokenizer").
  **▸ Rev. 2:** British spelling in running prose is now in the contract (*Editorial standards*).

### SITE-13 · P3 · Source concentration in the crypto cluster

Counting title links and note links: `ethereum.org` 23 and `vitalik.eth.limo` 15 across the
cluster. Four of the six articles on Layer 2 are by Vitalik Buterin, four of eight on DAOs, four
of nine on Zero-Knowledge Proofs; eight of the Ethereum page's links go to `ethereum.org`.
Buterin is a primary source and often the best explainer, and the pages do carry critics (BIS,
Diehl, White, Olson). Still, a reader gets one voice on rollup design and on governance.

- [x] **Action:** when filling the gaps listed for those pages, prefer other authors. Leads are
  given under `L2-01`, `DAO-01` and `ZK-03`.

### SITE-14 · P3 · Thin sections

Not a reason to pad — but these sections are thin enough that one strong, verified addition
would change the page:

| Section | Pages |
|---|---|
| Videos: 1 row | decentralized-finance, layer-2-and-scaling, nfts-and-digital-ownership, crypto-economics-and-daos |
| Books: 1 row | ethereum-and-smart-contracts, decentralized-finance, layer-2-and-scaling, nfts-and-digital-ownership |
| Papers 3, Articles 3, Videos 2 | data-structures-and-algorithms |
| Books: 2 rows, one of them a single chapter | world-models |

### SITE-15 · P2 · 👤 Long pages have no in-page navigation

At 375px the pages run from 10 screens (NFTs, DAOs) to 27 (World Models); eight run to 20 or
more. Sections are flat lists: Generative AI's Papers section has 28 rows, World Models' 21,
Computer
Vision's 17. Section headings have no `id`, so nothing can link to "Videos", and a reader who
wants courses scrolls past every paper.

- [x] **Action (after decision D-3):** add `id`s to the seven section headings in the template and
  a one-line jump list under the description (plain anchors, no JavaScript). Update the template,
  `styles.css`, `ARCHITECTURE.md` and the checker together, then backfill 21 pages.
  **Rev. 3 — done 2026-12-16** after the owner approved `D-3`: the ids sit on each `<section>`;
  check 19 keeps the jump list in step with the sections.
- [x] Separately, consider lightweight thread labels inside the three longest Papers sections.
  The notes already narrate the grouping ("the other branch", "the JEPA recipe", "the sceptical
  answer"); a reader skimming titles cannot see it.
  **Rev. 3 — closed without change:** superseded by `SITE-20`, which regrouped the sections instead.

**▸ Rev. 2:** the contract now has a size ceiling — about 15 rows a section and 60 a page — so the
three long Papers sections are warnings in their own right; `SITE-20` replaces the thread-label
idea with a regrouping. In-page navigation is still the owner's decision (`BACKLOG.md`).

### SITE-16 · P2 · Prerequisite boxes name sibling pages but do not link them — decided

Seven prerequisite boxes point at another page in prose (ten mentions in all) — "the deep
learning page covers that", "see the Ethereum page below", "the RL page covers them" — and the
reader must scroll to the end of Further Reading to find the link. When this was written the
cross-link rules in `CLAUDE.md` allowed internal links only in that last section.

- [x] **Action — decided in rev. 2.** `CLAUDE.md` now allows a bare-filename, same-tab link to a
  sibling inside the prerequisites box, provided that sibling also has a cross-link row; the
  checker enforces the proviso. All ten mentions qualify. Link them on Computer Vision, DeFi,
  Deep Learning, Ethereum, NFTs, RL and World Models. These edits do not change `Last updated`.

### SITE-17 · P3 · Open items carried over from earlier sessions

Still unresolved; listed so they are not lost. All need a real browser.

- [ ] `structuralism-and-post-structuralism.html` — JHU handle `1774.2/66902` (Derrida
  recordings).
- [ ] `computer-vision.html` — the ImageNet CVPR 2009 PDF on `image-net.org` (ERROR again today).
- [ ] `starting-a-new-bank.html` — the OCC de novo chartering link (redirects scripts to
  `occ.treas.gov`'s home page; WARN again today).
- [ ] `critical-theory.html` — a publisher or library page for Horkheimer's *Critical Theory:
  Selected Essays*; and confirm Peter Gordon's 2019 Adorno Lectures are in English.
- [ ] Two links fail in every sweep for known reasons: the Sokal page on `physics.nyu.edu`
  (certificate chain) and `image-net.org`. `LEARNINGS.md` says to "link an equivalent that
  verifies … rather than adding a known `ERROR`". Either find equivalents or record these two as
  accepted exceptions so the rule and the pages agree.

**▸ Rev. 2:** all five are now tracked in `BACKLOG.md` (*Needs a real browser*, and the owner
decision on the two standing ERROR links). Tick them there, not here.

### SITE-18 · P3 · Meta descriptions and docs

- [x] The two humanities pages open their meta description with "Curated resources for studying
  …"; the other nineteen describe the topic first and end "plus curated books, papers …". Align.
- [x] `README.md` still says "A sample topic, **Transformers**, ships as a reference example.
  Feel free to delete it once you've added your own." — stale with 21 pages. **Done in rev. 2.**
  - [ ] The "Live site" line is still a placeholder; only the owner knows the URL.
  **Rev. 3 — open:** only the owner knows the URL — `BACKLOG.md`.
- [x] `ARCHITECTURE.md`, *Conventions*: "see *Landing page card order* below" — that section is
  above it. **Done in rev. 2.**

### SITE-19 · P3 · One course, one row — and where documentation goes *(new in rev. 2)*

The contract now says a course gets one row — in Courses if the row links the course's own site,
with the recordings linked from the note; in Videos if it links only a lecture playlist; never
both. It also says reference documentation for something you use belongs in Tools.

- [x] `artificial-intelligence.html` — CS 188 is a row in Videos (the YouTube channel) and a row
  in Courses. Keep the Courses row and link the recordings from its note.
- [x] `deep-learning.html` — CS231n is the lecture playlist in Videos and the course notes in
  Courses: one row. *Neural Networks: Zero to Hero* links the course page, so it belongs in
  Courses (it is there on the two other pages that list it — see `SITE-05`).
- [x] `large-language-models.html` — CS336 is in Videos (the 2026 lectures) and in Courses.
- [x] `data-structures-and-algorithms.html` — MIT 6.006: already `DSA-02`.
- [x] `zero-knowledge-proofs.html` — *Noir Documentation* and *Circom* are in Courses. Both are
  reference material for a language: move them to Tools, where they lose their pills.
- [x] `ethereum-and-smart-contracts.html` — *Solidity Documentation* is in Papers; as a language
  reference it belongs in Tools. *Ethereum Developer Documentation* may stay — "a project's own
  maintained account of how it works" is a primary reference under the new rule.
- [x] `machine-learning.html` — *scikit-learn User Guide* is in Courses, and its note argues it is
  "a genuine textbook". A judgement call: move it to Tools, or keep it and let the note say why.

Each merge frees a slot in a Videos or Courses section; recheck `SITE-14` afterwards.

### SITE-20 · P2 · Three sections are over the new ceiling *(new in rev. 2)*

The contract caps a section at about 15 rows, and the checker warns on three. This turns
`SITE-15`'s remark about flat lists into something to fix, and the contract says where the
overflow goes: Further Reading is "by purpose, not format" — whatever lies beyond the main arc.

- [x] `generative-ai-beyond-llms.html` — **Papers 28.** Keep the method lineage in Papers (VAE,
  GAN, VQ-VAE, the diffusion line, guidance, flow matching, latent diffusion, DiT) and move the
  modality branches — audio (3 rows), video (2), 3D (4) — to Further Reading. That leaves 19.
  CLIP is also a row on the Computer Vision page (one home), and the GPT-4o system card and
  ControlNet are candidates for note links. The page is also exactly at the 60-row ceiling.
  **Rev. 3, later:** the owner raised this page's ceiling (75 a page, 30 in Papers), so ControlNet
  and the audio, video and 3D papers are back in Papers; the four note links stay.
- [x] `world-models.html` — **Papers 21.** Its four threads are reinforcement learning (9 rows),
  simulators (5), JEPA (3) and the LLM debate (4). Moving the debate thread to Further Reading
  leaves 17; two of the simulator or robot papers can become note links.
- [x] `computer-vision.html` — **Papers 17,** two over. The 2025 pair (VGGT, LLaVA) or the two
  history rows are the candidates.

If the owner would rather keep long Papers sections, raise `SECTION_MAX_ROWS` in
`tests/check_site.py` and the figure in `CLAUDE.md` together; the ceiling is listed in
`BACKLOG.md` as reversible.

### SITE-21 · P3 · Access wording now has a fixed form *(new in rev. 2)*

The contract puts cost in a final short sentence, in set words (`Paid.` · `Free online; print is
paid.` · `Paywalled; free copy: <link>.` · `Metered paywall.` · `Free with registration.` · `First
module free; the rest is paid.`), and reserves `Free.` for things a reader would expect to pay
for. Today 8 notes open with "Paid." (Computer Vision 3, RL 2, World Models 2, Deep Learning 1)
and 51 open with "Free" (Deep Learning 11, Computer Vision 5, Generative AI 5, AI 4, Transformers
4, and others) — many of those as part of the sentence rather than as a flag.

- [x] **Action:** no sweep. Bring a page into line when it is refreshed, and reword cost while
  trimming the 43 long notes for `SITE-04`. New and changed rows use the new form from now on.

### SITE-22 · P3 · Tools source lines *(new in rev. 2)*

The contract's form for a tool is `— Maker, what it is`. The 93 Tools rows follow three habits:
the maker alone on the crypto pages ("— Uniswap Labs"), the description alone on several AI pages
and the bank page ("— in-browser, no setup"), and both on the rest.

- [x] **Action:** fix a page's Tools rows when it is refreshed, together with the pill removal in
  `SITE-01`, which touches the same rows on nine pages.

### SITE-23 · P3 · Tag words that repeat the card's own text *(new in rev. 2)*

The filter searches a card's title and description as well as its tags, and the contract now
says not to repeat them. About 120 tag words do, on every card — `artificial intelligence` and
`reinforcement learning` on the AI card, for instance, both of which are in its visible text.

- [x] **Action:** remove them when working `SITE-08`. On the seven cards over the 80-word ceiling
  this is the cheapest cut.

---

## Part D — Page by page

Order follows the landing page. Each page gets a one-line verdict, then items. "Candidates" are
`[Lead]` unless marked.

### AI & machine learning

#### `artificial-intelligence.html` — updated 2026-12-07 · 44 external rows

Strong map of the field with honest notes. The Papers section does not match the page's own
description.

- [x] **AI-01 · P2 · Papers do not cover "the classical core".** The description promises search,
  logic, planning and probabilistic reasoning, but the nine papers are Turing, Dartmouth, Brooks,
  three DeepMind *Nature* papers, and three essays on safety and measurement. Nothing primary on
  search, symbolic AI or knowledge representation. Candidates: Hart, Nilsson & Raphael (1968) on
  A\*; Newell & Simon's 1976 Turing lecture "Computer Science as Empirical Inquiry: Symbols and
  Search"; McCarthy's "Programs with Common Sense" (1959); Searle's "Minds, Brains, and Programs"
  (1980), currently reachable only through the SEP entry; Campbell, Hoane & Hsu on Deep Blue
  (2002) — the card is tagged `deep blue`.
- [ ] **AI-02 · P2 · 👤 Six safety rows on a page that calls itself "the map".** Three of eleven
  books (*Human Compatible*, *The Alignment Problem*, Hendrycks), plus *Concrete Problems*,
  Russell's TED talk and the International AI Safety Report. They are good rows, but they are a
  topic of their own: "AI Safety" is already on the new-topic backlog (see `NEW-01`). If that page
  is created, move most of them and leave one pointer here.
  **Rev. 3 — open:** owner decision `D-6` — `BACKLOG.md`.
- [x] **AI-03 · P3.** Udacity's *Intro to Artificial Intelligence* (2011): "Free to audit" —
  confirm the course is still open and free; the URL answered 200. `[Lead]`
- [x] **AI-04 · P3.** Nothing addresses the present argument about what current systems amount
  to, beyond Mitchell (2021) and Chollet (2019). One recent, sober essay would bring the
  "how it all got here" thread up to date. Candidate: Narayanan & Kapoor, "AI as Normal
  Technology" (2025).
- [ ] See `CAL-04` (CS 188, CS221), `CAL-06` (AI Index), `SITE-09` (two HTTPS upgrades),
  `SITE-19` (CS 188 is listed twice).

#### `machine-learning.html` — updated 2026-09-27 · 39 external rows

Clear scope (classical, tabular, production) and it keeps to it. The oldest AI-cluster page not
touched since September.

- [x] **ML-01 · P2.** Géron — see `FIX-06`.
- [x] **ML-02 · P3.** TabPFN (2025) is presented as "the first serious challenge" to boosted
  trees. Check what has happened since: later TabPFN versions and independent benchmarks such as
  TabArena. A one-clause update keeps the pairing with Grinsztajn et al. honest. `[Lead]`
- [x] **ML-03 · P2 · Unsupervised learning has one row.** The card's tags promise `unsupervised`
  and `clustering`; the page has only the t-SNE article. Candidates: Google
  PAIR's "Understanding UMAP"; scikit-learn's clustering guide as a note link on the User Guide
  row.
- [x] **ML-04 · P3 · Videos (3).** The only full course is CS229 from 2018. Candidates: a newer
  CS229 recording; Kilian Weinberger's Cornell CS4780 lectures.
- [x] **ML-05 · P3.** Feature engineering is named in the description ("building features that
  carry signal") but only a Kaggle note link covers it. Candidate: Kuhn & Johnson, *Feature
  Engineering and Selection* (free online).
- [x] **ML-06 · P3.** *Made With ML*: confirm the course is still maintained and who runs it now.
  `[Lead]`

#### `deep-learning.html` — updated 2026-12-07 · 47 external rows

The best-ordered page on the site. Four description paragraphs (`SITE-03`).

- [x] **DL-01 · P2.** HTTPS and the "HTTP-only" notes — `FIX-04`, `SITE-09`.
- [x] **DL-02 · P2 · Tagged but absent.** The card is tagged `double descent`, `transfer learning`
  and `fine-tuning`; none has a resource. Candidates: Nakkiran et al., "Deep Double Descent"
  (2019), which pairs naturally with the Zhang et al. generalisation paper already listed; a
  transfer-learning tutorial as a note link on the PyTorch row.
- [x] **DL-03 · P3.** The Adam note says it is "the optimiser you will use by default". In
  practice that is AdamW; a note link to Loshchilov & Hutter's "Decoupled Weight Decay
  Regularization" would make the sentence true.
- [ ] **DL-04 · P3.** The LSTM paper links a semester-scoped course copy
  (`deeplearning.cs.cmu.edu/F23/…`), the kind of URL `LEARNINGS.md` warns will rot. Look for a
  copy hosted by the authors (Hochreiter's group at JKU Linz hosts one; it did not connect from
  the review environment).
  **Rev. 3 — open:** no author-hosted copy verified (JKU unreachable, OpenAlex lists none) — `BACKLOG.md`.
- [x] **DL-05 · P3.** The sequence thread jumps from LSTM (1997) to *Attention Is All You Need*
  (2017). Sequence-to-sequence learning (Sutskever, Vinyals & Le, 2014) is the missing step;
  Bahdanau attention is on the Transformers page, so a note link may be enough.

#### `transformers.html` — updated 2026-09-26 · 35 external rows

Tight and well argued; the "what a 2026 model actually does" promise is carried mostly by one
2025 article.

- [x] **TRF-01 · P2.** After de-duplicating with the LLM page (`SITE-05`), use the room for the
  architecture itself. Candidates: 3Blue1Brown ch. 7 (how MLP layers store facts) to complete the
  two chapters already listed; a tokenisation/BPE primary source if Karpathy's tokenizer video
  stays on the LLM page; Lilian Weng's "Attention? Attention!" as the pre-2017 history beside
  Bahdanau.
- [x] **TRF-02 · P3.** "The Big LLM Architecture Comparison … (2025, updated since)" — confirm the
  last update and whether Raschka has published a successor.
- [x] **TRF-03 · P3.** Videos has three rows, two of them on both pages. If they move, the section
  needs a lecture-length item; the CS224N transformer lecture is a candidate.
- [x] Spelling (`SITE-12`); move the `chinchilla` / `scaling laws` tags (`SITE-08`).

#### `large-language-models.html` — updated 2026-12-07 · 55 external rows

Covers the whole arc from pretraining to shipping. Strongest on post-training; thinnest on
retrieval and evaluation.

- [x] **LLM-01 · P1.** *Hands-On LLMs* figure count — `FIX-01`.
- [x] **LLM-02 · P2 · Named in the description, thin in the list.** The description says the
  engineering problem is now "prompting, retrieval, tool use, evaluation and cost".
  - Retrieval: only the 2020 RAG paper. Candidate: Vicki Boykis, *What are embeddings* (free).
  - Evaluation: one blog post, plus Arena. No benchmark is listed as a resource although the card
    is tagged `benchmarks`. Candidates: SWE-bench (Jimenez et al., 2024); METR's long-task
    measurements (2025).
  - Context and tools: MCP is listed; nothing on context management. Candidate: Anthropic's
    "Effective context engineering for AI agents" (2025), beside "Building Effective AI Agents".
  - Quantisation is tagged and covered only inside Labonne's course. Candidate: Grootendorst's
    "A Visual Guide to Quantization".
- [x] **LLM-03 · P3.** *ChatGPT Prompt Engineering for Developers* (2023): the note already
  apologises for its age. With Anthropic's interactive tutorial and the DAIR guide on the page it
  is the weakest row; consider retiring it.
- [x] **LLM-04 · P3.** Interpretability is one row (Transformer Circuits). Candidate: "On the
  Biology of a Large Language Model" (Anthropic, 2025) as a note link. See also `NEW-02`.
- [ ] See `CAL-01` (Willison), `CAL-04` (CS336), `CAL-06` (AI Index), `SITE-05`, `SITE-19` (CS336 is
  listed twice).
  **▸ Rev. 2:** Papers is at the 15-row ceiling. Put the benchmark papers in Further Reading, or
  free a slot first — `SITE-05` turns the *Attention Is All You Need* row into a note link.

#### `computer-vision.html` — updated 2026-12-07 · 55 external rows

Balanced between geometry and recognition, which most lists are not. Few issues.

- [x] **CV-01 · P3.** The card is tagged `depth estimation`, and the description stresses depth,
  but no row is about monocular depth. Candidate: the Depth Anything papers (2024).
- [x] **CV-02 · P3.** Detection after 2020: DETR is the last detector listed; the YOLO row is the
  2016 original and the Ultralytics tool carries the rest. A note on what practitioners deploy now
  (real-time DETR variants, current YOLO) would connect paper to tool. `[Lead]`
- [ ] **CV-03 · P3.** ImageNet PDF — `SITE-17`. Papers is two rows over the ceiling — `SITE-20`.
  **Rev. 3 — open:** the PDF still needs a browser; the ceiling half is done (`SITE-20`).
- [ ] See `CAL-04` (CS231n).

#### `generative-ai-beyond-llms.html` — updated 2026-12-07 · 60 external rows

The most complete paper trail on the site, and the most Advanced-heavy: 30 Advanced rows against
6 Beginner. Papers has 28 rows in one list (`SITE-15`).

- [x] **GEN-01 · P2 · Fast sampling is missing.** The page explains why diffusion is slow (DDPM,
  DDIM) but not how production models became one- to four-step. Candidates: Consistency Models
  (Song et al., 2023); a distillation paper such as Adversarial Diffusion Distillation. Weng's
  post is the only place "consistency models" appears.
- [x] **GEN-02 · P2 · Video after Sora.** The DiT note now records Sora's shutdown; the page's
  newest video source is Movie Gen (2024). The card is tagged `veo`. Add one verified primary
  source for a current video model, or say in a note where the frontier moved. `[Lead]`
- [x] **GEN-03 · P3 · Tagged but absent.** `dreambooth`, `lora`, `inpainting`: personalising and
  editing a model has no row (ControlNet is the nearest). Candidates: DreamBooth (2022), or the
  Diffusers training docs as a note link. `deepfakes`: only C2PA touches it; a detection or
  watermarking source (e.g. SynthID) would complete the provenance thread.
- [x] **GEN-04 · P3.** The Berkeley CS294-158 row is Spring 2024 on a Google Sites URL — check for
  a newer offering.
- [x] **GEN-05 · P3 · Level balance.** Only six Beginner rows, three of them videos. Not a
  defect — but the prereq box could say plainly that most of the page is graduate-level.
  **▸ Rev. 2 (applies to `GEN-01` to `GEN-03`):** the page is at the 60-row ceiling and Papers
  has 28 rows against 15. Do `SITE-20` first; after it, each addition here still needs a cut.

#### `world-models.html` — updated 2026-12-07 · 54 external rows

The most carefully sourced page. Its problem is length (`SITE-03`, `SITE-04`): 370-word
description, 21 notes over 45 words, 27 phone screens.

- [x] **WM-01 · P2.** LeCun and AMI Labs — `FIX-10`.
- [x] **WM-02 · P2.** Trim notes that restate abstracts. The longest are Dyna (59 words),
  LeWorldModel (58), Ha & Schmidhuber (57), Kang et al. (57), Vafa et al. (57) and MuZero (56).
  Typical of what can go: LeWorldModel's loss-term, parameter and speed-up figures; TD-MPC2's
  task and parameter counts; V-JEPA 2's hours of video. Keep the one fact that says why the
  paper matters.
- [x] **WM-03 · P3.** Papers (21) follows four threads — RL, simulators, JEPA, the LLM debate —
  that only the notes reveal. See the second action under `SITE-15`.
- [ ] See `CAL-04` (Penn CIS 6280), `CAL-07` (Marble pricing, Genie access).
  **▸ Rev. 2:** superseded by `SITE-20`, which regroups the section instead of labelling it.

#### `reinforcement-learning.html` — updated 2026-12-07 · 51 external rows

Excellent coverage, including the evaluation and reward-design pitfalls most lists omit.

- [x] **RL-01 · P3.** Ten notes over 45 words (`SITE-04`). The longest are Christiano et al.
  (57 words), Sutton & Barto (54), DeepSeekMath (54) and TD-Gammon (53).
- [x] **RL-02 · P3.** The Hugging Face course note says it is "in low-maintenance mode" with broken
  leaderboards. Check whether that is still so; if it has decayed further, demote it below
  Spinning Up.
- [ ] See `CAL-04` (three course terms), `SITE-07` (Coursera), `SITE-09` (HTTP links to retest).

#### `genetic-algorithms-and-genetic-programming.html` — updated 2026-09-27 · 53 external rows

Thorough and well balanced by level (15 Beginner). Few issues.

- [x] **GA-01 · P3.** The LLM-guided thread stops at AlphaEvolve's 2025 announcement and
  ShinkaEvolve. Check for the follow-up work on mathematical discovery with AlphaEvolve
  (Georgiev, Gómez-Serrano, Tao & Wagner, late 2025) and for open reimplementations. `[Lead]`
- [ ] **GA-02 · P3 · 👤.** The carried-over question of retitling or splitting the page stands.
  The editor's view: keep one page. The description treats GP as the GA loop applied to
  programs, and the neuroevolution and LLM-guided threads need both halves.
  **Rev. 3 — open:** owner decision — `BACKLOG.md`.
- [ ] See `CAL-02` (*Algorithms for Optimization*), `SITE-09` (two HTTPS upgrades).
  **▸ Rev. 2:** slugs are now permanent (`CLAUDE.md`), so a split would add pages beside this
  one rather than replace it. Tracked in `BACKLOG.md`.

### Crypto & blockchain

- [x] **CRY-01 · P2 · FTX is not mentioned anywhere in the cluster.** The Blockchain page
  promises "the builders' case and the critics' case honestly", its card is tagged
  `exchange cex custody … scam`, and the description says the industry "has an ugly track
  record" — yet the largest failure in the field's history (November 2022) has no row, and no
  book on any of the seven pages is by a critic. Candidates for the Blockchain page: Zeke Faux,
  *Number Go Up* (2023); a primary document from the bankruptcy or the trial.
- [x] **CRY-02 · P3 · Regulation is split across pages without pointers.** MiCA and the 2024 ETF
  statement are on Blockchain; the GENIUS Act is on DeFi; Ooki DAO is on DAOs; the USPTO/USCO
  report is on NFTs. Each fits its page, but the Blockchain page — the hub — reads as if US
  regulation stopped in January 2024. Add a note link from its regulation rows to the GENIUS Act
  row, and check the status of US market-structure legislation. `[Lead]`

#### `blockchain-and-cryptocurrency.html` — updated 2026-09-25 · 31 external rows

A fair-minded hub page. Oldest in the cluster.

- [x] **BLK-01 · P2.** Critics in Books; FTX — `CRY-01`.
- [x] **BLK-02 · P3 · Courses (2).** Candidates: MIT MAS.S62 *Cryptocurrency Engineering and
  Design* (OCW, 2018). Tim Roughgarden's *Foundations of Blockchains* is on the DAO page and
  could be note-linked here.
- [x] **BLK-03 · P3.** The description says "proof of work burns electricity" and no row lets a
  reader see how much. Candidate: the Cambridge Bitcoin Electricity Consumption Index, in Tools.
  **Rev. 3 — closed without change:** CBECI's page is rendered client-side and could not be verified from here; not added.
- [x] **BLK-04 · P3 · Papers.** The academic view of Bitcoin is carried by the Princeton book
  alone. Candidate: Bonneau et al., "SoK: Research Perspectives and Challenges for Bitcoin and
  Cryptocurrencies" (2015). Eyal & Sirer's selfish-mining paper is on the DAO page; a note link
  from the consensus rows would connect them.
  **Rev. 3 — closed without change:** the authors' copy of the SoK was unreachable from here; not added.
- [ ] See `CAL-05` (Chainalysis), `SITE-07` (Coursera), `SITE-01` (pilled Tools rows).

#### `ethereum-and-smart-contracts.html` — updated 2026-09-25 · 32 external rows

Security treated as part of the subject, which is right. Needs the most factual maintenance in
the cluster.

- [x] **ETH-01 · P1.** Yellow Paper — `FIX-03`. **P2:** *Mastering Ethereum* — `FIX-09`.
- [x] **ETH-02 · P2 · The fee market is missing.** The description's second sentence is about gas,
  and nothing explains EIP-1559. Candidates: EIP-1559 itself in Papers, with a note link to
  Roughgarden's analysis on the DAO page.
- [x] **ETH-03 · P2 · Tagged but absent.** `remix` — the browser IDE most beginners start in —
  has no row; add it to Tools. `vyper`, `viem`, `wagmi`, `web3js`: the page has no front-end or
  alternative-language resource; add one row for client libraries or drop the tags. `proxy`,
  `delegatecall`: only the OpenZeppelin note mentions upgradeability.
- [ ] **ETH-04 · P2 · CryptoZombies.** Called "the standard first thing people do". The site
  showed untranslated template text ("translation missing: en.token") on the review date, and the
  lessons were written for an old Solidity version. Check it in a browser; if it is unmaintained,
  say so and move Cyfrin Updraft or Speed Run Ethereum to the first slot. `[Checked: the template
  text; the Solidity version is a lead]`
  **Rev. 3 — open:** the template text suggests neglect but the Solidity version needs a browser — `BACKLOG.md`.
- [x] **ETH-05 · P3 · Consensus layer.** The page covers execution only. Candidate: Ben
  Edgington's *Upgrading Ethereum* (free online) in Books or Further Reading.
- [x] **ETH-06 · P3 · Books (1).** No narrative history, unlike the Blockchain page. Candidates:
  Laura Shin, *The Cryptopians* (2022); Camila Russo, *The Infinite Machine* (2020).
- [x] **ETH-07 · P3.** `ethereum.org` URLs appear both with and without the `/en/` prefix.
  Normalise to whatever the site now serves.
- [ ] See `CAL-03` (Glamsterdam).

#### `layer-2-and-scaling.html` — updated 2026-12-07 · 27 external rows

The description is the most current in the cluster. The resource list leans on two sources.

- [x] **L2-01 · P2 · One voice.** Four of six articles are by Vitalik Buterin and six links go
  to `ethereum.org` (`SITE-13`). Candidates from other authors: Dankrad Feist's primers on data
  availability and KZG; Paradigm's data-availability-sampling explainer; the Arbitrum BoLD paper
  for permissionless fraud proofs.
- [x] **L2-02 · P2 · Sequencing is named but not covered.** The description says security depends
  on "sequencers, upgrade keys and escape hatches"; the card is tagged `decentralized sequencer`
  and `based rollup`; the only mention is half a sentence in the Ethereum Research note.
  Candidate: Justin Drake's ethresear.ch post on based rollups (2023).
- [x] **L2-03 · P2 · Videos (1), undated.** One row with no year (`SITE-10`). Add one or two
  explainers on fraud proofs or data-availability sampling, by people other than the roadmap's
  author.
  **Rev. 3 — closed without change:** no verified explainer video by another author was found; the existing talk is now dated (2025).
- [x] **L2-04 · P3.** Tags `scroll`, `linea`, `polygon` — no resources; remove, or widen the
  documentation list deliberately.
- [ ] See `CAL-03` (Glamsterdam).

#### `zero-knowledge-proofs.html` — updated 2026-12-07 · 28 external rows

Good intuition-first ordering. The applications named in the description are under-served.

- [x] **ZK-01 · P2 · "Private payments, anonymous credentials and proof of solvency".** The
  description lists three applications; only Zerocash has a row. Candidates: Buterin's "Having a
  safe CEX: proof of solvency and beyond" (2022); a source on zero-knowledge identity or
  credentials; the Tornado Cash sanctions and court rulings as the privacy thread's legal chapter
  (the card is tagged `tornado mixer`).
- [x] **ZK-02 · P2 · Trusted setups and commitments.** The Groth16 and PLONK notes turn on
  "trusted setup", and the card is tagged `kzg`, `ceremony`, `powers of tau`; no row explains
  them. Candidates: Buterin's "How do trusted setups work?" (2022); Dankrad Feist's KZG primer.
- [x] **ZK-03 · P3 · Papers stop in 2019.** Candidate: Nova (Kothapalli, Setty & Tzialla), for
  folding and recursion, which the SP1 note already mentions.
- [x] **ZK-04 · P3 · Courses.** StarkWare's *STARK 101* would give the STARK branch the hands-on
  route that Circom gives SNARKs.
- [ ] **ZK-05 · P3.** zkVM proving has moved quickly (real-time proving of Ethereum blocks).
  Check whether the RISC Zero and SP1 notes still describe each project fairly. `[Lead]`
  **Rev. 3 — open:** not checked — `BACKLOG.md`.
- [x] See `FIX-08` (Circom docs).

#### `nfts-and-digital-ownership.html` — updated 2026-12-07 · 23 external rows

The clearest thesis in the cluster ("what the token actually proves"). Smallest page; two
promises are thinly kept.

- [x] **NFT-01 · P2 · "What the market data showed afterwards".** The description and the card
  both promise it; the only data source is a Chainalysis post from early 2022, before the
  collapse. Candidates: Nadini et al., "Mapping the NFT revolution" (*Scientific Reports*, 2021,
  open access) for the boom; a post-2023 study of trading volumes and dead collections for the
  bust.
- [x] **NFT-02 · P2 · Tagged but absent.** `cryptopunks`, `bored ape`, `pfp`: the profile-picture
  era that most people mean by "NFT" has no row. `blur`: the 2022–23 royalty war is the direct
  sequel to the EIP-2981 note ("marketplaces then chose whether to honour") and deserves a
  source. `fxhash`: no resource.
- [x] **NFT-03 · P3 · Videos (1), Books (1).** Candidates: Anil Dash's *Atlantic* essay "NFTs
  Weren't Supposed to End Like This" (2021) — he co-created the first one in 2014; Tyler Hobbs
  on long-form generative art.
- [x] **NFT-04 · P3.** Level balance: one Advanced row in 23.
  **Rev. 3 — closed without change:** no strong Advanced candidate verified; not padded.

#### `crypto-economics-and-daos.html` — updated 2026-12-07 · 22 external rows

Honest about failure, and the legal row (Ooki DAO) is a good choice. Thin on what a DAO builder
would actually need.

- [x] **DAO-01 · P2 · Law after Ooki.** Candidates: the SEC's 2017 Report of Investigation on The
  DAO; *Samuels v. Lido DAO* (2024), which treated a DAO's large token holders as potential
  general partners; Wyoming's DUNA statute (2024) for the "legal wrapper" tag. These also
  diversify away from the four Buterin essays.
- [x] **DAO-02 · P2.** Gitcoin — `FIX-05`.
- [x] **DAO-03 · P2 · Tagged but absent.** `retroactive funding`, `retropgf`: no row — candidate:
  the Optimism/Buterin post that introduced retroactive public-goods funding (2021).
  `constitutiondao`: no row — add a post-mortem or drop the tag. `tokenomics`, `token design`:
  the page explains governance far better than token design; one practical source would help.
- [x] **DAO-04 · P3 · Videos (1).** A token-design or governance talk would balance Roughgarden's
  consensus course, which arguably belongs on the Blockchain page as much as here.
  **Rev. 3 — closed without change:** no candidate was verified; the one row stands.
- [ ] See `CAL-03` (PBS mention).

#### `decentralized-finance.html` — updated 2026-09-25 · 34 external rows

The best Papers section in the cluster, and it includes the central-bank critics. Stale at the
edges.

- [x] **DEFI-01 · P2 · Categories the page does not mention.** Liquid staking and restaking,
  tokenised real-world assets, and intent-based trading are among the largest parts of DeFi and
  appear nowhere. The description's list ("exchange, lending, margin, derivatives") was right
  for 2021. Add at least liquid staking — a primary source and a risk analysis — and revise the
  description's list. `[Lead on current market shares]`
- [x] **DEFI-02 · P3 · Tagged but absent.** `balancer`, `yield farming`, `tvl` (the DefiLlama note
  says "value locked"). Candidates: the Curve StableSwap paper for stable-asset AMMs — the card
  is tagged `curve`, and the docs are on the DAO page only; the Compound whitepaper as the
  original lending-pool design.
- [x] **DEFI-03 · P2 · Videos (1), Books (1).** One Finematics video. Candidates: recorded
  lectures from the Berkeley DeFi MOOC or Campbell Harvey's course as a row in Videos.
  **Rev. 3 — closed without change:** no verified video was found; the one row stands. The Duke course note was updated (`SITE-07`).
- [x] **DEFI-04 · P3.** The Berkeley MOOC note admits the recordings are from Fall 2022. Check for
  a newer run.
- [ ] See `CAL-03` (ePBS), `CAL-07` (Sky/MKR), `SITE-07` (Coursera).
  **▸ Rev. 2 (also `DEFI-01`):** Papers has 14 rows against a ceiling of 15. Of the Curve paper,
  the Compound whitepaper and a liquid-staking source, one can be a Papers row; make the others
  note links on the matching Tools rows, or use Further Reading, which has two external rows.

### Traditional finance

#### `starting-a-new-bank.html` — updated 2026-09-25 · 38 external rows

The primary-source section (regulators' own guides) is what makes this page valuable.

- [x] **BANK-01 · P1.** FDIC note — `FIX-02`.
- [x] **BANK-02 · P2 · There is a third path.** The description says starting a bank "splits into
  two paths almost everywhere". Many of the firms a reader will think of began on neither: an
  e-money or payment-institution licence in the UK and EU (Revolut, Wise), or state
  money-transmitter licences in the US. Add a sentence, and a regulator's page on e-money
  authorisation. `[Lead]`
- [x] **BANK-03 · P2 · Jurisdictions that created a digital-bank licence.** The description asks
  "whether a standalone digital bank is a thing the regulator will even license" and then lists
  only regulators that do not have a special regime, plus India. Candidates: the Monetary
  Authority of Singapore's digital bank framework; the Hong Kong Monetary Authority's virtual
  bank guideline. For India, the card is tagged `upi` with no resource, and the small-finance-bank
  route (a fintech merging into one) is the Indian version of "buying a charter". `[Lead]`
- [x] **BANK-04 · P3 · Tagged but absent.** `core banking`, `unit economics`: no resource on
  either. Candidates: Modern Treasury's "Accounting for Developers" for ledgers; a *Net Interest*
  or *Fintech Business Weekly* piece on neobank unit economics.
- [x] **BANK-05 · P3.** *Bank 4.0* (2018) is the page's statement of the neobank worldview and
  predates the sponsor-bank failures the page later documents. Keep it, but date the claim in the
  note.
- [x] **BANK-06 · P3.** OCC link (`SITE-17`); source-line years (`SITE-10`); spelling
  (`SITE-12`); Coursera (`SITE-07`).

### Humanities

#### `structuralism-and-post-structuralism.html` — updated 2026-09-27 · 47 external rows

A model of how to name editions and translators. Fifteen books is the largest Books section on
the site, and it is earned.

- [x] **STR-01 · P2 · The Foucault most people read is missing.** The description credits
  Foucault with asking "whose institutions decide what counts as knowledge"; the card is tagged
  `power knowledge`. The page lists *The Order of Things*, the *Archaeology* excerpts and "What Is
  an Author?" — the archaeological Foucault — but not *Discipline and Punish* or *The History of
  Sexuality*, volume 1, where power/knowledge is worked out. Add *Discipline and Punish*.
- [x] **STR-02 · P3 · Tagged but absent.** `jakobson`: Fry's lecture 9 covers him, but no row
  names him; a note mention would do. `differance`, `logocentrism`: Derrida's "Différance" (1968)
  is the obvious companion to "Structure, Sign and Play" if a legitimate copy exists.
- [ ] **STR-03 · P3.** Sugrue — `FIX-11`. JSTOR wording — `SITE-11`. Sokal link — `SITE-17`.
- [x] **STR-04 · P3.** The critics are Habermas, Sokal and Morningstar. The best-known critique of
  Derrida from analytic philosophy is absent: Searle's "The Word Turned Upside Down" (*New York
  Review of Books*, 1983). Optional.
  **▸ Rev. 2:** Books is at the 15-row ceiling, so adding *Discipline and Punish* means moving
  one. Dosse's *History of Structuralism* is intellectual history — what Further Reading is for.

#### `critical-theory.html` — updated 2026-09-27 · 47 external rows

Scope is handled well (narrow sense first, heirs in Further Reading). Six notes over 45 words.

- [x] **CT-01 · P2 · After Habermas.** The description records his death in March 2026. Nine
  months on there will be considered assessments of his work. One authoritative retrospective
  would serve readers better than the SEP entry alone, and the SEP entry itself should be
  rechecked for revision. `[Lead]`
- [ ] **CT-02 · P3 · Videos (3).** Nothing on Habermas or the later generations. Add only if an
  official upload exists (the memory file records unofficial ones being rejected).
  **Rev. 3 — open:** not attempted — `BACKLOG.md`.
- [ ] **CT-03 · P3.** JSTOR wording on four rows — `SITE-11`. Horkheimer and Gordon — `SITE-17`.

### Standalone

#### `data-structures-and-algorithms.html` — updated 2026-09-25 · 32 external rows

The most compact page, with the shortest notes — closest to the original house style. Three
sections are thin and the page has no siblings.

- [x] **DSA-01 · P2 · Papers (3).** All three are about sorting or one tree. Candidates: Dijkstra,
  "A Note on Two Problems in Connexion with Graphs" (1959) — the card is tagged `dijkstra`;
  Tarjan, "Amortized Computational Complexity" (1985); Pugh's skip lists (1990); Bloom's 1970
  paper on space/time trade-offs in hash coding.
- [x] **DSA-02 · P2 · Videos (2) and a duplicate.** MIT 6.006 is listed twice — lecture videos in
  Videos, the full course in Courses. Merge them into the Courses row and use the freed Videos
  slot. Candidates: MIT 6.046J (design and analysis); William Fiset's data-structures and
  graph-theory series; Skiena's own lecture recordings, as a note link on his book.
- [ ] **DSA-03 · P3 · A free interactive on-ramp.** The Beginner rows are a paid book, a
  reference text and a Java course. Candidate: *Problem Solving with Algorithms and Data
  Structures using Python* (Runestone, free, runnable in the browser). Optional.
  **Rev. 3 — open:** Runestone refuses scripts — `BACKLOG.md`.
- [ ] **DSA-04 · P3.** Hoare's paper (`FIX-07`); cost flags on three books (`SITE-11`); spelling
  (`SITE-12`); Coursera wording (`SITE-07`).
- [ ] **DSA-05 · 👤.** Cross-links — see decision D-5.
  **Rev. 3 — open:** owner decision `D-5` — `BACKLOG.md`.

---

## Part E — Decisions for the owner 👤

**Status after rev. 3.** Unchanged from rev. 2: `D-1`, `D-2` and `D-4` are **decided** — on the editor's recommendation,
when the `CLAUDE.md` review was applied; `BACKLOG.md` lists them as reversible. `D-3`, `D-5`,
`D-6` and `D-7` are **open**, and `BACKLOG.md` is now the place to record the answers.

- **D-1 · Level pills** (`SITE-01`). Which rule: pill everything; pill nothing in Tools and
  Further Reading; or (recommended) pill Further Reading and not Tools?
- **D-2 · Length** (`SITE-03`, `SITE-04`). Change the contract to match the pages, or trim the
  pages to the contract? Recommended: keep the spirit, relax the letter — descriptions up to two
  paragraphs and about 180 words, notes up to two sentences — then trim the six long descriptions
  and 43 long notes.
- **D-3 · In-page navigation** (`SITE-15`). *Approved and done 2026-12-16.* Add section `id`s and
  a jump list to the template? It is a structural change (template, CSS, architecture doc,
  checker, 21 pages), with no JavaScript.
- **D-4 · Links in prerequisite boxes** (`SITE-16`). Allow internal links there?
- **D-5 · Data Structures and Algorithms stays isolated?** Three edges have been deferred since
  September (DSA ↔ AI, DSA ↔ RL, DSA ↔ GA/GP). The editor's reading of the site's own test
  ("actually a next step for each other"):
  - **DSA ↔ AI — add.** The AI page's prerequisite box names "basic data structures and graph
    algorithms", and its first article builds A\* from breadth-first search and Dijkstra. A stated
    prerequisite is the clearest next-step relation on the site.
  - **DSA ↔ RL, DSA ↔ GA/GP — leave out.** Shared technique (dynamic programming, heuristics for
    NP-hard problems) but neither page sends a reader to the other.
- **D-6 · Safety rows on the AI page** (`AI-02`). Move them to a new AI Safety page?
- **D-7 · New topics.** See below.

### New-topic suggestions

The backlog already holds Payments, Cryptography, AI Safety, Stablecoins, System Design and
Semiotics. Ranked by how much the existing pages already point at each one:

- [ ] **NEW-01 · AI Safety and Alignment.** Six rows already on the AI page, plus reward hacking
  and specification gaming on RL and GA/GP, the OWASP list and *Stochastic Parrots* on LLMs, and
  the fairness and bias rows on ML and CV. It would relieve the AI page and give those scattered
  rows a home.
- [ ] **NEW-02 · Mechanistic Interpretability** *(new suggestion)*. At least seven rows on five
  pages already circle it: Transformer Circuits (twice), TransformerLens, *Zoom In*, *Feature
  Visualization*, and the Othello-GPT paper, article and notebook. No page explains the subject.
- [ ] **NEW-03 · Cryptography.** The Blockchain page's prerequisite is "what a cryptographic hash
  function and a digital signature do"; the ZK page assumes finite fields, elliptic curves and
  pairings. No page teaches either. It would be the crypto cluster's missing foundation.
- [ ] **NEW-04 · Stablecoins.** Rows are spread over Blockchain (ethereum.org explainer, MiCA),
  DeFi (Terra, the GENIUS Act, Sky) and the bank page's bridge. A natural second bridge between
  the crypto cluster and traditional finance.
- [ ] **NEW-05 · Payments.** The bank page carries five payments rows (*Anatomy of the Swipe*,
  Glenbrook's book and boot camp, Modern Treasury, Marqeta). With Stablecoins it would turn
  "Traditional finance" from one page into a cluster.
- [ ] **NEW-06 · Mathematics for Machine Learning** *(new suggestion)*. Nine AI-cluster
  prerequisite boxes ask for linear algebra, calculus or probability; the only resources are one
  book and *Seeing Theory* at the bottom of the ML page.
- [ ] **NEW-07 · System Design, Databases or Operating Systems.** Any of them would end DSA's
  isolation with a real next-step edge.
- [ ] **NEW-08 · For the humanities cluster:** Semiotics (on the backlog); and *Marx and Western
  Marxism* or *Psychoanalysis* *(new suggestions)* — both humanities prerequisite boxes ask for
  "some Marx … a little Hegel and Freud" and point nowhere.

---

## Part F — Checker and tooling suggestions

Each of these reports was produced by hand for this review; building them into
`tests/check_site.py` would make the next review cheap. **Rev. 2:** five are built; the four still
open (`TOOL-01`, `TOOL-07`, `TOOL-08`, `TOOL-09`) are tracked in `BACKLOG.md`.

- [x] **TOOL-01 · Treat the title "One moment, please..." as a bot wall (`SKIP`).** Five of
  today's ten WARNs were this hosting challenge, not a real title mismatch: `harpers.org`,
  `jeffe.cs.illinois.edu`, `norvig.com`, `themlbook.com`, `bigocheatsheet.com`. Add the pattern to
  `LEARNINGS.md` as well.
- [x] **TOOL-02 · Cross-page duplicate report** (on the wish list since September): the same URL
  as a row on two pages, with a flag when level, title or source differ (`SITE-05`, `SITE-06`).
  **Done in rev. 2:** `--report` (flags level and title; not source).
- [x] **TOOL-03 · Pill-convention check**, once D-1 is decided. **Done in rev. 2:** a warning.
- [x] **TOOL-04 · Cross-link order check** (`SITE-02`). **Done in rev. 2:** a warning.
- [x] **TOOL-05 · Length warnings** for descriptions and notes, once D-2 sets the limits. **Done
  in rev. 2,** with section, page and tag-count ceilings as well.
- [x] **TOOL-06 · Tag coverage report:** tag words that appear nowhere in the page's text or
  links (`SITE-08`). A report, not a failure — synonyms are legitimate. **Done in rev. 2:**
  `--report`.
- [x] **TOOL-07 · In `--online`, probe the HTTPS version of every `http://` link** and report the
  ones that work (`SITE-09`).
- [x] **TOOL-08 · Staleness report:** pages by `Last updated`; rows whose URL or source line
  contains a term or year pattern (`/fa26/`, `autumn2026`, "Spring 2026", `2026-…-report`); and
  notes containing dated status phrases ("is due in", "was offline", "check whether").
- [x] **TOOL-09 · Carried over:** warn on pages with no `<title>` and on titles such as
  "Redirecting…".

---

## Appendix

### A. Link sweep, 2026-12-15

962 URLs — 889 OK, 10 WARN, 57 SKIP, 6 ERROR, 0 FAIL.

- **ERROR (6):** `fairmlbook.org` (reset), `otexts.com/fpp3` (known: refuses `urllib`),
  `bishopbook.com` (known: same), `physics.nyu.edu` (known: certificate chain), `image-net.org`
  (known: refuses this environment), `zkhack.dev/whiteboard` (reset; transient before).
  `fairmlbook.org` is new — retry before concluding anything.
- **WARN (10):** five "One moment, please..." bot walls (`TOOL-01`); four known generic titles
  (`aimacode.github.io`, `huyenchip.com/books`, the `sites.google.com` tutorial, `elementsofai`);
  and the OCC redirect (`SITE-17`).
- **SKIP (57):** publisher, journal and platform bot walls, the same kind as in earlier sweeps
  (58 on 7 December).

### B. Page statistics

External rows by section, level mix, and note length (words).

| Page | Updated | Bk | Pp | Ar | Vi | Co | To | FR | Ext | Beg/Int/Adv/none | Note median |
|---|---|---|---|---|---|---|---|---|---|---|---|
| artificial-intelligence | 12-07 | 11 | 9 | 5 | 5 | 7 | 3 | 4 | 44 | 11/15/11/7 | 27 |
| machine-learning | 09-27 | 7 | 9 | 5 | 3 | 6 | 3 | 6 | 39 | 8/18/11/2 | 26 |
| deep-learning | 12-07 | 7 | 12 | 7 | 5 | 6 | 5 | 5 | 47 | 10/19/8/10 | 30 |
| transformers | 09-26 | 4 | 9 | 5 | 3 | 4 | 4 | 6 | 35 | 7/9/19/0 | 23 |
| large-language-models | 12-07 | 7 | 15 | 10 | 6 | 6 | 7 | 4 | 55 | 9/21/14/11 | 23 |
| computer-vision | 12-07 | 5 | 17 | 7 | 6 | 6 | 7 | 7 | 55 | 13/18/10/14 | 28 |
| generative-ai-beyond-llms | 12-07 | 4 | 28 | 7 | 6 | 6 | 5 | 4 | 60 | 6/15/30/9 | 24 |
| world-models | 12-07 | 2 | 21 | 10 | 5 | 4 | 5 | 7 | 54 | 8/15/19/12 | 42 |
| reinforcement-learning | 12-07 | 7 | 14 | 8 | 6 | 7 | 5 | 4 | 51 | 7/19/16/9 | 36 |
| genetic-algorithms-and-gp | 09-27 | 10 | 12 | 8 | 5 | 3 | 8 | 7 | 53 | 15/13/10/15 | 30 |
| blockchain-and-cryptocurrency | 09-25 | 5 | 8 | 8 | 3 | 2 | 2 | 3 | 31 | 10/14/7/0 | 27 |
| ethereum-and-smart-contracts | 09-25 | 1 | 5 | 8 | 3 | 5 | 6 | 4 | 32 | 7/16/9/0 | 24.5 |
| layer-2-and-scaling | 12-07 | 1 | 10 | 6 | 1 | 0 | 7 | 2 | 27 | 4/7/16/0 | 25 |
| zero-knowledge-proofs | 12-07 | 2 | 5 | 9 | 3 | 4 | 3 | 2 | 28 | 4/10/14/0 | 25 |
| nfts-and-digital-ownership | 12-07 | 1 | 7 | 9 | 1 | 0 | 4 | 1 | 23 | 7/15/1/0 | 27 |
| crypto-economics-and-daos | 12-07 | 2 | 7 | 8 | 1 | 0 | 3 | 1 | 22 | 5/12/5/0 | 29 |
| decentralized-finance | 09-25 | 1 | 14 | 7 | 1 | 2 | 7 | 2 | 34 | 4/14/16/0 | 25.5 |
| starting-a-new-bank | 09-25 | 5 | 10 | 5 | 4 | 5 | 5 | 4 | 38 | 7/18/8/5 | 27 |
| structuralism-and-post-structuralism | 09-27 | 15 | 10 | 7 | 5 | 4 | 0 | 6 | 47 | 12/17/17/1 | 27 |
| critical-theory | 09-27 | 12 | 11 | 8 | 3 | 2 | 0 | 11 | 47 | 11/18/17/1 | 34 |
| data-structures-and-algorithms | 09-25 | 7 | 3 | 3 | 2 | 7 | 4 | 6 | 32 | 7/12/9/4 | 22 |

Dates are 2026. Of the eleven pages dated 7 December, only World Models was written then; the
other ten were touched for a cross-link row, a rebranded URL or a single sentence, so a December
date does not mean a December review. The pages with the oldest dates are Blockchain, Ethereum,
DeFi, the bank page and DSA (25 September). **Rev. 2:** the contract no longer bumps the date for
a reciprocal cross-link row, so a new topic will not re-date its siblings again.

### C. Checker baseline, after rev. 2

`uv run tests/check_site.py` on the review date: 0 problems, 158 house-style warnings.

| Rule | Warnings | Item |
|---|---|---|
| Level pill missing outside Tools, or present in Tools | 81 | `SITE-01` |
| Note longer than 45 words | 43 | `SITE-04` |
| Cross-link rows not in landing-page order | 16 | `SITE-02` |
| Description over 200 words or 2 paragraphs | 8 | `SITE-03` |
| Landing card with more than 80 tag words | 7 | `SITE-08` |
| Section over 15 rows, or page over 60 | 3 | `SITE-20` |

`--report`: 20 URLs are rows on more than one page (`SITE-05`, `SITE-06`).

### D. What was not checked

- No resource was opened to judge its quality afresh; the review took existing rows on trust and
  looked for errors, staleness, gaps and inconsistency.
- Bot-walled links (the 57 SKIPs) were not opened in a real browser.
- Candidate resources were not verified — see the evidence labels.
- Claims about events after mid-2026 that are not marked `[Checked]` rest on the pages' own
  statements.

### E. What rev. 3 took off each page

Every row link that left a page between `bfaa639` (the pages before rev. 3) and the end of rev. 3:
**49**. Only **one** resource left the site. Each link below is the address the row used, so a row
can be restored as it was. The moves and note links are in commit `c0afd47`; the address
changes are in `0398fc6` and `29757b8`.

**Removed from the site (1)**

| Page | Resource | Why | Item |
|---|---|---|---|
| LLMs | [*ChatGPT Prompt Engineering for Developers*](https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/) — Isa Fulford & Andrew Ng, DeepLearning.AI (2023) | The weakest row: its note already apologised for its age, and Anthropic's interactive tutorial and the DAIR guide cover the same ground. The owner confirmed on 2026-12-16: leave it out | `LLM-03` |

**Replaced by a newer edition (1)**

| Page | Resource | Now | Item |
|---|---|---|---|
| Machine Learning | [*Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed.)](https://www.oreilly.com/library/view/hands-on-machine-learning/9781098125967/) — Géron, O'Reilly (2022) | The row is the PyTorch edition; this edition's notebooks (`ageron/handson-ml3`) are a note link | `FIX-06` |

**Moved to the page whose subject it is (15)** — one home per resource (`SITE-05`)

| From | Resource | Now a row on |
|---|---|---|
| LLMs | [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762) | Transformers and Deep Learning |
| LLMs | [*The Illustrated Transformer*](https://jalammar.github.io/illustrated-transformer/) | Transformers |
| LLMs | [3Blue1Brown, "Transformers, the tech behind LLMs"](https://www.youtube.com/watch?v=wjZofJX0v4M) | Transformers |
| LLMs | [Karpathy, "Let's build GPT"](https://www.youtube.com/watch?v=kCc8FmEb1nY) | Transformers |
| LLMs | [*LLM Visualization*](https://bbycroft.net/llm) | Transformers |
| LLMs | [Transformer Circuits Thread](https://transformer-circuits.pub/) | Transformers (LLMs now has *On the Biology of a Large Language Model* from the same site, `LLM-04`) |
| LLMs, Transformers | [Karpathy, *Neural Networks: Zero to Hero*](https://karpathy.ai/zero-to-hero.html) | Deep Learning (Transformers keeps it as a note link) |
| LLMs | [The AI Index Report](https://hai.stanford.edu/ai-index) | AI, where it replaces the dated "2026 AI Index Report" row (`CAL-06`) |
| Transformers | [*Hands-On Large Language Models*](https://www.llm-book.com/) | LLMs |
| Transformers | [*Build a Large Language Model (From Scratch)*](https://www.manning.com/books/build-a-large-language-model-from-scratch) | LLMs |
| Transformers | [*Speech and Language Processing* (3rd ed., draft)](https://web.stanford.edu/~jurafsky/slp3/) | LLMs |
| Transformers | [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/) | LLMs |
| Generative AI | [CLIP, "Learning Transferable Visual Models From Natural Language Supervision"](https://arxiv.org/abs/2103.00020) | Computer Vision (`SITE-20`) |

The table has 13 lines for 15 rows: *Zero to Hero* left two pages, and the AI page's dated AI
Index row was merged into the moved one.

**Kept as a link in another row's note (9)**

| Page | Resource | Now in the note of | Item |
|---|---|---|---|
| AI | [CS 188 lecture videos](https://www.youtube.com/@berkeley-cs188) | the CS 188 course row | `SITE-19` |
| DSA | [MIT 6.006 lecture videos](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/video_galleries/lecture-videos/) | the 6.006 course row | `DSA-02`, `SITE-19` |
| Deep Learning | [CS231n lectures (Spring 2025)](https://www.youtube.com/playlist?list=PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16) | the CS231n course notes row | `SITE-19` |
| LLMs | [CS336 lectures (2026)](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV) | the CS336 course row | `SITE-19` |
| Generative AI | [StyleGAN](https://arxiv.org/abs/1812.04948) — Karras et al. (2019) | the GAN row | `SITE-20` |
| Generative AI | [GPT-4o system card addendum: native image generation](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf) — OpenAI (2025) | the DALL·E row | `SITE-20` |
| Generative AI | [Song & Ermon, score matching with Langevin dynamics](https://arxiv.org/abs/1907.05600) (2019) | the score-based SDE row; Song's blog post of the same title stays a row | `SITE-20` |
| World Models | [DayDreamer](https://arxiv.org/abs/2206.14176) (2022) | the DreamerV3 row | `SITE-20` |
| World Models | [GAIA-1](https://arxiv.org/abs/2309.17080) (2023) | the Cosmos row | `SITE-20` |

The Generative AI page was at the 60-row ceiling, so these note links, and CLIP's move, made
room for the fast-sampling, video and personalisation rows (`GEN-01` to `GEN-03`).

**Same resource, new address (23)** — nothing a reader would miss
- ethereum.org dropped `/en/` from its paths (15 rows on Blockchain, Ethereum, Layer 2, DeFi,
  NFTs, DAOs and ZK).
- `http://` → `https://` (5): the Dartmouth proposal, *Multiagent Systems*, Nielsen's *Neural
  Networks and Deep Learning*, Koza (1989), the GP Bibliography (`SITE-09`).
- Moved by their owners (3): Glenbrook's *Payments Systems in the U.S.*, the DeFi MOOC
  (`defi-learning.org/f22`) and the ZKP MOOC (`rdi.berkeley.edu/zk-learning`).

**Moved to another section of the same page (21)** — still on the page
- Generative AI, Papers → Further Reading (10): ControlNet; the audio branch (WaveNet, MusicGen,
  VALL-E); video (Video Diffusion Models, Movie Gen); 3D (NeRF, Instant NGP, 3D Gaussian
  Splatting, DreamFusion) — `SITE-20`. **Reversed later on 2026-12-16:** once the owner raised the
  page's ceiling, all ten went back to Papers, with Wan (added to Further Reading in rev. 3).
- World Models, Papers → Further Reading (4): the debate over whether LLMs and video models have
  world models (Othello-GPT, "Evaluating the World Model Implicit in a Generative Model",
  "General agents contain world models", "How Far is Video Generation from World Model") —
  `SITE-20`.
- Computer Vision, Papers → Further Reading (2): the Summer Vision Project, LLaVA — `SITE-20`.
- Structuralism, Books → Further Reading (1): Dosse, *History of Structuralism* vol. 1 — `STR-04`.
- To the section the contract assigns (4): *Zero to Hero* Videos → Courses (Deep Learning);
  Solidity docs Papers → Tools (Ethereum); Circom and Noir Courses → Tools (ZK) — `SITE-19`.

Candidates considered and **not added**, and claims cut from notes, are listed in
`memory/2026-12-16.md` under *Dropped, and why*.
