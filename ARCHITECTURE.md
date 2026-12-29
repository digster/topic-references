# Architecture

A deliberately tiny static site. This document explains the structure and the **why** behind the
few decisions that matter, so future changes stay consistent.

## Big picture

```
topic-references/
├── index.html                # landing: hero + search box + card grid + inline filter JS
├── styles.css                # single shared stylesheet for ALL pages
├── topics/
│   └── <slug>.html           # one self-contained page per topic
├── templates/
│   └── topic-template.html   # skeleton copied to create each new topic page
├── tests/
│   ├── check_site.py         # dev-only checker: structure, house style, link health (`uv run`)
│   └── test_check_site.py    # self-tests for the checker
├── CLAUDE.md                 # the contract for adding and maintaining topics
├── LEARNINGS.md              # hard-won pitfalls, mostly about verifying links
├── BACKLOG.md                # the one list of open items and pending owner decisions
├── README.md / PROMPT.md / LICENSE
├── .nojekyll                 # serve files as-is on GitHub Pages
├── feedback/                 # dated reviews: work lists with item IDs, not site content
└── memory/                   # dated work summaries
```

There is **no application layer** — no server, no build, no JS framework. Pages are authored HTML
served statically. The only runtime code is one inline `<script>` in `index.html`.

## Key decisions (the "why")

### No build step
The site must be viewable by double-clicking `index.html` (`file://`) and identically when served
by GitHub Pages. That rules out anything requiring compilation, a dev server, or module bundling.
This is a hard constraint, not a preference — see `CLAUDE.md`.

### Static links, not a data manifest
The landing page lists topics as **hardcoded `<a class="topic-card">` anchors**, not by fetching a
`topics.json` at runtime. Reason: `fetch()` is blocked on the `file://` protocol, so a manifest
approach would silently break local preview. Hardcoded links work everywhere. The cost is that
adding a topic means editing `index.html` — an acceptable, explicit trade.

### Client-side search over static DOM
Search filters the cards already present in the DOM (matching the query against each card's text +
its `data-tags` attribute). Because it never fetches anything, it works offline and on Pages with
zero configuration. The filter logic is generic — it reads all `.topic-card` elements — so adding a
card requires **no JS changes**.

Matching depends on the length of the query. A query of **four characters or more** is a plain
substring match, so `chain` finds "blockchain". A query of **three or fewer** must match the
*start* of a word — the start of the text, or any position after a character that is not a letter
or a digit. Short queries are nearly always acronyms, and a substring match finds them inside
unrelated words: until 2026-12-15 `ai` returned 16 of 21 cards because of "blockchain", "training"
and "constraint". The length test, rather than word-start matching for every query, is what keeps
compound words findable by their second half.

### One shared stylesheet + CSS custom properties
All pages link the same `styles.css`. Theming uses CSS variables defined in `:root` (colors,
hard-offset shadows, fonts, border weight), so restyling the whole site is mostly a token remap and
visual consistency is guaranteed across every topic page.

The active theme is **"Brutalist Mono"**: a monospace UI font and heavy system-sans display
headings (system stacks only — **no web fonts/CDNs**, per the no-build constraint), thick black
borders, hard offset drop shadows (solid color, zero blur), a warm-gray page framing a white
content panel (the `<body>` itself is the frame), a yellow header band, and a cobalt-blue accent
used for links, the result count, and the card-hover fill. It is a deliberate **fixed light**
statement: there is intentionally **no** `prefers-color-scheme: dark` variant, so the look is
identical in light and dark OS modes.

### Consistent topic-page anatomy
Every topic page follows the same structure (description block first, then a fixed taxonomy of
resource sections). The shape is defined once in `templates/topic-template.html`, described in
`CLAUDE.md` and — since 2026-12-15 — enforced by `tests/check_site.py`. Consistency is what makes
the site feel like a trustworthy reference rather than a pile of pages.

