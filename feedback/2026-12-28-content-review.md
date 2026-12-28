# Content review — 2026-12-28

A fact-check of what the 21 topic pages say, written as a work list for a later session.
**Nothing on the site was changed by the review itself**; the owner then asked for all of it.

## Outcome — 2026-12-28, all 45 items acted on

Every `[Lead]` and `[Search]` item was checked against a source before it was used. Where the result
differs from the action proposed below:

| Item | What was done instead |
|---|---|
| `ERR-01` | The row links *Writing and Difference* (Chicago). Eve's notes stay as a note link, described as notes |
| `ERR-14` | Quicksort's claim now names C++'s `std::sort` and Java's sort for primitives, not "most of the world's data" |
| `OLD-02` | Replaced by Claude Academy, with a line saying it is a vendor's own material |
| `OLD-08` | The 37% fall is CryptoSlam's figure, not The Block's, so the note says only "well below 2024" |
| `OLD-09` | *Solidity Patterns* stays, with a warning. Checking it turned up a second case: Consensys's *Smart Contract Best Practices* is also unmaintained, and its named successor took the row |
| `OLD-13` | Gitcoin's GG24 was in fact still distributing funds in late 2026, so that note was reworded, not reversed |
| `ED-01` | GQA and the DeepSeek-V3 report added, both verified |
| `ED-05` | One starting point on the AI page, and its superlatives cut from 20 notes to 5. `--report` now counts them for the other pages |
| `RULE-01` | The reviewer's recommendation: a year is enforced on videos and articles, the cost wording relaxed. Four videos are marked `undated` because nothing verified a date |
| `RULE-05` | The seven full titles are restored |

The 2026-12-15 editorial review covered structure, length, gaps and house style, and said plainly
that it "took existing rows on trust". This one does the part it left out: it compares the pages'
statements with the sources they link. Baseline: commit `e7a4044` (21 pages, 877 external rows).

**Verdict.** The selection is strong and the bibliographic data is close to clean. The weak spot is
the notes: some state things the linked source does not say, and about a dozen have been overtaken
by events a link check cannot see, because the page still answers `200`.

| | Items |
|---|---|
| Wrong on a live page (`ERR`) | 14 |
| Overtaken by events (`OLD`) | 14 |
| A better or free copy exists (`FREE`) | 6 |
| Gaps and editorial judgement (`ED`) | 6 |
| Rules and checker (`RULE`) | 5 |

## How to use this document

Read `CLAUDE.md` and `LEARNINGS.md` first; they outrank this file. Work by ID and tick items here.

- `[Checked]` — confirmed on 2026-12-28 against the source named. `[Search]` — reported by several
  search results, primary page not opened. `[Lead]` — the reviewer's judgement; verify first.
- `P1` misleads a reader today · `P2` stale, or a real gap · `P3` polish.
- Line numbers are those of the baseline commit.

### Do these first

| # | Item | Why first |
|---|---|---|
| 1 | `ERR-01` The "free Derrida essay" is not the essay | The page's own "hinge text" links to someone's reading notes |
| 2 | `OLD-01` Marble closes on **8 January 2027** | A row will be dead in eleven days |
| 3 | `OLD-02` Anthropic's prompt tutorial is retired | Its README says so; the row recommends it to beginners |
| 4 | `OLD-04` Ethereum's rollup-centric roadmap was publicly rethought | It is the Layer 2 page's central claim |
| 5 | `ERR-02` The ZK description gives STARKs the proof size of SNARKs | Wrong, and contradicted lower on the same page |
| 6 | `FREE-01` Chollet's book is free online | The note says "Paid" |

---

## Part A — Wrong on a live page

