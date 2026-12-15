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
   template or the site's structure). They are collected in Part E.
6. After any edit: bump that page's `Last updated`, keep cross-links reciprocal, run
   `uv run tests/check_site.py`, and run `--online` for new or changed links.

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
| 11 | `SITE-01` 👤 Level pills follow three different conventions | Needs one rule before more pages are added |
| 12 | `SITE-03` / `SITE-04` 👤 Descriptions and notes have outgrown the contract | `CLAUDE.md` says 2–4 sentences and one-line notes |

---

## Part A — Corrections

- [ ] **FIX-01 · P1 · `large-language-models.html` · Books · *Hands-On Large Language Models***
  The note says "Nearly a thousand illustrations". The Transformers page says "Over 275 custom
  diagrams" for the same book, and `llm-book.com` says "over 275 custom made figures".
  **Action:** correct the LLM page's figure. `[Checked: llm-book.com]`

- [ ] **FIX-02 · P1 · `starting-a-new-bank.html` · Papers · FDIC custodial deposit accounts NPR**
  The note ends "Proposed in September 2024 — check whether it has since been finalised." That is
  an instruction to the editor, left in reader-facing text.
  **Action:** establish the rule's status (RIN 3064-AG07, 12 CFR Part 375) from the FDIC's
  Federal Register page and replace the sentence with a dated statement. A search on the review
  date found no final rule, and found separate 2026 FDIC proposals on custodial deposits (the
  brokered-deposit treatment, and removing Part 370) that may deserve a mention.
  `[Checked: no final rule found in a web search; search coverage was thin — confirm at fdic.gov]`

- [ ] **FIX-03 · P1 · `ethereum-and-smart-contracts.html` · Papers · Ethereum Yellow Paper**
  The note says "it is the authority when the docs are ambiguous". The Yellow Paper repo's README
  now reads "Repository Currently Outdated": it covers the protocol only up to Shanghai (April
  2023) and points to the Python execution-layer specification as the maintained one.
  **Action:** reword the note to present the Yellow Paper as the historical formal spec (add the
  year to the source line — see `SITE-10`), and add the executable specs as the current authority:
  `ethereum/execution-specs` (rendered at `ethereum.github.io/execution-specs/`) and
  `ethereum/consensus-specs`. `[Checked: ethereum/yellowpaper README]`

- [ ] **FIX-04 · P1 · `deep-learning.html` · Books · *Neural Networks and Deep Learning***
  The note ends "Note the site is HTTP-only." `https://neuralnetworksanddeeplearning.com/` now
  returns 200 and the `http://` URL redirects to it.
  **Action:** switch the link to HTTPS and delete that sentence. See `SITE-09` for four more
  links that can move to HTTPS. `[Checked: curl]`

- [ ] **FIX-05 · P2 · `crypto-economics-and-daos.html` · Tools · Gitcoin**
  The note describes "quadratic funding running at scale for years … the largest live experiment
  in any mechanism on this page". Gitcoin closed its software arm in 2025: Gitcoin Labs and
  Grants Stack were wound down in May 2025 and Allo went into maintenance mode, while the Grants
  Program itself continues.
  **Action:** update the note to say what Gitcoin is now, and check that the link still lands on
  the grants programme and its published results. Check `wtfisqf.com` (same page, Articles) still
  works as described — it passed the link sweep. `[Checked: The Block, 2025-04-25; Gitcoin
  governance forum "Sunsetting Grants Stack [EoL May 2025]"]`

- [ ] **FIX-06 · P2 · `machine-learning.html` · Books · Géron, *Hands-On Machine Learning***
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

- [ ] **FIX-08 · P2 · `zero-knowledge-proofs.html` · Courses · Circom**
  "Its docs site was offline in September 2026" reads as a temporary outage. `docs.circom.io`
  still does not resolve (NXDOMAIN) three months later.
  **Action:** drop the dated outage wording and state plainly where the documentation lives now;
  check whether iden3 has published the docs at a new address. `[Checked: dns.google]`