Since 2026-12-16 each resource `<section>` has a fixed `id` (`books`, `papers` … `further-reading`)
and a `<nav class="jump-list">` under the description links the sections a page has. The long
pages ran to 27 phone screens, and a reader after courses scrolled past every paper. The jump list
is plain `#` anchors styled as chips (`styles.css`, smooth scrolling unless the reader asks for
reduced motion), so it needs no script and works over `file://`. It is written by hand on each
page; check 19 derives what it must say from the sections present, so it cannot drift.

### Rules with a number are checked, not just stated
A review on 2026-12-15 compared `CLAUDE.md` with the 21 pages and found a clean split. Rules that
were specific and showed an example — the cross-link row, the section order — had held on every
page, enforced or not. Rules stated as an adjective or a bare number had all drifted:
descriptions "of 2–4 sentences" ran to 370 words, "one-line" notes to 60, and the "optional" level
pill followed three conventions. The checker now has three tiers, and the tier a rule sits in is a
design decision:

- **Problems** (exit code 1) are structure: a page that breaks one is malformed. Every structural
  rule in `CLAUDE.md` is here, including the ones that had always held.
- **Warnings** (never affect the exit code) are the house-style rules that can be counted —
  description and note length, pills, a year on every video and article, cross-link order, section
  and page size, tag count. They
  are warnings because pages written under the old wording do not meet them yet, and a wall of
  failures would hide real breakage. The default run prints one count per rule; `--warnings
  [page]` lists them. A page that is created or refreshed must have none.
- **Reports** (`--report`) need a reader's judgement and so can never reach zero: the same URL as
  a row on two pages (allowed for a hinge work), one title at two addresses, notes that lean on a
  superlative, and tag words a page never mentions (a synonym is a fair tag).

The limits are deliberately set at what the best existing pages already do — a ceiling of 60
rows a page and 15 a section, 80 tag words a card — not at an ideal no page meets. A limit that
every page breaks is how the old ones came to be ignored.

A flat ceiling also treats a broad topic like a narrow one: on Generative AI it pushed the audio,
video and 3D papers — the page's subject — into Further Reading. So the owner can raise one page's
ceilings, page-wide or for one section, in `CEILING_EXCEPTIONS` (`tests/check_site.py`), with a
reason and a date. The checker is the single place an exception lives: check 20 rejects one that
names a missing page or section or gives no reason, and `--report` shows how much of each is used,
so a stale one is visible. The rule for granting one — a topic made of distinct sub-areas, each
with its own canonical sources — is in `CLAUDE.md`; "there are many good resources" is not it.

### Cross-links reuse the resource row, not a new component
Topic pages link to each other from the **end of their 🔗 Further Reading section**, as ordinary
`.resource-item` rows with `— on this site` as the source. There is deliberately no
`.related-topics` block and no dedicated CSS: a sibling page *is* a further-reading resource, so it
gets the same visual weight as an external one and the stylesheet stays unchanged.

Properties that follow from that and are easy to break:

- Internal links use a **bare sibling filename** (`href="transformers.html"`) and carry **no**
  `target="_blank" rel="noopener"` — they open in the same tab, which is the one attribute-level
  difference from every other link on the site. They also carry no level pill.
- **Every cross-link is reciprocal** — if A links to B, B links back to A, each with a note
  written from its own page's point of view.
- Cross-link rows are **ordered as the landing page orders their cards**, so the list reads as the
  cluster's learning path rather than as the order pages happened to be written in.
- A page's **prerequisites box may link a sibling inline**, but only one that also has a
  cross-link row. Rows stay the single source of truth for the link graph: the checker derives
  reciprocity from rows alone and fails a prerequisites link that has no row behind it.

**Reciprocity is not completeness.** A cluster being cross-linked never means every page in it
links to every other — forcing the missing edges would put rows on the page that no reader
actually wants, which is the same failure as padding a resource section. Add an edge only when
`CLAUDE.md`'s test is met ("actually a next step for each other — a shared field is not enough"),
then make it reciprocal and record it below.

`tests/check_site.py` parses every topic page, checks each cross-link row's four differences from
an external row, and derives reciprocity from the actual link graph rather than a hardcoded list —
so a new cluster, or a new bridge between clusters, is checked without editing the validator.