- [x] **ERR-01 · P1 · `structuralism-and-post-structuralism.html:200` · Derrida, "Structure, Sign and
  Play"** The row links `eve.gd/derrida/1966-StructureSignAndPlay.pdf` as an "edition typeset by
  Martin Paul Eve … Free, eleven pages, and worth several rereads". The PDF is Eve's **bullet-point
  reading notes** on the essay (about four pages: "Epigraph from Montaigne…", "An 'event' in the
  history of the concept of structure…"), followed by the full text of the GNU Free Documentation
  License. The essay is not in it.
  **Action:** link the book that contains it, *Writing and Difference* (trans. Alan Bass), as a paid
  row. No legitimate free copy turned up: the Internet Archive's copies of *The Structuralist
  Controversy* are access-restricted. The notes could stay as a note link, described as notes.
  `[Checked: full text of the PDF]`
- [x] **ERR-02 · P1 · `zero-knowledge-proofs.html:33` · description** "SNARKs and STARKs … produce
  proofs of a few hundred bytes that verify in milliseconds". True of pairing-based SNARKs such as
  Groth16. STARK proofs are far larger, as the page's own STARK row says ("at the cost of much
  larger proofs").
  **Action:** give the size to SNARKs only. `[Checked: ethereum.org, ZK-rollups and ZKP pages]`
- [x] **ERR-03 · P1 · `generative-ai-beyond-llms.html:341` · CVPR 2022 diffusion tutorial** Source
  line: "Karras, Kreis & Vahdat". The speakers are **Karsten Kreis, Ruiqi Gao and Arash Vahdat**;
  Karras was not one of them. `[Checked: the tutorial's site]`
- [x] **ERR-04 · P1 · `machine-learning.html:163` · *Hidden Technical Debt*** The note puts in
  quotation marks "Only a **tiny** fraction of real-world ML systems is composed of the ML code."
  The paper's Figure 1 caption says "Only a **small** fraction". ("Tiny fraction" occurs in a
  different sentence.) **Action:** correct the quotation. `[Checked: NIPS PDF]`
- [x] **ERR-05 · P1 · `structuralism-and-post-structuralism.html:188` · Barthes, "The Death of the
  Author"** Credited to Stephen Heath. The PDF ends "— translated by **Richard Howard**". The page
  tells readers that "translation matters here, so the editions are named". `[Checked: the PDF]`
- [x] **ERR-06 · P2 · `machine-learning.html:73, :97` · ISL and ESL** Two slips. ESL's note calls it
  ISL's sibling by the "same authors": only Hastie and Tibshirani are on both, as the two source
  lines show. And the ISL source line dates the Python edition but omits its fifth author,
  **Jonathan Taylor**. `[Checked: Crossref, statlearning.com]`
- [x] **ERR-07 · P2 · `deep-learning.html:37` · description** "convolutional nets in 1998": LeCun's
  backprop-trained convolutional network was published in **1989** (*Neural Computation* 1(4)); 1998
  is LeNet-5. "Halved the ImageNet error rate": AlexNet's top-5 error was 15.3% against 26.2%, a cut
  of about two-fifths, and the page's own AlexNet row says "a ten-point drop".
  `[Checked: Crossref; AlexNet abstract]`
- [x] **ERR-08 · P2 · `computer-vision.html:178` · DINOv2** Called "the **frozen** backbone behind
  depth models such as Depth Anything". Depth Anything fine-tunes its DINOv2 encoder (learning rate
  5e-6); the frozen copy only supplies an auxiliary alignment loss.
  **Action:** drop "frozen", or drop the example. `[Checked: arXiv 2401.10891, §3–4]`
- [x] **ERR-09 · P3 · `generative-ai-beyond-llms.html:383` · Berkeley CS294-158** "Taught partly by
  DDPM's own authors". The instructors are Abbeel, Yan, Frans and Wu; only Abbeel co-wrote DDPM.
  `[Checked: course site]`
- [x] **ERR-10 · P3 · `artificial-intelligence.html:221` · *The Bitter Lesson*** "Eight hundred
  words" — it is about 1,100. `[Checked: word count]`
- [x] **ERR-11 · P3 · `generative-ai-beyond-llms.html:221` · Movie Gen** The note gives one 30B model
  both the video and the "synchronised audio". The audio comes from a separate 13B model, Movie Gen
  Audio. `[Checked: arXiv 2410.13720]`
- [x] **ERR-12 · P3 · `nfts-and-digital-ownership.html:247` · Rhizome** "Twenty-five years of
  born-digital art preservation". Rhizome began in 1996. **Action:** write "since 1996", which does
  not go stale. `[Search]`
- [x] **ERR-13 · P3 · `blockchain-and-cryptocurrency.html` · description** "Proof of stake burns
  capital". Stake is locked and can be slashed; it is not consumed as electricity is. "Puts capital
  at risk" keeps the contrast and is accurate. `[Lead: wording]`
- [x] **ERR-14 · P3 · `data-structures-and-algorithms.html` · two overclaims** Quicksort "still sorts
  most of the world's data": no source, and Python's and Java's object sorts are merge-based. Splay
  trees are "still O(log n) per operation": that bound is **amortised**; one operation can cost
  O(n). `[Lead: standard results, not looked up]`

---

## Part B — Overtaken by events

All of these links still answer `200`, which is why the sweep passes them.