- [ ] **FIX-09 · P2 · `ethereum-and-smart-contracts.html` · Books · *Mastering Ethereum***
  The source line reads "Antonopoulos, Wood et al. (2nd edition)" — no publisher or year, and it
  hides the people who wrote the new edition.
  **Action:** name the 2nd-edition authors (Carlo Parisi, Alessandro Mazza and Niccolò Pozzolini,
  with Antonopoulos and Wood), the publisher (O'Reilly) and the year (verify). The repo README
  says the book is CC BY-NC-ND for its first 12 months and CC BY-SA after — worth one clause.
  `[Checked: ethereumbook/ethereumbook README; year not confirmed]`

- [ ] **FIX-10 · P2 · `world-models.html` · description and Videos**
  The page mentions Yann LeCun eight times as JEPA's champion but never says that he left Meta
  and founded AMI Labs, a world-model company that raised about $1.03bn in March 2026. The
  2026-12-07 session dropped the `ami labs` search tag because "the page doesn't cover it" —
  which is the gap. **Action:** add one clause to the description or to the LeCun ETH Zurich
  talk's note, with a verified source, then restore the tag.
  `[Checked: TechCrunch, 2026-03-09 and 2026-01-23]`

- [ ] **FIX-11 · P3 · `structuralism-and-post-structuralism.html` · Videos · Michael Sugrue**
  The note speaks of him in the present tense ("a professor who takes the ideas seriously").
  Sugrue died on 16 January 2024. `LEARNINGS.md` already has the rule ("People die; descriptions
  say 'is'"). **Action:** recast the sentence. His lecture series was recorded in 1992 for The
  Great Courses; if this lecture is from it (verify), the date is worth giving.
  `[Checked: date of death, New York Times obituary via web search]`

- [ ] **FIX-12 · P3 · `generative-ai-beyond-llms.html` · landing-card tags**
  The card's tags include `veo`, but the page never mentions Veo. With Sora shut down, the page
  names no current text-to-video system besides Meta's Movie Gen paper. **Action:** either add a
  verified primary source for a current video model or remove the tag (see `GEN-02`).
  `[Checked: grep]`

---

## Part B — Refresh calendar

Dated items that will go stale on a known schedule. Each was current on the review date.

- [ ] **CAL-01 · after 2026-12-31 · `large-language-models.html`** — "2025: The year in LLMs"
  (Simon Willison). He has written one every year; the 2026 URL returned 404 on the review date.
  When it exists, replace the row or pair the two.
- [ ] **CAL-02 · after 2027-01-05 · `genetic-algorithms-and-genetic-programming.html`** —
  *Algorithms for Optimization*: the note says "a second edition is due in January 2027".
  `algorithmsbook.com` gives 5 January 2027 (MIT Press, ISBN 9780262058162). Update the edition,
  year and whether the PDF is still free. `[Checked]`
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
- [ ] **CAL-05 · January–February 2027 · `blockchain-and-cryptocurrency.html`** — the Chainalysis
  Crypto Crime Report row is labelled "annual" but links the 2026 introduction. The 2027 URL was
  404 on the review date.
- [ ] **CAL-06 · around April 2027 · `artificial-intelligence.html` and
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

---

## Part C — Site-wide findings

### SITE-01 · P2 · 👤 Level pills follow three conventions

Pilled rows / external rows, in the two sections where pages disagree:

| Convention | Pages | Tools | Further Reading |
|---|---|---|---|
| Pill everything | transformers, blockchain, ethereum, layer-2, zero-knowledge, nfts, daos, defi | all | all |
| Pill neither | artificial-intelligence, deep-learning, llms, computer-vision, gen-ai, rl, ga/gp, world-models | none | none |
| Mixed | machine-learning (Tools 1/3, Further 6/6), dsa (0/4, 6/6), bank (0/5, 4/4), structuralism (—, 5/6), critical-theory (—, 10/11) | | |

The template shows both sections without pills; `CLAUDE.md` calls the pill "optional per row but
encouraged". The memory files describe "no pill" as "the AI-cluster convention", but Transformers
and Machine Learning — both in that cluster — do not follow it.

- [ ] **Action (after decision D-1):** apply one rule to all 21 pages, state it in `CLAUDE.md` and
  the template, and add a checker rule. **Recommendation:** pill every external Further Reading
  row except pure link directories (Monoskop, bibliographies), and never pill Tools rows — a level
  means little for a library or dashboard, and a lot for a paper someone is told to read next.
  That is about 42 pills to add and 37 to remove.

### SITE-02 · P3 · Cross-link rows are in the order the siblings were created

Only one page (GA/GP) lists its cross-links in the landing page's cluster order. Elsewhere each
new sibling was appended last, so on the AI page *Genetic Algorithms* comes before *Computer
Vision* and *Reinforcement Learning*, and on the Blockchain hub *Zero-Knowledge Proofs* comes
after *DAOs*.

- [ ] **Action:** order every page's cross-link rows by the landing-page order (which is already
  the cluster's learning path), or — better for the reader — prerequisites first, then next
  steps. Reciprocity is unaffected. Consider a checker rule so the order holds.

### SITE-03 · P2 · 👤 Descriptions have outgrown the contract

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

- [ ] **Action (after decision D-2):** either change the contract to what the pages do (suggest a
  cap, e.g. two paragraphs and about 180 words) and trim the six pages above to it, or trim
  everything to the existing rule. History that is cut from a description usually already lives
  in a row's note (Craik, Tolman, Dyna on World Models; the 1986/1998/2012 dates on Deep
  Learning).

### SITE-04 · P2 · 👤 Notes have drifted from one line to short abstracts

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

- [ ] **Action (after decision D-2):** set a cap (suggest two sentences, about 35 words), trim the
  43 notes above, and keep result-level detail only where it is the reason to read the thing.

### SITE-05 · P2 · Transformers and LLM pages share 11 rows

Identical URLs appear as full rows on both pages: *Hands-On LLMs*, Raschka's *Build an LLM*,
*Speech and Language Processing*, *Attention Is All You Need*, *The Illustrated Transformer*,
3Blue1Brown ch. 5, Karpathy's *Let's build GPT*, *Zero to Hero*, the Hugging Face LLM Course,
*LLM Visualization* and the Transformer Circuits Thread. That is 11 of the Transformers page's 35
external rows. Later pages adopted "one shared URL per sibling at most" (World Models, RL); these
two predate it.

- [ ] **Action:** give each shared resource one home and make the other mention a note link or
  drop it. Suggested split — architecture and mechanism stay on **Transformers** (*Illustrated
  Transformer*, 3Blue1Brown ch. 5, *Let's build GPT*, *LLM Visualization*, Transformer Circuits);
  using and training whole models stays on **LLMs** (*Hands-On LLMs*, Raschka, the HF course,
  SLP3). *Attention Is All You Need* may stay on both — it is the hinge paper and the DL page
  carries it too — but the LLM row could become a note link on the GPT-3 row. *Zero to Hero* is on
  three pages (DL, Transformers, LLMs): keep it on DL, where the note calls it "the best hands-on
  course in the field". Freed slots are an opportunity for `TRF-01` and `LLM-02`.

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

- [ ] **Action:** pick one title, source line and level per resource. A level may legitimately
  differ by page context, but then the notes should say why; otherwise align them.

### SITE-07 · P2 · Recheck every Coursera cost claim

Coursera has replaced the audit option with a free preview of the first module on most courses,
and merged with Udemy in May 2026. Per-course access varies, so each row needs a look at its
enrolment page. `[Checked: Coursera blog "Introducing Coursera's new course preview experience";
per-course status not checked except where noted]`

- [ ] `blockchain-and-cryptocurrency.html` — *Bitcoin and Cryptocurrency Technologies*: "free to
  audit".
- [ ] `decentralized-finance.html` — *Decentralized Finance Infrastructure*: "Free to audit"
  (Courses) and "free companion course" (Books note).
- [ ] `generative-ai-beyond-llms.html` — GANs Specialization: "free to audit".
- [ ] `structuralism-and-post-structuralism.html` — *The Modern and the Postmodern*: "Free to
  audit".
- [ ] `artificial-intelligence.html` — PGM Specialization: "Free to enrol; graded work and
  certificates are paid".
- [ ] `machine-learning.html` — *Machine Learning in Production*: "Free to enrol"; Machine
  Learning Specialization: "Paid subscription".
- [ ] `deep-learning.html` — Deep Learning Specialization: "Paid subscription with no free audit".
- [ ] `reinforcement-learning.html` — RL Specialization: "no free audit".
- [ ] `starting-a-new-bank.html` — Fintech Specialization: "cannot be audited free".
- [ ] `data-structures-and-algorithms.html` — Algorithms Specialization: "Paid". *Algorithms,
  Part I / II*: "Free in full" — **still true** for Part I (`[Checked]`: the course FAQ says "All
  features of this course are available for free"); confirm Part II.

Use one phrase for each state across the site (e.g. "Free in full", "First module free; the rest
is paid", "Paid").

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

- [ ] **Action:** work through the table. Where the cross-referenced item adds a resource, keep
  the tag; otherwise delete it.
- [ ] Move `scaling laws` and `chinchilla` from the Transformers card to the LLM card (or add them
  to both).

### SITE-09 · P3 · Five `http://` links can move to HTTPS

`[Checked: curl, 2026-12-15]` — the HTTPS URL returned 200 with the same content, or the HTTP URL
redirects to it:

- [ ] `deep-learning.html` — `neuralnetworksanddeeplearning.com` (and remove "HTTP-only",
  `FIX-04`).
- [ ] `artificial-intelligence.html` — `www-formal.stanford.edu/jmc/history/dartmouth/…` and
  `www.masfoundations.org`.
- [ ] `genetic-algorithms-and-genetic-programming.html` —
  `www.genetic-programming.com/jkpdf/ijcai1989.pdf` and `gpbib.cs.ucl.ac.uk`.

Left alone: `incompleteideas.net` (four links), `yann.lecun.com`, `gp-field-guide.org.uk`,
`scholarpedia.org` and `joschu.net` did not connect over HTTPS from the review environment. That
is not proof they are HTTP-only (`LEARNINGS.md`: a host can refuse this environment) — try them
in a browser. The Deep Learning page's "HTTP-only host" remark on the LeCun PDF should be
re-tested at the same time.

### SITE-10 · P3 · Source lines without a year or publisher

`CLAUDE.md`'s row shape is "Author / Publisher / Year". Rows in Books and Papers that lack the
year (living documentation is exempt):

- [ ] `ethereum-and-smart-contracts.html` — *Mastering Ethereum* (`FIX-09`); Yellow Paper (2014).
- [ ] `starting-a-new-bank.html` — *The Bankers' New Clothes* (new and expanded edition — verify
  the year); *Payments Systems in the U.S.* ("3rd ed.", no year).
- [ ] `zero-knowledge-proofs.html` — *The MoonMath Manual*.
- [ ] `data-structures-and-algorithms.html` — *Open Data Structures*.
- [ ] `deep-learning.html` — *Dive into Deep Learning* (publisher given, year missing).
- [ ] `transformers.html`, `large-language-models.html` — *Speech and Language Processing*: give
  the draft's release date, since the note sells it as "steadily rewritten".
- [ ] `layer-2-and-scaling.html` — the Devconnect talk in Videos has no year; the note says "the
  current state of the scaling roadmap", which only holds if the reader knows when.
- [ ] `ethereum-and-smart-contracts.html` — the Devcon SEA talk likewise.

### SITE-11 · P3 · Cost flags

`CLAUDE.md` rule 4: say when a resource costs money.

- [ ] `data-structures-and-algorithms.html` — *Grokking Algorithms*, *The Algorithm Design Manual*
  and *Introduction to Algorithms* are paid books with no cost flag (the other four books on the
  page have one).
- [ ] The flag's position varies: first word on newer pages ("Paid. The gentlest full book…"),
  last on older ones ("… Paid."). Pick one position site-wide.
- [ ] Five rows say "Paywalled on JSTOR" (four on Critical Theory, one on Structuralism). JSTOR
  lets a free personal account read a monthly allowance of articles online. If that still holds
  for these journals, say so — it changes "paywalled" into "free with registration". `[Lead]`

### SITE-12 · P3 · Spelling

The site writes British English almost everywhere ("optimisation", "normalisation", "licence").
Exceptions in running prose: `data-structures-and-algorithms.html` ("organizing", "optimizing",
"amortized"), `transformers.html` ("reorganized", "visualizations") and `starting-a-new-bank.html`
("productized", "authorizations").

- [ ] **Action:** align the three pages. Leave titles, quotations and product names as published
  ("Decentralized Finance", "Specialization", "tokenizer").

### SITE-13 · P3 · Source concentration in the crypto cluster

Counting title links and note links: `ethereum.org` 23 and `vitalik.eth.limo` 15 across the
cluster. Four of the six articles on Layer 2 are by Vitalik Buterin, four of eight on DAOs, four
of nine on Zero-Knowledge Proofs; eight of the Ethereum page's links go to `ethereum.org`.
Buterin is a primary source and often the best explainer, and the pages do carry critics (BIS,
Diehl, White, Olson). Still, a reader gets one voice on rollup design and on governance.

- [ ] **Action:** when filling the gaps listed for those pages, prefer other authors. Leads are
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
more.
Sections are flat lists: Generative AI's Papers section has 28 rows, World Models' 21, Computer
Vision's 17. Section headings have no `id`, so nothing can link to "Videos", and a reader who
wants courses scrolls past every paper.

- [ ] **Action (after decision D-3):** add `id`s to the seven section headings in the template and
  a one-line jump list under the description (plain anchors, no JavaScript). Update the template,
  `styles.css`, `ARCHITECTURE.md` and the checker together, then backfill 21 pages.
- [ ] Separately, consider lightweight thread labels inside the three longest Papers sections.
  The notes already narrate the grouping ("the other branch", "the JEPA recipe", "the sceptical
  answer"); a reader skimming titles cannot see it.

### SITE-16 · P2 · 👤 Prerequisite boxes name sibling pages but do not link them

Seven prerequisite boxes point at another page in prose (ten mentions in all) — "the deep
learning page covers that", "see the Ethereum page below", "the RL page covers them" — and the
reader must scroll to the end of Further Reading to find the link. The cross-link rules in `CLAUDE.md` only allow internal links
in that last section.

- [ ] **Action (after decision D-4):** allow a bare-filename, same-tab link inside the prereq box
  (the same four rules minus the row shape), update `CLAUDE.md` and the checker, then link the
  mentions (Computer Vision, DeFi, Deep Learning, Ethereum, NFTs, RL and World Models).
  Reciprocity stays defined by the Further Reading rows.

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

### SITE-18 · P3 · Meta descriptions and docs

- [ ] The two humanities pages open their meta description with "Curated resources for studying
  …"; the other nineteen describe the topic first and end "plus curated books, papers …". Align.
- [ ] `README.md` still says "A sample topic, **Transformers**, ships as a reference example.
  Feel free to delete it once you've added your own." — stale with 21 pages. The "Live site"
  line is still a placeholder.
- [ ] `ARCHITECTURE.md`, *Conventions*: "see *Landing page card order* below" — that section is
  above it.

---

## Part D — Page by page

Order follows the landing page. Each page gets a one-line verdict, then items. "Candidates" are
`[Lead]` unless marked.

### AI & machine learning

#### `artificial-intelligence.html` — updated 2026-12-07 · 44 external rows

Strong map of the field with honest notes. The Papers section does not match the page's own
description.

- [ ] **AI-01 · P2 · Papers do not cover "the classical core".** The description promises search,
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
- [ ] **AI-03 · P3.** Udacity's *Intro to Artificial Intelligence* (2011): "Free to audit" —
  confirm the course is still open and free; the URL answered 200. `[Lead]`
- [ ] **AI-04 · P3.** Nothing addresses the present argument about what current systems amount
  to, beyond Mitchell (2021) and Chollet (2019). One recent, sober essay would bring the
  "how it all got here" thread up to date. Candidate: Narayanan & Kapoor, "AI as Normal
  Technology" (2025).
- [ ] See `CAL-04` (CS 188, CS221), `CAL-06` (AI Index), `SITE-09` (two HTTPS upgrades).

#### `machine-learning.html` — updated 2026-09-27 · 39 external rows

Clear scope (classical, tabular, production) and it keeps to it. The oldest AI-cluster page not
touched since September.

- [ ] **ML-01 · P2.** Géron — see `FIX-06`.
- [ ] **ML-02 · P3.** TabPFN (2025) is presented as "the first serious challenge" to boosted
  trees. Check what has happened since: later TabPFN versions and independent benchmarks such as
  TabArena. A one-clause update keeps the pairing with Grinsztajn et al. honest. `[Lead]`
- [ ] **ML-03 · P2 · Unsupervised learning has one row.** The card's tags promise `unsupervised`
  and `clustering`; the page has only the t-SNE article. Candidates: Google
  PAIR's "Understanding UMAP"; scikit-learn's clustering guide as a note link on the User Guide
  row.
- [ ] **ML-04 · P3 · Videos (3).** The only full course is CS229 from 2018. Candidates: a newer
  CS229 recording; Kilian Weinberger's Cornell CS4780 lectures.
- [ ] **ML-05 · P3.** Feature engineering is named in the description ("building features that
  carry signal") but only a Kaggle note link covers it. Candidate: Kuhn & Johnson, *Feature
  Engineering and Selection* (free online).
- [ ] **ML-06 · P3.** *Made With ML*: confirm the course is still maintained and who runs it now.
  `[Lead]`

#### `deep-learning.html` — updated 2026-12-07 · 47 external rows

The best-ordered page on the site. Four description paragraphs (`SITE-03`).

- [ ] **DL-01 · P2.** HTTPS and the "HTTP-only" notes — `FIX-04`, `SITE-09`.
- [ ] **DL-02 · P2 · Tagged but absent.** The card is tagged `double descent`, `transfer learning`
  and `fine-tuning`; none has a resource. Candidates: Nakkiran et al., "Deep Double Descent"
  (2019), which pairs naturally with the Zhang et al. generalisation paper already listed; a
  transfer-learning tutorial as a note link on the PyTorch row.
- [ ] **DL-03 · P3.** The Adam note says it is "the optimiser you will use by default". In
  practice that is AdamW; a note link to Loshchilov & Hutter's "Decoupled Weight Decay
  Regularization" would make the sentence true.
- [ ] **DL-04 · P3.** The LSTM paper links a semester-scoped course copy
  (`deeplearning.cs.cmu.edu/F23/…`), the kind of URL `LEARNINGS.md` warns will rot. Look for a
  copy hosted by the authors (Hochreiter's group at JKU Linz hosts one; it did not connect from
  the review environment).
- [ ] **DL-05 · P3.** The sequence thread jumps from LSTM (1997) to *Attention Is All You Need*
  (2017). Sequence-to-sequence learning (Sutskever, Vinyals & Le, 2014) is the missing step;
  Bahdanau attention is on the Transformers page, so a note link may be enough.

#### `transformers.html` — updated 2026-09-26 · 35 external rows

Tight and well argued; the "what a 2026 model actually does" promise is carried mostly by one
2025 article.

- [ ] **TRF-01 · P2.** After de-duplicating with the LLM page (`SITE-05`), use the room for the
  architecture itself. Candidates: 3Blue1Brown ch. 7 (how MLP layers store facts) to complete the
  two chapters already listed; a tokenisation/BPE primary source if Karpathy's tokenizer video
  stays on the LLM page; Lilian Weng's "Attention? Attention!" as the pre-2017 history beside
  Bahdanau.
- [ ] **TRF-02 · P3.** "The Big LLM Architecture Comparison … (2025, updated since)" — confirm the
  last update and whether Raschka has published a successor.
- [ ] **TRF-03 · P3.** Videos has three rows, two of them on both pages. If they move, the section
  needs a lecture-length item; the CS224N transformer lecture is a candidate.
- [ ] Spelling (`SITE-12`); move the `chinchilla` / `scaling laws` tags (`SITE-08`).

#### `large-language-models.html` — updated 2026-12-07 · 55 external rows

Covers the whole arc from pretraining to shipping. Strongest on post-training; thinnest on
retrieval and evaluation.

- [ ] **LLM-01 · P1.** *Hands-On LLMs* figure count — `FIX-01`.
- [ ] **LLM-02 · P2 · Named in the description, thin in the list.** The description says the
  engineering problem is now "prompting, retrieval, tool use, evaluation and cost".
  - Retrieval: only the 2020 RAG paper. Candidate: Vicki Boykis, *What are embeddings* (free).
  - Evaluation: one blog post, plus Arena. No benchmark is listed as a resource although the card
    is tagged `benchmarks`. Candidates: SWE-bench (Jimenez et al., 2024); METR's long-task
    measurements (2025).
  - Context and tools: MCP is listed; nothing on context management. Candidate: Anthropic's
    "Effective context engineering for AI agents" (2025), beside "Building Effective AI Agents".
  - Quantisation is tagged and covered only inside Labonne's course. Candidate: Grootendorst's
    "A Visual Guide to Quantization".
- [ ] **LLM-03 · P3.** *ChatGPT Prompt Engineering for Developers* (2023): the note already
  apologises for its age. With Anthropic's interactive tutorial and the DAIR guide on the page it
  is the weakest row; consider retiring it.
- [ ] **LLM-04 · P3.** Interpretability is one row (Transformer Circuits). Candidate: "On the
  Biology of a Large Language Model" (Anthropic, 2025) as a note link. See also `NEW-02`.
- [ ] See `CAL-01` (Willison), `CAL-04` (CS336), `CAL-06` (AI Index), `SITE-05`.

#### `computer-vision.html` — updated 2026-12-07 · 55 external rows

Balanced between geometry and recognition, which most lists are not. Few issues.

- [ ] **CV-01 · P3.** The card is tagged `depth estimation`, and the description stresses depth,
  but no row is about monocular depth. Candidate: the Depth Anything papers (2024).
- [ ] **CV-02 · P3.** Detection after 2020: DETR is the last detector listed; the YOLO row is the
  2016 original and the Ultralytics tool carries the rest. A note on what practitioners deploy now
  (real-time DETR variants, current YOLO) would connect paper to tool. `[Lead]`
- [ ] **CV-03 · P3.** ImageNet PDF — `SITE-17`.
- [ ] See `CAL-04` (CS231n).

#### `generative-ai-beyond-llms.html` — updated 2026-12-07 · 60 external rows

The most complete paper trail on the site, and the most Advanced-heavy: 30 Advanced rows against
6 Beginner. Papers has 28 rows in one list (`SITE-15`).

- [ ] **GEN-01 · P2 · Fast sampling is missing.** The page explains why diffusion is slow (DDPM,
  DDIM) but not how production models became one- to four-step. Candidates: Consistency Models
  (Song et al., 2023); a distillation paper such as Adversarial Diffusion Distillation. Weng's
  post is the only place "consistency models" appears.
- [ ] **GEN-02 · P2 · Video after Sora.** The DiT note now records Sora's shutdown; the page's
  newest video source is Movie Gen (2024). The card is tagged `veo`. Add one verified primary
  source for a current video model, or say in a note where the frontier moved. `[Lead]`
- [ ] **GEN-03 · P3 · Tagged but absent.** `dreambooth`, `lora`, `inpainting`: personalising and
  editing a model has no row (ControlNet is the nearest). Candidates: DreamBooth (2022), or the
  Diffusers training docs as a note link. `deepfakes`: only C2PA touches it; a detection or
  watermarking source (e.g. SynthID) would complete the provenance thread.
- [ ] **GEN-04 · P3.** The Berkeley CS294-158 row is Spring 2024 on a Google Sites URL — check for
  a newer offering.
- [ ] **GEN-05 · P3 · Level balance.** Only six Beginner rows, three of them videos. Not a
  defect — but the prereq box could say plainly that most of the page is graduate-level.

#### `world-models.html` — updated 2026-12-07 · 54 external rows

The most carefully sourced page. Its problem is length (`SITE-03`, `SITE-04`): 370-word
description, 21 notes over 45 words, 27 phone screens.

- [ ] **WM-01 · P2.** LeCun and AMI Labs — `FIX-10`.
- [ ] **WM-02 · P2.** Trim notes that restate abstracts. The longest are Dyna (59 words),
  LeWorldModel (58), Ha & Schmidhuber (57), Kang et al. (57), Vafa et al. (57) and MuZero (56).
  Typical of what can go: LeWorldModel's loss-term, parameter and speed-up figures; TD-MPC2's
  task and parameter counts; V-JEPA 2's hours of video. Keep the one fact that says why the
  paper matters.
- [ ] **WM-03 · P3.** Papers (21) follows four threads — RL, simulators, JEPA, the LLM debate —
  that only the notes reveal. See the second action under `SITE-15`.
- [ ] See `CAL-04` (Penn CIS 6280), `CAL-07` (Marble pricing, Genie access).

#### `reinforcement-learning.html` — updated 2026-12-07 · 51 external rows

Excellent coverage, including the evaluation and reward-design pitfalls most lists omit.

- [ ] **RL-01 · P3.** Ten notes over 45 words (`SITE-04`). The longest are Christiano et al.
  (57 words), Sutton & Barto (54), DeepSeekMath (54) and TD-Gammon (53).
- [ ] **RL-02 · P3.** The Hugging Face course note says it is "in low-maintenance mode" with broken
  leaderboards. Check whether that is still so; if it has decayed further, demote it below
  Spinning Up.
- [ ] See `CAL-04` (three course terms), `SITE-07` (Coursera), `SITE-09` (HTTP links to retest).

#### `genetic-algorithms-and-genetic-programming.html` — updated 2026-09-27 · 53 external rows

Thorough and well balanced by level (15 Beginner). Few issues.

- [ ] **GA-01 · P3.** The LLM-guided thread stops at AlphaEvolve's 2025 announcement and
  ShinkaEvolve. Check for the follow-up work on mathematical discovery with AlphaEvolve
  (Georgiev, Gómez-Serrano, Tao & Wagner, late 2025) and for open reimplementations. `[Lead]`
- [ ] **GA-02 · P3 · 👤.** The carried-over question of retitling or splitting the page stands.
  The editor's view: keep one page. The description treats GP as the GA loop applied to
  programs, and the neuroevolution and LLM-guided threads need both halves.
- [ ] See `CAL-02` (*Algorithms for Optimization*), `SITE-09` (two HTTPS upgrades).

### Crypto & blockchain

- [ ] **CRY-01 · P2 · FTX is not mentioned anywhere in the cluster.** The Blockchain page
  promises "the builders' case and the critics' case honestly", its card is tagged
  `exchange cex custody … scam`, and the description says the industry "has an ugly track
  record" — yet the largest failure in the field's history (November 2022) has no row, and no
  book on any of the seven pages is by a critic. Candidates for the Blockchain page: Zeke Faux,
  *Number Go Up* (2023); a primary document from the bankruptcy or the trial.
- [ ] **CRY-02 · P3 · Regulation is split across pages without pointers.** MiCA and the 2024 ETF
  statement are on Blockchain; the GENIUS Act is on DeFi; Ooki DAO is on DAOs; the USPTO/USCO
  report is on NFTs. Each fits its page, but the Blockchain page — the hub — reads as if US
  regulation stopped in January 2024. Add a note link from its regulation rows to the GENIUS Act
  row, and check the status of US market-structure legislation. `[Lead]`

#### `blockchain-and-cryptocurrency.html` — updated 2026-09-25 · 31 external rows

A fair-minded hub page. Oldest in the cluster.

- [ ] **BLK-01 · P2.** Critics in Books; FTX — `CRY-01`.
- [ ] **BLK-02 · P3 · Courses (2).** Candidates: MIT MAS.S62 *Cryptocurrency Engineering and
  Design* (OCW, 2018). Tim Roughgarden's *Foundations of Blockchains* is on the DAO page and
  could be note-linked here.
- [ ] **BLK-03 · P3.** The description says "proof of work burns electricity" and no row lets a
  reader see how much. Candidate: the Cambridge Bitcoin Electricity Consumption Index, in Tools.
- [ ] **BLK-04 · P3 · Papers.** The academic view of Bitcoin is carried by the Princeton book
  alone. Candidate: Bonneau et al., "SoK: Research Perspectives and Challenges for Bitcoin and
  Cryptocurrencies" (2015). Eyal & Sirer's selfish-mining paper is on the DAO page; a note link
  from the consensus rows would connect them.
- [ ] See `CAL-05` (Chainalysis), `SITE-07` (Coursera), `SITE-01` (pilled Tools rows).

#### `ethereum-and-smart-contracts.html` — updated 2026-09-25 · 32 external rows

Security treated as part of the subject, which is right. Needs the most factual maintenance in
the cluster.

- [ ] **ETH-01 · P1.** Yellow Paper — `FIX-03`. **P2:** *Mastering Ethereum* — `FIX-09`.
- [ ] **ETH-02 · P2 · The fee market is missing.** The description's second sentence is about gas,
  and nothing explains EIP-1559. Candidates: EIP-1559 itself in Papers, with a note link to
  Roughgarden's analysis on the DAO page.
- [ ] **ETH-03 · P2 · Tagged but absent.** `remix` — the browser IDE most beginners start in —
  has no row; add it to Tools. `vyper`, `viem`, `wagmi`, `web3js`: the page has no front-end or
  alternative-language resource; add one row for client libraries or drop the tags. `proxy`,
  `delegatecall`: only the OpenZeppelin note mentions upgradeability.
- [ ] **ETH-04 · P2 · CryptoZombies.** Called "the standard first thing people do". The site
  showed untranslated template text ("translation missing: en.token") on the review date, and the
  lessons were written for an old Solidity version. Check it in a browser; if it is unmaintained,
  say so and move Cyfrin Updraft or Speed Run Ethereum to the first slot. `[Checked: the template
  text; the Solidity version is a lead]`
- [ ] **ETH-05 · P3 · Consensus layer.** The page covers execution only. Candidate: Ben
  Edgington's *Upgrading Ethereum* (free online) in Books or Further Reading.
- [ ] **ETH-06 · P3 · Books (1).** No narrative history, unlike the Blockchain page. Candidates:
  Laura Shin, *The Cryptopians* (2022); Camila Russo, *The Infinite Machine* (2020).
- [ ] **ETH-07 · P3.** `ethereum.org` URLs appear both with and without the `/en/` prefix.
  Normalise to whatever the site now serves.
- [ ] See `CAL-03` (Glamsterdam).

#### `layer-2-and-scaling.html` — updated 2026-12-07 · 27 external rows

The description is the most current in the cluster. The resource list leans on two sources.

- [ ] **L2-01 · P2 · One voice.** Four of six articles are by Vitalik Buterin and six links go
  to `ethereum.org` (`SITE-13`). Candidates from other authors: Dankrad Feist's primers on data
  availability and KZG; Paradigm's data-availability-sampling explainer; the Arbitrum BoLD paper
  for permissionless fraud proofs.
- [ ] **L2-02 · P2 · Sequencing is named but not covered.** The description says security depends
  on "sequencers, upgrade keys and escape hatches"; the card is tagged `decentralized sequencer`
  and `based rollup`; the only mention is half a sentence in the Ethereum Research note.
  Candidate: Justin Drake's ethresear.ch post on based rollups (2023).
- [ ] **L2-03 · P2 · Videos (1), undated.** One row with no year (`SITE-10`). Add one or two
  explainers on fraud proofs or data-availability sampling, by people other than the roadmap's
  author.
- [ ] **L2-04 · P3.** Tags `scroll`, `linea`, `polygon` — no resources; remove, or widen the
  documentation list deliberately.
- [ ] See `CAL-03` (Glamsterdam).

#### `zero-knowledge-proofs.html` — updated 2026-12-07 · 28 external rows

Good intuition-first ordering. The applications named in the description are under-served.

- [ ] **ZK-01 · P2 · "Private payments, anonymous credentials and proof of solvency".** The
  description lists three applications; only Zerocash has a row. Candidates: Buterin's "Having a
  safe CEX: proof of solvency and beyond" (2022); a source on zero-knowledge identity or
  credentials; the Tornado Cash sanctions and court rulings as the privacy thread's legal chapter
  (the card is tagged `tornado mixer`).
- [ ] **ZK-02 · P2 · Trusted setups and commitments.** The Groth16 and PLONK notes turn on
  "trusted setup", and the card is tagged `kzg`, `ceremony`, `powers of tau`; no row explains
  them. Candidates: Buterin's "How do trusted setups work?" (2022); Dankrad Feist's KZG primer.
- [ ] **ZK-03 · P3 · Papers stop in 2019.** Candidate: Nova (Kothapalli, Setty & Tzialla), for
  folding and recursion, which the SP1 note already mentions.
- [ ] **ZK-04 · P3 · Courses.** StarkWare's *STARK 101* would give the STARK branch the hands-on
  route that Circom gives SNARKs.
- [ ] **ZK-05 · P3.** zkVM proving has moved quickly (real-time proving of Ethereum blocks).
  Check whether the RISC Zero and SP1 notes still describe each project fairly. `[Lead]`
- [ ] See `FIX-08` (Circom docs).

#### `nfts-and-digital-ownership.html` — updated 2026-12-07 · 23 external rows

The clearest thesis in the cluster ("what the token actually proves"). Smallest page; two
promises are thinly kept.

- [ ] **NFT-01 · P2 · "What the market data showed afterwards".** The description and the card
  both promise it; the only data source is a Chainalysis post from early 2022, before the
  collapse. Candidates: Nadini et al., "Mapping the NFT revolution" (*Scientific Reports*, 2021,
  open access) for the boom; a post-2023 study of trading volumes and dead collections for the
  bust.
- [ ] **NFT-02 · P2 · Tagged but absent.** `cryptopunks`, `bored ape`, `pfp`: the profile-picture
  era that most people mean by "NFT" has no row. `blur`: the 2022–23 royalty war is the direct
  sequel to the EIP-2981 note ("marketplaces then chose whether to honour") and deserves a
  source. `fxhash`: no resource.
- [ ] **NFT-03 · P3 · Videos (1), Books (1).** Candidates: Anil Dash's *Atlantic* essay "NFTs
  Weren't Supposed to End Like This" (2021) — he co-created the first one in 2014; Tyler Hobbs
  on long-form generative art.
- [ ] **NFT-04 · P3.** Level balance: one Advanced row in 23.

#### `crypto-economics-and-daos.html` — updated 2026-12-07 · 22 external rows

Honest about failure, and the legal row (Ooki DAO) is a good choice. Thin on what a DAO builder
would actually need.

- [ ] **DAO-01 · P2 · Law after Ooki.** Candidates: the SEC's 2017 Report of Investigation on The
  DAO; *Samuels v. Lido DAO* (2024), which treated a DAO's large token holders as potential
  general partners; Wyoming's DUNA statute (2024) for the "legal wrapper" tag. These also
  diversify away from the four Buterin essays.
- [ ] **DAO-02 · P2.** Gitcoin — `FIX-05`.
- [ ] **DAO-03 · P2 · Tagged but absent.** `retroactive funding`, `retropgf`: no row — candidate:
  the Optimism/Buterin post that introduced retroactive public-goods funding (2021).
  `constitutiondao`: no row — add a post-mortem or drop the tag. `tokenomics`, `token design`:
  the page explains governance far better than token design; one practical source would help.
- [ ] **DAO-04 · P3 · Videos (1).** A token-design or governance talk would balance Roughgarden's
  consensus course, which arguably belongs on the Blockchain page as much as here.
- [ ] See `CAL-03` (PBS mention).

#### `decentralized-finance.html` — updated 2026-09-25 · 34 external rows

The best Papers section in the cluster, and it includes the central-bank critics. Stale at the
edges.

- [ ] **DEFI-01 · P2 · Categories the page does not mention.** Liquid staking and restaking,
  tokenised real-world assets, and intent-based trading are among the largest parts of DeFi and
  appear nowhere. The description's list ("exchange, lending, margin, derivatives") was right
  for 2021. Add at least liquid staking — a primary source and a risk analysis — and revise the
  description's list. `[Lead on current market shares]`
- [ ] **DEFI-02 · P3 · Tagged but absent.** `balancer`, `yield farming`, `tvl` (the DefiLlama note
  says "value locked"). Candidates: the Curve StableSwap paper for stable-asset AMMs — the card
  is tagged `curve`, and the docs are on the DAO page only; the Compound whitepaper as the
  original lending-pool design.
- [ ] **DEFI-03 · P2 · Videos (1), Books (1).** One Finematics video. Candidates: recorded
  lectures from the Berkeley DeFi MOOC or Campbell Harvey's course as a row in Videos.
- [ ] **DEFI-04 · P3.** The Berkeley MOOC note admits the recordings are from Fall 2022. Check for
  a newer run.
- [ ] See `CAL-03` (ePBS), `CAL-07` (Sky/MKR), `SITE-07` (Coursera).

### Traditional finance

#### `starting-a-new-bank.html` — updated 2026-09-25 · 38 external rows

The primary-source section (regulators' own guides) is what makes this page valuable.

- [ ] **BANK-01 · P1.** FDIC note — `FIX-02`.
- [ ] **BANK-02 · P2 · There is a third path.** The description says starting a bank "splits into
  two paths almost everywhere". Many of the firms a reader will think of began on neither: an
  e-money or payment-institution licence in the UK and EU (Revolut, Wise), or state
  money-transmitter licences in the US. Add a sentence, and a regulator's page on e-money
  authorisation. `[Lead]`
- [ ] **BANK-03 · P2 · Jurisdictions that created a digital-bank licence.** The description asks
  "whether a standalone digital bank is a thing the regulator will even license" and then lists
  only regulators that do not have a special regime, plus India. Candidates: the Monetary
  Authority of Singapore's digital bank framework; the Hong Kong Monetary Authority's virtual
  bank guideline. For India, the card is tagged `upi` with no resource, and the small-finance-bank
  route (a fintech merging into one) is the Indian version of "buying a charter". `[Lead]`
- [ ] **BANK-04 · P3 · Tagged but absent.** `core banking`, `unit economics`: no resource on
  either. Candidates: Modern Treasury's "Accounting for Developers" for ledgers; a *Net Interest*
  or *Fintech Business Weekly* piece on neobank unit economics.
- [ ] **BANK-05 · P3.** *Bank 4.0* (2018) is the page's statement of the neobank worldview and
  predates the sponsor-bank failures the page later documents. Keep it, but date the claim in the
  note.
- [ ] **BANK-06 · P3.** OCC link (`SITE-17`); source-line years (`SITE-10`); spelling
  (`SITE-12`); Coursera (`SITE-07`).

### Humanities

#### `structuralism-and-post-structuralism.html` — updated 2026-09-27 · 47 external rows

A model of how to name editions and translators. Fifteen books is the largest Books section on
the site, and it is earned.

- [ ] **STR-01 · P2 · The Foucault most people read is missing.** The description credits
  Foucault with asking "whose institutions decide what counts as knowledge"; the card is tagged
  `power knowledge`. The page lists *The Order of Things*, the *Archaeology* excerpts and "What Is
  an Author?" — the archaeological Foucault — but not *Discipline and Punish* or *The History of
  Sexuality*, volume 1, where power/knowledge is worked out. Add *Discipline and Punish*.
- [ ] **STR-02 · P3 · Tagged but absent.** `jakobson`: Fry's lecture 9 covers him, but no row
  names him; a note mention would do. `differance`, `logocentrism`: Derrida's "Différance" (1968)
  is the obvious companion to "Structure, Sign and Play" if a legitimate copy exists.
- [ ] **STR-03 · P3.** Sugrue — `FIX-11`. JSTOR wording — `SITE-11`. Sokal link — `SITE-17`.
- [ ] **STR-04 · P3.** The critics are Habermas, Sokal and Morningstar. The best-known critique of
  Derrida from analytic philosophy is absent: Searle's "The Word Turned Upside Down" (*New York
  Review of Books*, 1983). Optional.

#### `critical-theory.html` — updated 2026-09-27 · 47 external rows

Scope is handled well (narrow sense first, heirs in Further Reading). Six notes over 45 words.

- [ ] **CT-01 · P2 · After Habermas.** The description records his death in March 2026. Nine
  months on there will be considered assessments of his work. One authoritative retrospective
  would serve readers better than the SEP entry alone, and the SEP entry itself should be
  rechecked for revision. `[Lead]`
- [ ] **CT-02 · P3 · Videos (3).** Nothing on Habermas or the later generations. Add only if an
  official upload exists (the memory file records unofficial ones being rejected).
- [ ] **CT-03 · P3.** JSTOR wording on four rows — `SITE-11`. Horkheimer and Gordon — `SITE-17`.

### Standalone

#### `data-structures-and-algorithms.html` — updated 2026-09-25 · 32 external rows

The most compact page, with the shortest notes — closest to the original house style. Three
sections are thin and the page has no siblings.

- [ ] **DSA-01 · P2 · Papers (3).** All three are about sorting or one tree. Candidates: Dijkstra,
  "A Note on Two Problems in Connexion with Graphs" (1959) — the card is tagged `dijkstra`;
  Tarjan, "Amortized Computational Complexity" (1985); Pugh's skip lists (1990); Bloom's 1970
  paper on space/time trade-offs in hash coding.
- [ ] **DSA-02 · P2 · Videos (2) and a duplicate.** MIT 6.006 is listed twice — lecture videos in
  Videos, the full course in Courses. Merge them into the Courses row and use the freed Videos
  slot. Candidates: MIT 6.046J (design and analysis); William Fiset's data-structures and
  graph-theory series; Skiena's own lecture recordings, as a note link on his book.
- [ ] **DSA-03 · P3 · A free interactive on-ramp.** The Beginner rows are a paid book, a
  reference text and a Java course. Candidate: *Problem Solving with Algorithms and Data
  Structures using Python* (Runestone, free, runnable in the browser). Optional.
- [ ] **DSA-04 · P3.** Hoare's paper (`FIX-07`); cost flags on three books (`SITE-11`); spelling
  (`SITE-12`); Coursera wording (`SITE-07`).
- [ ] **DSA-05 · 👤.** Cross-links — see decision D-5.

---

## Part E — Decisions for the owner 👤

- **D-1 · Level pills** (`SITE-01`). Which rule: pill everything; pill nothing in Tools and
  Further Reading; or (recommended) pill Further Reading and not Tools?
- **D-2 · Length** (`SITE-03`, `SITE-04`). Change the contract to match the pages, or trim the
  pages to the contract? Recommended: keep the spirit, relax the letter — descriptions up to two
  paragraphs and about 180 words, notes up to two sentences — then trim the six long descriptions
  and 43 long notes.
- **D-3 · In-page navigation** (`SITE-15`). Add section `id`s and a jump list to the template? It
  is a structural change (template, CSS, architecture doc, checker, 21 pages), with no JavaScript.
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
`tests/check_site.py` would make the next review cheap.

- [ ] **TOOL-01 · Treat the title "One moment, please..." as a bot wall (`SKIP`).** Five of
  today's ten WARNs were this hosting challenge, not a real title mismatch: `harpers.org`,
  `jeffe.cs.illinois.edu`, `norvig.com`, `themlbook.com`, `bigocheatsheet.com`. Add the pattern to
  `LEARNINGS.md` as well.
- [ ] **TOOL-02 · Cross-page duplicate report** (on the wish list since September): the same URL
  as a row on two pages, with a flag when level, title or source differ (`SITE-05`, `SITE-06`).
- [ ] **TOOL-03 · Pill-convention check**, once D-1 is decided.
- [ ] **TOOL-04 · Cross-link order check** (`SITE-02`).
- [ ] **TOOL-05 · Length warnings** for descriptions and notes, once D-2 sets the limits.
- [ ] **TOOL-06 · Tag coverage report:** tag words that appear nowhere in the page's text or
  links (`SITE-08`). A report, not a failure — synonyms are legitimate.
- [ ] **TOOL-07 · In `--online`, probe the HTTPS version of every `http://` link** and report the
  ones that work (`SITE-09`).
- [ ] **TOOL-08 · Staleness report:** pages by `Last updated`; rows whose URL or source line
  contains a term or year pattern (`/fa26/`, `autumn2026`, "Spring 2026", `2026-…-report`); and
  notes containing dated status phrases ("is due in", "was offline", "check whether").
- [ ] **TOOL-09 · Carried over:** warn on pages with no `<title>` and on titles such as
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
DeFi, the bank page and DSA (25 September).

### C. What was not checked

- No resource was opened to judge its quality afresh; the review took existing rows on trust and
  looked for errors, staleness, gaps and inconsistency.
- Bot-walled links (the 57 SKIPs) were not opened in a real browser.
- Candidate resources were not verified — see the evidence labels.
- Claims about events after mid-2026 that are not marked `[Checked]` rest on the pages' own
  statements.