#### Clusters
A cluster is a group of pages that cross-link each other; the same grouping orders the cards on
the landing page (see *Landing page card order*).

| Cluster | Shape |
|---|---|
| AI & machine learning | The six core pages — `artificial-intelligence`, `machine-learning`, `deep-learning`, `transformers`, `large-language-models`, `generative-ai-beyond-llms` — are fully connected: every pair really is a next step for the other. Each later page joined with only the edges in the table below. |
| Crypto & blockchain | `blockchain-and-cryptocurrency` is the hub and links every other crypto page. The rest are wired only where one page is the next step from the other; the pairs left out are in the rejected table. |
| Traditional finance | `starting-a-new-bank`, joined to the crypto cluster by one bridge edge. |
| Humanities | `structuralism-and-post-structuralism` ↔ `critical-theory`. |
| Standalone | `data-structures-and-algorithms`, with no edges. |

#### Edges with a recorded reason
**Add one row here for every cross-link a new page creates.** Edges inside the two original
groups (the AI core and the crypto cluster) predate this table and are covered by the cluster
descriptions above.

| Edge | Why each is a next step from the other | Added |
|---|---|---|
| `computer-vision` ↔ `deep-learning` | DL is CV's prerequisite | 2026-09-26 |
| `computer-vision` ↔ `transformers` | ViT and DETR come from Transformers | 2026-09-26 |
| `computer-vision` ↔ `generative-ai-beyond-llms` | GenAI is vision run in reverse: U-Net, CLIP, and NeRF/3DGS starting from structure-from-motion camera poses | 2026-09-26 |
| `computer-vision` ↔ `large-language-models` | They meet in vision-language models | 2026-09-26 |
| `computer-vision` ↔ `machine-learning` | ML supplies the evaluation, and the classifiers inside the classical pipelines | 2026-09-26 |
| `computer-vision` ↔ `artificial-intelligence` | The agent loop begins with perception | 2026-09-26 |
| `genetic-algorithms-and-genetic-programming` ↔ `artificial-intelligence` | GAs are AI's evolutionary local search; evolution strategies compete with its RL | 2026-09-25 |
| `genetic-algorithms-and-genetic-programming` ↔ `machine-learning` | GP symbolic regression and TPOT-style AutoML are learning by evolving programs | 2026-09-25 |
| `genetic-algorithms-and-genetic-programming` ↔ `deep-learning` | Neuroevolution and evolutionary architecture search | 2026-09-25 |
| `genetic-algorithms-and-genetic-programming` ↔ `large-language-models` | An LLM is the mutation operator in FunSearch and AlphaEvolve | 2026-09-25 |
| `reinforcement-learning` ↔ `artificial-intelligence` | RL is one of the parent field's pillars; the AI page keeps its own RL rows as the map and the RL page is the depth | 2026-09-27 |
| `reinforcement-learning` ↔ `machine-learning` | The third kind of learning, beside supervised and unsupervised | 2026-09-27 |
| `reinforcement-learning` ↔ `deep-learning` | Deep RL's function approximators | 2026-09-27 |
| `reinforcement-learning` ↔ `large-language-models` | RLHF and RL with verifiable rewards are how language models are post-trained | 2026-09-27 |
| `reinforcement-learning` ↔ `genetic-algorithms-and-genetic-programming` | Evolution strategies and neuroevolution attack the same reward-driven policy search without gradients | 2026-09-27 |
| `world-models` ↔ `reinforcement-learning` | Model-based RL is where world models come from — Dyna, Dreamer, MuZero | 2026-12-07 |
| `world-models` ↔ `generative-ai-beyond-llms` | Action-conditioned video generators (Genie, GameNGen, Cosmos) are its simulator thread | 2026-12-07 |
| `world-models` ↔ `deep-learning` | The VAE and recurrent network of Ha & Schmidhuber's model are its building blocks | 2026-12-07 |
| `world-models` ↔ `large-language-models` | The "do LLMs have world models?" debate, and LeCun's case against text prediction alone | 2026-12-07 |
| `world-models` ↔ `artificial-intelligence` | Model-based agents and planning; Brooks's *Intelligence Without Representation*, on the AI page, is the case for doing without one | 2026-12-07 |
| `world-models` ↔ `computer-vision` | The judgement call: here vision is the model itself — JEPA is self-supervised video representation learning, and spatial world models generate the 3D scenes the CV page reconstructs | 2026-12-07 |
| `robotics` ↔ `artificial-intelligence` | A robot is the parent field's agent with a body; the AI page keeps Brooks's *Intelligence Without Representation* | 2026-12-29 |
| `robotics` ↔ `computer-vision` | Camera geometry and structure from motion are what visual SLAM and grasping run on | 2026-12-29 |
| `robotics` ↔ `world-models` | Learned simulators for robots (Cosmos, V-JEPA 2) on one page; the hand-built simulators and real machines on the other | 2026-12-29 |
| `robotics` ↔ `reinforcement-learning` | Legged locomotion is RL trained in simulation; the RL page keeps the algorithms and the drone-racing paper | 2026-12-29 |
| `structuralism-and-post-structuralism` ↔ `critical-theory` | The two traditions argued with each other directly (Habermas against Foucault and Derrida), and the feminist, postcolonial and queer theory at the end of the Critical Theory page builds on post-structuralist ideas | 2026-09-27 |
| `decentralized-finance` ↔ `starting-a-new-bank` | The same functions — deposits, lending, payments — licensed on one page and rebuilt as contracts on the other. The site's bridge between clusters | — |