- [x] **OLD-01 · P1 · by 8 January 2027 · `world-models.html:340` · Marble** World Labs' docs: "Marble
  and the Marble API will be discontinued on January 8, 2027"; plan purchases ended on 8 December.
  Its successor is **Atlas** (`docs.atlas.worldlabs.ai`). Replace the row and the card's `marble`
  tag. This also closes the "Marble's pricing" lead in `BACKLOG.md`. `[Checked: docs.worldlabs.ai]`
- [x] **OLD-02 · P1 · `large-language-models.html:311` · Prompt Engineering Interactive Tutorial** The
  README now opens: "No longer maintained. This tutorial was written for models that have been
  retired, and this repository will be archived on or after December 21, 2026." It points to the
  "Prompting best practices" docs page and Claude Academy. This row is the section's only Beginner
  one, and one reason *ChatGPT Prompt Engineering for Developers* was cut on 16 December.
  `[Checked: repo README]`
- [x] **OLD-03 · P1 · `crypto-economics-and-daos.html:203` · Tally** Tally announced its wind-down in
  March 2026. `tally.xyz` now redirects to **Cactus** (`cactushq.xyz`, run by ScopeLift), and the
  docs open: "These docs are being revamped as part of the platform transition and may be out of
  date." Rename the row, date the change, and consider OpenZeppelin's Governor docs as the stable
  reference. The closure also bears on the page's thesis. `[Checked: both sites; The Block,
  2026-03-17]`
- [x] **OLD-04 · P1 · `layer-2-and-scaling.html:38, :79` · the rollup-centric roadmap** The description
  says "This is where Ethereum's roadmap went", and the 2020 forum post's note says "everything
  since follows from it". On 3 February 2026 Buterin wrote that "the original vision of L2s and
  their role in Ethereum no longer makes sense, and we need a new path": L2s decentralised more
  slowly than expected, while the base layer is scaling directly.
  **Action:** add one dated sentence to the description, and a row or note link for the change of
  course. Fold this into the Glamsterdam update (`CAL-03`). `[Checked: The Block, 2026-02-03]`
- [x] **OLD-05 · P2 · `starting-a-new-bank.html:300` · Stripe Treasury** The URL now describes a
  different product: a business's own account with Stripe. What the note describes, embedding
  accounts for a platform's customers, is **Treasury for platforms**
  (`docs.stripe.com/treasury/connect`). `[Checked: both pages]`
- [x] **OLD-06 · P2 · `ethereum-and-smart-contracts.html:286` · OWASP Smart Contract Top 10** The row
  links the 2025 list. The **2026** list is at `scs.owasp.org/sctop10/`: business logic is now
  second and reentrancy eighth, so the note's order changes too. `[Checked]`
- [x] **OLD-07 · P2 · `large-language-models.html:395` · METR** "That horizon has doubled about every
  seven months since 2019" is the 2025 paper's figure. METR's own November 2026 update says roughly
  every **3.6 months** on its current suites. Date the old figure and link the update.
  `[Checked: metr.org, 2026-11-20]`
- [x] **OLD-08 · P2 · `nfts-and-digital-ownership.html:161, :173` · the aftermath stops at 2024** The
  page promises "what the market data showed afterwards". Since then: 2025 volume of about $5.5bn,
  down 37%; Nifty Gateway closed in February 2026; and **Blur**, the winner of the royalty war the
  page describes, closed its site on 12 November 2026. One 2026 source would replace the 2024 row.
  `[Search: The Block and CoinDesk coverage]`
- [x] **OLD-09 · P2 · `ethereum-and-smart-contracts.html:126` · Solidity Patterns** Its home page says
  it is "not under active development anymore and some (if not most) sections might be outdated".
  Warn the reader or cut the row; on a security topic, stale idioms do harm. `[Checked]`
- [x] **OLD-10 · P2 · recordings superseded** `reinforcement-learning.html:337` links CS 185/285's Fall
  2023 lectures; the course page now links the **Spring 2026** set (playlist `PLKq1TCpsv3Y4`, on
  RAIL's channel). `deep-learning.html:264` links CS230's Autumn 2018 lectures; Stanford Online has
  **Autumn 2025** (`PLoROMvodv4rNRRGdS0rBbXOUGA0wjdh1X`). `[Checked: oEmbed title and channel]`
- [x] **OLD-11 · P2 · `world-models.html:158` · Cosmos** NVIDIA released **Cosmos 3** around 1 June 2026,
  with a new technical report; the note's open-weights link is to Predict 2.5. Also consider V-JEPA 2.1
  (arXiv 2603.14482) as a note link on the V-JEPA 2 row. `[Checked: both reports exist]`
- [x] **OLD-12 · P2 · `generative-ai-beyond-llms.html:353` · *How Diffusion Models Work*** Marked free.
  The page has moved to `/courses/diffusion-models` and now says access "is free for a limited time
  during the DeepLearning.AI learning platform beta". `[Checked]`
- [x] **OLD-13 · P3 · small facts**
  - `ethereum-and-smart-contracts.html:259`: evm.codes is "Brought to you by Dune", not Smlxl.
  - `transformers.html:249`: TransformerLens loads "15,000+" models, not "a few thousand".
  - `machine-learning.html:310`: *Interpretable Machine Learning* is in its 3rd edition.
  - `large-language-models.html`, MCP: since December 2025 it is a project of the Linux Foundation's
    Agentic AI Foundation, no longer Anthropic's alone.
  - `crypto-economics-and-daos.html`, Gitcoin: GG24's donation window was October 2025, so "its
    funding rounds continue (GG24 as of December 2026)" overstates it. GG25 was planned; no result
    was found.
  - `blockchain-and-cryptocurrency.html:150`, FTX: the Second Circuit affirmed the conviction and
    sentence on 12 June 2026.
  `[Checked for the first three; Search for the rest]`
- [x] **OLD-14 · P3 · `blockchain-and-cryptocurrency.html:90` · *Number Go Up*** "The critic's book this
  page was missing" is a note to the editor, not the reader (golden rule 7).

**Still true, by search today:** no US market-structure law (the CLARITY Act failed a Senate cloture
vote 49–50 on 15 September; the bill lapses when this Congress ends on 3 January 2027), and the
FDIC custodial-deposit rule is still only a proposal.

---

## Part C — A free or better copy exists

Golden rule 4: link a free equivalent when a real one exists.

- [x] **FREE-01 · P1 · `deep-learning.html:102` · Chollet & Watson, 3rd ed.** "Paid, and worth it". The
  authors publish the whole edition free at `deeplearningwithpython.io`. → `Free online; print is
  paid.` `[Checked]`
- [x] **FREE-02 · P2 · `artificial-intelligence.html:173, :179` · DQN and AlphaGo** Both say "Paywalled
  at Nature". DeepMind hosts both, and the RL page already links its DQN copy; AlphaGo is at
  `storage.googleapis.com/deepmind-media/alphago/AlphaGoNaturePaper.pdf`. DQN is also Advanced here
  and Intermediate on RL. `[Checked: PDF opened]`
- [x] **FREE-03 · P2 · `artificial-intelligence.html:161` · A\*** "Paywalled at IEEE". Nilsson's Stanford
  page has it: `ai.stanford.edu/~nilsson/OnlinePubs-Nils/PublishedPapers/astar.pdf`.
  `[Checked: page 1 viewed]`
- [x] **FREE-04 · P2 · `data-structures-and-algorithms.html:115` · Dijkstra (1959)** "Paywalled at
  Springer". CWI, where he worked, hosts it: `ir.cwi.nl/pub/9256/9256D.pdf`. This closes the Dijkstra
  half of the `DSA-03` entry in `BACKLOG.md`. `[Checked: PDF opened]`
- [x] **FREE-05 · P3 · `large-language-models.html:203` · *Stochastic Parrots*** Links a copy on an
  unidentifiable CDN host (`s10251.pcdn.co`). The ACM version is open access:
  `doi.org/10.1145/3442188.3445922`. `[Checked: OpenAlex]`
- [x] **FREE-06 · P3 · `nfts-and-digital-ownership.html:137` · HBR** "Paywalled after a few free
  articles" → `Metered paywall.`

---

## Part D — Gaps and editorial judgement

- [x] **ED-01 · P2 · `transformers.html` · the papers stop at 2022** The description and the card
  promise "what a 2026 model actually does", but the newest architecture paper in Papers is from
  2022 and the promise rests on one blog post. The missing step is efficient attention and
  mixture-of-experts at scale. Candidates: the DeepSeek-V3 technical report (2024); the
  grouped-query attention paper (2023). `[Lead]`
- [x] **ED-02 · P2 · `zero-knowledge-proofs.html` · credentials still have no row** The description names
  "anonymous credentials"; payments and solvency are now covered, identity is not. `[Lead]`
- [x] **ED-03 · P2 · `starting-a-new-bank.html` · direct access to the Fed** On 20 May 2026 the Federal
  Reserve proposed a limited "payment account" for institutions legally eligible for a Fed account
  but without a full master account, which bears on the page's sponsor-bank path. It was a proposal when last reported. Candidate: the
  Congressional Research Service brief IN12722. `[Search]`
- [x] **ED-04 · P3 · `large-language-models.html` · hallucination** Tagged on the card; only video notes
  touch it. Candidate: "Why Language Models Hallucinate" (OpenAI, 2025). `[Lead]`
- [x] **ED-05 · P3 · superlatives have lost their force** 225 of 877 external notes (26%) use "the
  best", "the clearest", "the most", "the standard" or similar; on the AI page it is 23 of 46.
  World Models does it in 4 of 52 and its notes discriminate better. Several pages also offer
  more than one first step: on AI, Mitchell ("the best first book"), Poole & Mackworth ("start here if
  you'd rather not buy anything") and *Elements of AI* ("the right starting point if…").
  **Action:** one marked starting point a page, and replace a superlative with
  the reason behind it whenever a page is refreshed. No sweep.
- [x] **ED-06 · P3 · one level looks wrong** *The Bankers' New Clothes* is Advanced, while its note says
  "argued without jargon". Intermediate fits the page's prerequisites better.

---

## Part E — Rules and checker

- [x] **RULE-01 · "House-style debt: none" is only true of counted rules** Two rules in `CLAUDE.md`
  carry no check and have drifted, which is the pattern the 15 December review described.
  - *Year in the source line* ("only living documentation may omit the year"): 38 of 72 video rows
    have none, and 33 articles that carry a date do not show it.
  - *Access wording* ("in these words"): about 93 notes phrase cost some other way. Most are clear
    to a reader.
  👤 Decide for each: add a warning and fix the pages, or relax the rule. The reviewer's view: enforce
  the year on videos and articles, where it tells a reader how stale a thing is; relax the access
  wording to "say it in the last sentence".
- [x] **RULE-02 · Scan live pages for lifecycle notices** Add to `--online`: search the fetched text for
  "discontinued", "no longer maintained", "is now", "may be out of date" and similar, as a report. A
  throwaway version ran over 610 URLs in about a minute; it found `OLD-09` and flagged the docs notice
  in `OLD-03`. It missed Marble, whose product page is rendered client-side (the notice is in the
  docs), so commercial Tools rows still need a search at each refresh. Expect many false hits.
- [x] **RULE-03 · Read the README of GitHub links** `git ls-remote` proves only that a repo exists.
  Fetching `raw.githubusercontent.com/<o>/<r>/HEAD/README.md` found `OLD-02`.
- [x] **RULE-04 · Report duplicate titles, not only duplicate URLs** The DQN paper is a row on two pages
  at two addresses, so `--report` misses it.
- [x] **RULE-05 · P3 · Seven papers have shortened titles** BERT, Batch Normalization, Lottery Ticket,
  Flash Boys 2.0, DeFi Liquidations, Digital Evolution, ImageNet texture. `CLAUDE.md` says titles "as
  published". Restore them, or allow dropping a subtitle.

---

## Appendix

### What was checked, and held up

- **All 21 pages read in full**, with the landing page and its tags.
- **173 arXiv papers** (row and note links): title, authors and year against the abstract page. No
  wrong paper, author or year; seven shortened titles (`RULE-05`).
- **72 YouTube links**: title and channel through oEmbed. All correct; CS229 has embedding disabled.
- **Direct quotations**: six checked against the source (Sculley, Karpathy, Cosmos, Xing, Faux, the
  US Treasury). One was wrong (`ERR-04`).
- **Offline checker**: 0 problems, 0 warnings; 55 self-tests pass.

### Link sweep

1,013 URLs: 917 OK, 10 WARN, 64 SKIP, 22 ERROR, 0 FAIL. Eighteen of the ERRORs were not seen on 16
December and none looks like a dead link: `nature.com` (11) and `link.springer.com` (3) answered 503
"Backend is unhealthy" throughout the session; `marl-book.com`, `kyotoprize.org` and `dspace.mit.edu`
worked on a retry. `gpbib.cs.ucl.ac.uk` reset twice and should be tried again. The rest are the known
connection failures. `hbr.org` was in maintenance.

### What was not checked

- Most notes on paid books: the reviewer cannot open them.
- The 64 bot-walled links, in a browser.
- Whether each `[Lead]` candidate is the best choice.
- Layout: no page has changed since the browser pass on 16 December.