#### Edges considered and rejected
**Add a row here when you consider an edge and decide against it**, so the next session does not
re-argue it. A shared field is the usual reason.

| Rejected edge | Why not |
|---|---|
| `computer-vision` ↔ `genetic-algorithms-and-genetic-programming` | A shared field is all they have |
| `genetic-algorithms-and-genetic-programming` ↔ `transformers`, ↔ `generative-ai-beyond-llms` | Evolutionary methods build on neither attention nor diffusion |
| `reinforcement-learning` ↔ `transformers` | Decision Transformer is one paper; attention is no prerequisite |
| `reinforcement-learning` ↔ `generative-ai-beyond-llms` | Diffusion policies are a niche |
| `reinforcement-learning` ↔ `computer-vision` | Vision is an input to many agents, not a next step from either page |
| `world-models` ↔ `machine-learning` | A shared grandparent field only |
| `world-models` ↔ `transformers` | An implementation detail, as for RL |
| `world-models` ↔ `genetic-algorithms-and-genetic-programming` | CMA-ES trained the 2018 paper's controller, but that is one detail |
| `robotics` ↔ `deep-learning`, ↔ `machine-learning` | Needed for the learning half only, so named in the prerequisites box in plain words |
| `robotics` ↔ `large-language-models`, ↔ `transformers` | Vision-language-action models are one thread of the page, and neither page is a next step from the other |
| `robotics` ↔ `generative-ai-beyond-llms` | Diffusion Policy is one paper, as for RL |
| `robotics` ↔ `genetic-algorithms-and-genetic-programming`, ↔ `data-structures-and-algorithms` | Evolved robots and graph search are details here |
| `zero-knowledge-proofs` ↔ `decentralized-finance`, ↔ `nfts-and-digital-ownership`, ↔ `crypto-economics-and-daos` | Neither page is the next step from the other |
| `layer-2-and-scaling` ↔ `crypto-economics-and-daos` | Neither page is the next step from the other |
| `structuralism-and-post-structuralism` ↔ `large-language-models` | Saussure's "system of differences" resembles distributional semantics, but a reader of one page is not thereby ready for the other. An intellectual resemblance is not a next step |
| `data-structures-and-algorithms` ↔ `artificial-intelligence`, ↔ `reinforcement-learning`, ↔ `genetic-algorithms-and-genetic-programming`, ↔ `world-models` | Not rejected — left to the owner since the 2026-09-25 review. See `BACKLOG.md` |

`structuralism-and-post-structuralism` is worth one more sentence because it was the site's first
**humanities** topic, and it showed the taxonomy is domain-agnostic rather than tech-only: the
same seven sections, level pills and prose conventions carry a philosophy page without
modification.

### Link health is checked by title, not just by status code
`tests/check_site.py --online` fetches every external URL, but a `200` is treated as necessary,
not sufficient. The 2026-09-25 review found two links that returned a healthy `200` while
showing unrelated content — a Christie's lot URL recycled for a wine lot, and a Penguin URL whose
ISBN pointed at a different book. The checker therefore compares each live page `<title>` with
the listed resource title and flags low overlap as `WARN`, alongside cross-site redirects.

It also refuses to call a link dead on weak evidence. Hosts that block scripts are `SKIP`, not
failures: YouTube is verified through its oEmbed endpoint and GitHub repositories through
`git ls-remote`, because both reject scripted page loads; Cloudflare-style challenges (and
`global.oup.com`'s empty `202`) are listed for a browser check. A connection error only becomes
`FAIL` when the host genuinely no longer resolves in DNS, which is how `docs.circom.io` went.
Three more signals were added on 2026-12-16, each from a case that had slipped through: a page
that **redirects by meta refresh** is a `WARN` naming the destination (`defi-learning.org`), unless
the refresh reloads the same page, which is a bot challenge (`SKIP`, as on `justice.gov`); a
**tiny page with no `<title>`** is a `WARN` (a shell or soft-404), while a full-sized one passes,
since many good hand-made pages have none; and every working `http://` link is **probed over
`https://`** and listed for upgrade if it answers. Hosting-provider interstitials titled "One
moment, please…" count as bot walls. `--report` adds a staleness list — pages by date, rows tied
to a course term or a dated URL, and notes whose wording dates them.
Since 2026-12-28 the sweep also reads what a page **says about itself**. A review found rows whose
links all answered `200` while the product was closing, renamed or abandoned, so pages and GitHub
READMEs with a retirement or renaming notice near the top are listed under `NOTICES`, whatever their
status. The phrases are few and specific, because a list with false alarms is a list nobody reads;
a notice on a client-rendered page is still missed, which is why `CLAUDE.md` asks for a search too.
Online mode is opt-in because it is slow and needs the network; the offline checks are what
every change should pass.

### Landing page card order: clusters, not alphabetical
Cards in `#topic-grid` are ordered so that **related topics sit next to each other**. The grid was
alphabetical until 2026-09-15; alphabetical order scattered the clusters (`Deep Learning` sat
between `Decentralized Finance` and `Ethereum`), which made a browsable index read as an arbitrary
list. The clustering is **read off the cross-link graph rather than invented** — a page belongs
beside the pages it links to.

**Update this table when a card is added.**

| # | Cluster | Pages, in card order |
|---|---|---|
| 1 | AI & machine learning | `artificial-intelligence` → `machine-learning` → `deep-learning` → `transformers` → `large-language-models` → `computer-vision` → `generative-ai-beyond-llms` → `world-models` → `reinforcement-learning` → `robotics` → `genetic-algorithms-and-genetic-programming` |
| 2 | Crypto & blockchain | `blockchain-and-cryptocurrency` → `ethereum-and-smart-contracts` → `layer-2-and-scaling` → `zero-knowledge-proofs` → `nfts-and-digital-ownership` → `crypto-economics-and-daos` → `decentralized-finance` |
| 3 | Traditional finance | `starting-a-new-bank` |
| 4 | Humanities | `structuralism-and-post-structuralism` → `critical-theory` |
| 5 | Standalone | `data-structures-and-algorithms` |

Within a cluster the order is a **learning path** — the parent field first, then what builds on it
— mirroring how resources are ordered inside a topic page. The placements that were not obvious:

- **A side branch goes after the main path, not inside it.** GA/GP closes the AI cluster because
  its advanced material (neuroevolution, LLM-guided evolution) builds on the DL and LLM pages.
  Reinforcement Learning is a side branch for the same reason and sits near GA/GP: the two learn
  from a score rather than from labels.
- **Robotics follows the pages it draws on.** It uses vision, world models and RL, and RL is its
  closest neighbour, so it comes straight after RL. That separates RL from GA/GP, whose adjacency
  was a convenience and not one of the two below.
- **A main-path page goes inside it.** Computer Vision applies the DL and Transformers
  foundations, so it sits between LLMs (which meet it in vision-language models) and GenAI (which
  builds on its pieces).
- **A page that bridges two neighbours goes between them.** World Models sits between GenAI,
  whose video generators are its simulator thread, and RL, whose agents train inside it.
- **Humanities:** Structuralism first, because the last part of the Critical Theory page builds on
  post-structuralism and nothing on the Structuralism page needs Critical Theory first.
- **Two adjacencies are load-bearing** and should survive future edits: `layer-2-and-scaling` next
  to `zero-knowledge-proofs` (the strongest edge in the crypto cluster), and
  `decentralized-finance` immediately before `starting-a-new-bank`, which puts the bridge between
  clusters side by side on the page.

Three constraints shaped the implementation:

- **Grouping is source order only — there are no per-cluster containers.** The grid is
  `repeat(auto-fill, minmax(250px, 1fr))` over an 832px content column, so it renders 3 columns on
  desktop, 2 when narrower and 1 below 540px, with cards flowing in document order. Source
  adjacency is the only thing that holds a cluster together at every width; cluster boundaries are
  marked by HTML comments, which create no boxes and so cannot disturb the layout. Whether a
  cluster happens to end on a row boundary is a bonus, never a constraint to preserve.
- **No headings inside the grid.** A `<h2>` in `#topic-grid` would become a grid item, and the
  search filter only toggles `.topic-card` — so filtering would strand headings above hidden
  cards. A flat, reordered grid gets the grouping for free and keeps the filter generic.
- **The filter is order-independent**, indexing cards positionally (`cards[i]` ↔ `haystacks[i]`),
  so reordering the DOM reorders both together. A side benefit: filtered results come back in
  cluster order too — searching `attention` lists Deep Learning, Transformers, LLMs in that order.

## Data flow

There is none at runtime beyond the search filter:

1. Browser loads `index.html` + `styles.css`.
2. The inline script indexes the static cards (text + `data-tags`) once on load.
3. Typing in the search box hides/shows cards and updates the count — pure DOM manipulation.
4. Clicking a card navigates to a static `topics/<slug>.html` page.

## Conventions
- **Slugs** are kebab-case and **permanent**: topic file = `topics/<slug>.html`, and a static site
  cannot redirect an old URL.
- **Topic cards** are **grouped by cluster** in `index.html`, not alphabetical — see *Landing page
  card order* above.
- **External links** use `target="_blank" rel="noopener"`.
- **Internal cross-links** use a bare sibling filename and *no* `target`/`rel` — same tab.
- **Level pills** use `data-level="beginner|intermediate|advanced"` (drives pill color). Every
  external row has one except in Tools & Interactive, where none does.
- **`Last updated`** is the date the page's own resources were last added to, replaced or
  re-verified. It is not bumped for a reciprocal cross-link row: doing that re-dated six pages
  when World Models was added, and left the date unable to say when a page was last looked at.
- **One home per resource:** a resource is a full row on the page whose subject it is.
- **Topic pages carry no HTML comments;** `CLAUDE.md` and the template are the documentation.
- **Section anchors** are fixed: `#books`, `#papers`, `#articles`, `#videos`, `#courses`,
  `#tools`, `#further-reading`. A `#` link anywhere on a page must name one of its sections.
- Favicon is an inline SVG emoji data-URI in each page's `<head>` — no asset files.

## Adding/changing things
- New topic → follow `CLAUDE.md`. In this file it touches the cluster table and the two edge
  tables, and nothing else.
- New resource section type or layout change → update `templates/topic-template.html`,
  `styles.css`, `tests/check_site.py` and this file together so they stay in sync.
- A new rule with a number in it → add the limit to `tests/check_site.py` as a warning in the same
  change, with a self-test.
- Keep `tests/check_site.py` passing (`uv run tests/check_site.py`); run `--online` when adding or
  refreshing resources, and `uv run tests/test_check_site.py` after changing the checker itself.
