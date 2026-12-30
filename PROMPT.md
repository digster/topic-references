# Prompt Log

A running record of the prompts that shaped this repo. Newest entries at the bottom.

---

## 2026-06-22 — Project bootstrap

> - I want to create a repo in which, given a topic you should give me all the
>   references, further readings, videos, blogs, books, etc. as resources which
>   I can go and study further
> - Before giving all the resources, add a small description about the topic and
>   then continue with the resources.
> - The repo should be a simple HTML site without any build steps. The landing
>   index.html should link the individual topic files.
> - It will be hosted as a static GitHub site.
> - Based on this description, create a local CLAUDE project file so that when I
>   give a topic in this repo the llm understands the requirement and adds the
>   necessary content.

Outcome: scaffolded a no-build static site (`index.html` + `styles.css` +
`topics/`), a copy-paste `templates/topic-template.html`, a `CLAUDE.md` workflow
contract, supporting docs, a dev-only `tests/check_site.py`, and a seeded sample
topic page (Transformers).

---

## 2026-06-23 — Add topic

> - Add a new topic - starting a new bank.
> - Don't focus too much on the regulatory part.

(When asked which lens to lead with, the user chose "all three" — fintech/neobank
builder playbook, bank-as-a-business economics, and a light regulatory pointer.)

Outcome: added `topics/starting-a-new-bank.html` (blended overview + curated,
web-verified resources across books, a single light regulatory primary reference,
articles, videos, courses, BaaS tools, and further reading) and a linked,
alphabetically-placed card in `index.html`.

---

## 2026-06-26 — Re-theme to "Brutalist Mono"

> Update the homepage to this theme. _(supplied a reference mockup: monospace UI,
> yellow header band, heavy black headings, thick black borders, hard offset
> shadows, warm-gray frame, cobalt-blue accent)_

(When asked: chose to apply the theme **site-wide** — not homepage-only — since
`styles.css` and the header/footer are shared; and chose a **fixed light** look
with no dark-mode variant.)

Outcome: rewrote `styles.css` only — remapped the `:root` design tokens to the
brutalist palette/fonts/shadows, removed the `prefers-color-scheme: dark` block,
and restyled the structural rules (body-as-frame, yellow header, square cards with
hard offset shadows + blue hover-fill, blue uppercase result count, squared
black-bordered level pills). No HTML and no JS changed; the search filter is
untouched. Verified homepage + topic page + hover/search/mobile in a browser.

---

## 2026-06-26 — Remove homepage footer text

> Remove this text from the footer. _(the "Built as a static site… see CLAUDE.md"
> line in the landing-page footer)_

Outcome: removed the entire `<footer class="site-footer">` block from `index.html`
(rather than leaving an empty bordered band, which would look like a glitch in the
framed layout). The card grid's `padding-bottom` keeps breathing room before the
frame's bottom border. Topic-page footers (the "← Back to all topics" link) and the
shared `.site-footer` CSS are untouched. Verified in a browser.

---

## 2026-07-28 — Add topic

> Add a new topic on data structures and algorithms.

(Asked which lens to lead with — CS fundamentals, interview prep, or competitive
programming. The question went unanswered, so the page uses the **balanced**
framing, matching the "all three" choice made for the bank topic.)

Outcome: added `topics/data-structures-and-algorithms.html` (25 web-verified
resources across all seven sections, ordered as a learning path) and an
alphabetically-first card in `index.html`. Core sections lead with CS
fundamentals; practice platforms sit in Tools, and contest/advanced material in
Further Reading. Dropped Hoare's *Quicksort* (paywalled), the Stanford Coursera
specialization (not free — linked Roughgarden's own free video site instead), and
two unverifiable single-page apps. Verified with `check_site.py` and 21 Playwright
browser checks.

---

## 2026-07-28 — Paid resources are allowed

> Regarding Stanford's Coursera Algorithms Specialization, If a resource is good
> enough, it should be mentioned even though it's paid. So add it as a resource
> and also update this directive in the project's claude file.

Outcome: rewrote the rule in `CLAUDE.md` — golden rule 3 no longer drops
"paywalled-with-no-value" links, and a new golden rule 4 says paid resources
belong on the page when they're genuinely among the best, with the cost
disclosed in the note and a free equivalent linked alongside where one exists.
The research step in the workflow was reworded to match: prefer a free version
of the *same* resource, but never exclude a resource for being paid. Applied to
`topics/data-structures-and-algorithms.html`: added the Stanford/Roughgarden
Coursera specialization (Courses) and Hoare's *Quicksort* (Papers) — the two
resources previously dropped on paywall grounds — each flagged as paid in its
note. Page now carries 27 resources.

---

## 2026-07-29 — Redo the first two topic pages

> The first two topics in the repo were done in a non opus 5 model. I want to
> redo them. It's also fine if resources from the previous version get repeated.

(Asked three scoping questions. Answers: Transformers → **foundations + modern
stack**; Starting a New Bank → **options 1 and 4 blended**, i.e. a
jurisdiction-agnostic business core with the US as the worked example plus UK/EU
and India pointers; depth → **match the DSA page**.)

Outcome: full rewrites of `topics/transformers.html` (32 resources) and
`topics/starting-a-new-bank.html` (32 resources) from the template, every URL
re-verified live. The Transformers page now carries the post-2017 architecture
(RoPE, FlashAttention, MoE, scaling laws, interpretability, Mamba) alongside the
fundamentals; the bank page leads with economics that hold in any jurisdiction
and adds UK (PRA/FCA New Bank Start-up Unit) and India (RBI) primary sources next
to the US ones. Both landing-page cards refreshed with new descriptions and
`data-tags`. Fixed two rotten links inherited from the old pages (a 404 Coursera
specialization, a plain-`http://` Annotated Transformer URL).

---

## 2026-07-29 — Add topic: Machine Learning

> Add a topic on ml(machine learning).  Don't focus too much on ai, we are going
> to add it separately.

(Asked three scoping questions. Answers: deep-learning scope → **classical ML +
production/MLOps**, no DL block; theory depth → **balanced ladder** from gentle
intros to genuinely rigorous texts; card title → plain **"Machine Learning"**.)

Outcome: new `topics/machine-learning.html` with **33 resources** across all
seven sections, plus one card added to `index.html` in alphabetical position 2.
The page deliberately stays on classical, largely tabular ML and the practice of
running it in production — ISL/ESL, trees and ensembles, honest evaluation, then
Rules of ML, the hidden-technical-debt paper, Made With ML and MLOps courses.
Deep learning appears once, as a cross-link to the existing Transformers page, to
leave room for the AI topic coming separately. Three link problems found and
handled: R2D3's *A Visual Introduction to Machine Learning* was down (HTTP 522
throughout the session) and was dropped rather than shipped broken; Breiman's
*Two Cultures* turned out to be paywalled on Project Euclid, so a content-verified
free university copy is linked instead; Papers with Code is sunset (302s to
Hugging Face) and was excluded.

---

## 2026-07-29 — No dark mode

> we are not going to have dark mode for now for this site.

Outcome: settled the stale verification step that had been flagged in the two
previous sessions. `CLAUDE.md`'s "Verifying your work" section no longer tells
you to check that dark mode works — it now checks the level pills are colored
and states that the theme is deliberately fixed light, with a pointer to
`ARCHITECTURE.md`. Nothing else needed changing: `ARCHITECTURE.md` already
documented the fixed-light decision, `styles.css` has had no
`prefers-color-scheme: dark` block since the Brutalist Mono re-theme, and the
earlier `PROMPT.md` mention is a historical record that stays as written.

---

## 2026-07-29 — Add topic: Large Language Models

> Add a topic on llms in generative ai. don't focus on the non llm parts of
> generative ai, it will be added in a future topic.

(Asked three scoping questions. The picker returned empty twice — the answers
never arrived — so they were re-sent as plain text and answered `1b / 2c / 3a`:
card title → plain **"Large Language Models"**, no parenthetical; overlap with
the existing Transformers page → **self-contained, overlap freely**; emphasis →
**balanced ladder** across internals, training and application practice.)

Outcome: new `topics/large-language-models.html` with **49 resources** across all
seven sections, plus one card added to `index.html` in alphabetical position 2.
The page runs the full arc — next-token prediction, scaling laws, RLHF/DPO
alignment, prompting, chain-of-thought, RAG, agents, evals, local inference — and
states in its description that image, audio and video generation are a separate
topic still to come. Per answer 2c it deliberately repeats ~11 rows that also
appear on the Transformers page (Attention Is All You Need, GPT-3, Chinchilla,
the Illustrated Transformer, Karpathy's videos, the HF LLM Course, nanochat,
Jurafsky & Martin) so a reader landing here is never sent elsewhere for the
fundamentals; the two pages stay differently shaped, and both cross-link.

Two link problems found and handled. Stephen Wolfram's *What Is ChatGPT Doing …
and Why Does It Work?* was unreachable from this container on three attempts
(HTTP 503 via WebFetch, connection failure via curl with a browser UA) and was
dropped — then added back on a follow-up instruction:

> You can add the most probable Wolfram's link now(based on search) and if it
> does not work, we can update it later.

Search corroborates the URL and its title, so it reads as a container
reachability problem, not link rot; it is the only row on the page not opened
end-to-end, and the page now carries 50 resources. `aiengineeringbook.com`
turned out to be
a **parked domain for sale** ("A Brand New Domain!"), so *AI Engineering* is
linked via Chip Huyen's own book page instead — a 200 that would have shipped a
dead link. Stochastic Parrots 403s behind Cloudflare on the ACM DOI from here, so
a content-verified free PDF is linked (confirmed 14 pages with the correct four
authors via `pypdf`) with the ACM proceedings noted in the note.

---

## 2026-07-29 — Add topic: Generative AI (Beyond LLMs)

> Add a topic on non llm parts of generative ai. Think image, video, audio,
> diffusion models, GANs etc(haven't listed everything).

Three clarifying questions were asked and answered by the user. **Title:** the
user supplied their own wording, *Generative AI (Beyond LLMs)*, rather than any
of the three offered — it names the boundary with the existing LLM page instead
of just listing modalities, so the page's first paragraph opens on that contrast.
**Scope:** audio/music, video *and* 3D/neural rendering each get full resource
rows; ethics/copyright was not selected, so it stays a single pointer row in
Further Reading. **Emphasis:** balanced — intuition, then papers, then hands-on,
with a Tools & Interactive section.

The user also pushed back on an artificial cap: an earlier draft of the plan said
to trim the papers section to ~14 to match the LLM page's 12. That was invented,
not required — `CLAUDE.md` rule 5 forbids *padding*, which is not a ceiling on
genuine quality. The section ships all 23 verified papers, grouped into six
labelled runs (foundations, diffusion lineage, text-to-image, audio, video, 3D),
because the topic spans more model families *and* more modalities than any other
page on the site.

Outcome: `topics/generative-ai-beyond-llms.html` with **55 resources** across all
seven sections, a card added second in the landing-page grid, and one new Further
Reading row on `topics/large-language-models.html` so its "image, audio and video
generation are a separate topic" sentence finally resolves. Every link opened
before shipping: 25 arXiv pages content-checked via `citation_title`, 20 other
URLs by page title, 5 YouTube IDs via `oembed`, 4 GitHub repos via `WebFetch`.

---

## 2026-07-30 — Add topic: Artificial Intelligence

> Add a topic on AI(think Artificial Intelligence: A modern approach by Peter
> Norvig)

Four clarifying questions were asked; the user took the recommended option on all
four. **Scope: umbrella + carve-out.** Four of the six existing pages were already
AI-adjacent, so the new page sits *above* them rather than beside them: full
resource coverage for what nothing else covers — agents, search, adversarial
search, CSPs, logic and knowledge representation, planning, reasoning under
uncertainty, reinforcement learning, the history of the field, and safety at the
field level — with depth on statistical learning, deep nets, transformers, LLMs
and diffusion routed to the sibling pages instead of restated. **Title:** plain
*Artificial Intelligence*, the canonical umbrella name, which also sorts the card
first. **Cross-links:** reciprocal, on all four existing AI pages. **Emphasis:**
balanced and learning-path ordered.

The AIMA framing in the prompt drove the page's structure: the description opens
on Russell & Norvig's agent definition, then derives the classical toolkit in the
order the textbook does, and closes by naming explicitly that learning is one
technique inside that picture rather than the whole of it — the carve-out
sentence that makes the four cross-links at the bottom read as a map instead of
an afterthought.

Outcome: `topics/artificial-intelligence.html` with **41 resources** across all
seven sections, a card added first in the landing-page grid, and one Further
Reading row added to each of `machine-learning`, `transformers`,
`large-language-models` and `generative-ai-beyond-llms` (dates bumped to
2026-07-30), which closes the cross-link web — `transformers.html` had no
internal cross-links at all before this. All 39 external URLs opened before
shipping.

---

## 2026-07-30 — Add topic: Deep Learning

> * add a topic on deep learning
> * decide on updating cross links for viable existing posts

Three clarifying questions were asked. **Scope: comprehensive standalone**, against
the recommendation — the alternative was a foundations-only page that deferred
attention, LLMs and diffusion to the siblings, but the user chose a page that reads
end to end on its own and accepts the resulting overlap. In practice that means the
page runs backprop → CNNs → RNNs → attention → diffusion, with the last two carried
at survey depth (one paper each, framed as pointers) so the overlap stays a map
rather than a restatement. **Cross-links: full symmetry.** **Title collision:**
`Transformers (Deep Learning)` renamed to plain `Transformers`.

The second bullet turned out to be the more interesting half. The site's existing
cross-links were lopsided: `artificial-intelligence`, `large-language-models` and
`generative-ai-beyond-llms` each linked to all their siblings, but `machine-learning`
linked to only two and `transformers` to exactly one — an artefact of pages being
added one at a time and only ever gaining reciprocal rows. Adding an eighth page on
top of that would have made the web more ragged, so the gaps were filled in the same
pass: the six AI pages now form a complete graph, five links each. The two
non-AI pages (`data-structures-and-algorithms`, `starting-a-new-bank`) were
deliberately left isolated — "both are computer science" is a topical neighbour, not
a next step, and wiring them in would dilute what a cross-link means here.

The rename had a tail the plan caught but the obvious edit would have missed: four
sibling pages used `Transformers (Deep Learning)` as the *link text* on their
cross-link rows, so the old title survived in four places beyond the page's own
`<h1>` and `<title>`, plus once in `README.md`.

Outcome: `topics/deep-learning.html` with **49 resources** across all seven sections,
a card added third in the grid, and nine new cross-link rows spread across five
existing pages (AI +1, gen-AI +1, LLM +1, ML +3, transformers +4). The cross-link
convention was only ever convention — visible in the shipped pages, absent from
`CLAUDE.md`, `ARCHITECTURE.md` and the template — so it is now written down in the
first two. All 47 external URLs opened before shipping; 70 Playwright checks passed.

---

## 2026-08-01 — Add topic family: Crypto, Blockchain, DeFi & NFTs

> Add a topic on crypto, blockchain, DeFi, NFT, etc. and related topics from the ecosystem.

The prompt names four topics and then gestures at a fifth category ("related topics from
the ecosystem"), so the first question was how many pages that should become. Asked, and
the answers set the shape of the work:

- **Scope: seven pages**, not one omnibus page — matching how this repo already grows a
  subject area (one page per topic, reciprocally cross-linked).
- **The economics/governance page is `crypto-economics-and-daos`.** The seven-page option
  had previewed a `daos-and-token-governance` slug, but the more specific follow-up answer
  picked "Crypto Economics & DAOs", so that one won.
- **Stance: neutral, include critique.** Lead with how the technology works, and carry the
  genuinely good critical material — Diehl, Molly White, Chainalysis crime data, rekt.news
  post-mortems, the BIS and Fed papers — alongside the builder material rather than in a
  ghetto section. This follows from the house style ("accuracy first", "neutral tone")
  rather than being a departure from it.

The interesting design question was the cross-link graph. The AI family is a complete
graph, and the obvious move was to do the same here — 21 pairs, 42 rows. That would have
broken `CLAUDE.md`'s actual rule, which is not "link everything in the family" but "only
link pages that are actually a next step for each other". NFTs↔ZK and Layer 2↔DAOs fail
that test. So the crypto family is deliberately incomplete: 17 of 21 pairs, with
`blockchain-and-cryptocurrency` as a hub linking to all six siblings and the remaining
edges wired only where they earn it. `ARCHITECTURE.md` now says this explicitly, because
"the AI family is a complete graph" was previously the only worked example and read as a
requirement.

One edge crosses out of the family: `decentralized-finance` ↔ `starting-a-new-bank`. DeFi
reimplements deposits, lending and payment rails without a licence, so each page is a real
next step from the other; the bank page's date was bumped for its new row.

Outcome: seven new pages carrying **170 unique external resources**, seven cards added to
the grid in alphabetical order (the site goes 8 → 15 topics), 34 cross-link rows inside the
family plus 2 for the bank edge. Every URL was opened before shipping — which caught a
guessed arXiv ID that turned out to be a paper on epidemic forecasting, another on
fractional harmonic functions, and several plausible-looking YouTube IDs that did not
exist. `ARCHITECTURE.md` updated for the second family; `README.md` left alone, as in
previous topic-add sessions, since it enumerates neither topics nor a count.

---

## 2026-09-14 — Add topic: Structuralism and Post-Structuralism

> add a new topic for structuralism and post-structuralism

One page, not two. The prompt says "a new topic" (singular), and the two movements are
defined against each other — post-structuralism is what you get when structuralism's own
premise is applied to structuralism — so splitting them would have forced both pages to
re-explain the other. The page is ordered as one argument: Saussure's sign, the method
exported to myth and advertising, then Derrida's 1966 lecture as the hinge, then Foucault
on discourse and power.

This is the site's **first humanities topic**, and the useful finding is that the template
needed no changes at all — the same seven-section taxonomy, level pills and one-line notes
carry a philosophy page as well as a technical one. What *did* change is the link-rot
profile. Technical pages lean on arXiv, GitHub and author sites; here the good free primary
texts live on the Marxists Internet Archive, the Internet Archive, and university library
repositories, while the definitive books are all paid and behind publisher sites that block
scripted requests. Six publisher pages had to be verified in a real browser because curl and
`WebFetch` both get a Cloudflare interstitial or a silent 202.

Two links were dropped rather than shipped on a guess, and both are worth recording. The
JSTOR stable ID recalled for Lévi-Strauss's "The Structural Study of Myth" resolves to
*Traditional Ballads from Utah* — a live 200 for an unrelated 1951 article — so the essay is
not on the page at all. And two canonical essay PDFs on a university faculty page turned out,
once the first page was rendered and read, to be scans of whole in-copyright books rather
than standalone essays; both were dropped in favour of publisher pages plus legitimate free
excerpts.

Outcome: one new page with **41 resources across six sections** (no Tools & Interactive
section — nothing interactive exists for this topic that isn't padding), one card added in
alphabetical order between *Starting a New Bank* and *Transformers*, taking the site 15 → 16
topics. No cross-links: there is a tempting Saussure → distributional-semantics → word
embeddings line to the AI family, but a reader studying structuralism is not thereby ready
for `large-language-models`, and `CLAUDE.md`'s test is "a next step for each other", not a
shared idea. `ARCHITECTURE.md` updated to record the first humanities page and why it is
isolated; `README.md` left alone, as in previous topic-add sessions.

---

## 2026-09-15 — Regroup landing page cards by related topic

> Arrange the cards on the homepage so that the related topics are near each other.

No content change — a pure reordering of the 16 cards in `#topic-grid`, which had been
alphabetical since the site was built. Alphabetical order scattered the families: *Deep
Learning* sat between *Decentralized Finance* and *Ethereum*, and the six AI pages were
spread across the whole grid.

The clusters were **derived from the site's own cross-link graph** rather than invented —
each page was grouped with the pages it already links to. That gave four groups: AI &
machine learning (6, a complete graph), crypto & blockchain (7, hub-and-spoke), traditional
finance (*Starting a New Bank*, 1), and standalone topics with no cross-links at all
(*Data Structures and Algorithms*, *Structuralism and Post-Structuralism*, 2). Within each
cluster the order is a learning path — parent field first, then what builds on it — the same
principle already used for resources inside a topic page. Two adjacencies were placed
deliberately: L2 next to ZK (the strongest edge in the crypto family) and DeFi immediately
before *Starting a New Bank*, which puts the site's only cross-family edge side by side.

Grouping is source order only. Headings inside `#topic-grid` were rejected: a heading would
become a grid item, and the filter only toggles `.topic-card`, so filtering would strand
headings above hidden cards — fixing that would mean editing the inline `<script>`, which
`CLAUDE.md` forbids. Cluster boundaries are HTML comments instead, which create no boxes.
The reorder was scripted so every card block moved byte-for-byte; a verifier confirmed the
16 blocks are an identical set in a new order, with the `<script>` untouched.

Also updated the three places that documented the old rule — `CLAUDE.md`, `ARCHITECTURE.md`
and `README.md` all said "keep cards alphabetical", which would have had the next topic-add
session silently re-sort the grid and undo this. `ARCHITECTURE.md` gained a *Landing page
card order* decision section recording the cluster table and the reasoning.

---

## 2026-09-25 — Review every topic page (feedback only)

> Give a feedback on all the topics in terms of -
> - the resources - good, bad, missing
> - any gaps
> Do not make any actual changes yet.

> you can update to prompt and memory.

A read-only audit of all 16 pages: 571 resource rows, and a live check of every one of
the 519 external links. Each link was fetched with redirects followed, and every 200 was
then compared against the title it is listed under. That comparison caught two links that
return a healthy 200 but now show something else entirely: the NFT page's Beeple auction
lot is a 1990 Château Lafite-Rothschild wine lot, and the bank page's *Banking On It* link
opens a different Penguin book, *Dresden* (both its ISBN and book ID were wrong). A status
check alone would have passed both. Two ZK links are genuinely dead: Electric Coin Co.'s
*Explaining SNARKs* 404s, and `docs.circom.io` no longer exists in DNS. Several more have
moved or been renamed (a retired Coursera specialization, MakerDAO → Sky, LM Arena →
Arena AI, the Foundry Book, Cyfrin Updraft). The rest of the non-200s were scraper blocks,
confirmed through YouTube's oEmbed endpoint, `git ls-remote` and DNS-over-HTTPS rather
than assumed.

Beyond links, the review found stale copy (the AI and Deep Learning descriptions promise
"four sibling pages" and each links five), 14 shared resources between Transformers and
LLMs, advanced-heavy level mixes on GenAI, Layer 2 and DeFi, and crypto pages that missed
2024–26 events (Fusaka/PeerDAS going live, Pectra, the GENIUS Act, MiCA). Crypto
Economics & DAOs is the weakest page: it promises incentive failures and documents none.
Every suggested addition was itself checked before being recommended, which corrected
two misdated books and several guessed publisher URLs.

Outcome: no site changes. The findings, every verified replacement URL, the per-topic
backlog and the method are recorded in `memory/2026-09-25.md` for the fix pass that
follows. Also restored the missing `---` separator above the 2026-09-15 entry in this file.

---

## 2026-09-25 — Apply the review's suggestions

> Ok, start working on the suggestions.

Worked through the review in seven commits. First the eight broken or moved links, replaced
with the URLs verified during the review, and the stale "four sibling pages" copy removed. Then
the site checker was rebuilt so it could police the rest of the work: it now parses every page,
enforces the cross-link contract and reciprocity, and has an `--online` mode that compares each
live page title with the listed resource — the check that would have caught the recycled
Christie's and Penguin URLs. Its first real run also exposed a bug in itself (a redirect loop on
occ.gov counted as a dead link), fixed with a test.

The content pass added 89 resources across all 16 pages (571 → 660), every one fetched before it
shipped. The AI pages gained what their own descriptions promised but didn't deliver (probabilistic
reasoning, ViT and a primary mixture-of-experts paper, Constitutional AI, the autoregressive image
family), current course editions, and a Transformers page that no longer repeats the LLM page.
The crypto pages caught up with 2024–26 — PeerDAS shipping, account abstraction, MiCA, the GENIUS
Act, the spot-ETF approval — and the DAO page finally documents failures instead of only theory.
The bank page gained a bank failure (SVB), a BaaS failure (Synapse), the OCC and ECB licensing
routes and AML; DSA gained interview preparation; structuralism gained "The Structural Study of
Myth", missing since the page was written, now verified through Crossref.

A real-browser pass over every page at desktop and phone widths found two older bugs: a 58px
horizontal overflow on phones (fixed with one CSS rule) and Markdown-style `*emphasis*` rendering
as literal asterisks on three pages. Four resources were left out because no available client
could verify them; they, the new-topic suggestions and a possible DSA ↔ AI cross-link are
recorded in `memory/2026-09-25.md` for the user to decide. A new `LEARNINGS.md` collects the
link-verification lessons so the next session doesn't have to rediscover them.

---

## 2026-09-25 — Add Genetic Algorithms and Genetic Programming

> add a topic for genetic algorithm and genetic programming.

Planned first (the plan was approved as written), then built. The new page opens with the GA
loop (population, fitness, selection, crossover, mutation) and GP as the same loop run over
programs, then lists 53 external resources: beginner books (Mitchell, Luke's free *Essentials
of Metaheuristics*), the textbooks (Eiben & Smith, the free *Field Guide to Genetic
Programming*), the founding texts (Holland, Goldberg, Koza), and primary papers from Whitley's
tutorial and Koza's first GP paper through NEAT, NSGA-II, novelty search and Schmidt & Lipson's
symbolic regression to FunSearch and AlphaEvolve. Every link was checked first. Publishers that
block every client here (MIT Press, Packt, IEEE, Science, Springer, Nature) were confirmed
through Crossref, doi.org redirects, Open Library ISBNs, search-index hits and the book's own
repo. Several candidates were dropped: a textbook companion site whose domain now points at a
restaurant, three dead paper hosts, and IJCAI's copy of Koza's paper, which turned out to be a
single page (Koza's own complete copy is linked instead).

The page joins the AI cluster with four reciprocal cross-links (AI, ML, Deep Learning, LLMs), and
its card is the last one in that cluster. Transformers and GenAI were left unlinked. A link to
Data Structures and Algorithms was plausible but is left for the user to decide. The checker
reports 17 pages and 37 reciprocal pairs; the `--online` sweep has 0 FAIL, and the new page's only
non-OK results are the expected bot-wall SKIPs. A browser pass at 1280px and 375px was clean.

---

## 2026-09-26 — Should GA and GP be separate topics? (advice only, no site changes)

> should generic algorithms and genetic programming be separate topics or they make more sense
> together? Do not make any changes yet.
> https://digster.github.io/topic-references/topics/genetic-algorithms-and-genetic-programming.html

Asked in a different session that was opened in the wrong repo, so it answered from the live
page without this repo attached. The user pasted the answer here to be recorded.

Outcome: **keep them together.** GP is the GA loop run over programs (expression trees)
instead of fixed-length strings, and Koza introduced it that way. Splitting would duplicate
most of the page (Eiben & Smith, Luke, No Free Lunch, NSGA-II, specification gaming, DEAP,
pymoo), and a GP-only page would be thin, with about 9–10 of the 53 external resources. The
bigger issue is that the title undersells the page: it covers evolutionary computation as a
whole. Classic GA is about a third of it; the rest is GP and symbolic regression,
neuroevolution and open-ended search, evolution strategies, and LLM-guided program evolution.
The recommendation was to retitle the page now (e.g. "Evolutionary Computation (Genetic
Algorithms and Genetic Programming)") or mark the GP-specific rows. If it grows later, split by
research community, not GA vs GP: neuroevolution and open-ended search first, then program
evolution and algorithm discovery (GP plus FunSearch/AlphaEvolve). No page, `index.html` or doc
was changed. The full analysis is in `memory/2026-09-26.md`.

---

## 2026-09-26 — Add a Computer Vision topic

> Add a topic on computer vision.

Planned first; after the user dismissed a clarifying question, the plan was built as written
("Work on the plan."). The new page opens with what makes vision hard and its two traditions,
geometry and recognition, and how they are now meeting. It then lists 55 external resources along a
learning path: Fei-Fei Li's memoir and the free Torralba–Isola–Freeman and Szeliski textbooks,
Hartley & Zisserman for geometry, then primary papers from Papert's 1966 *Summer Vision Project*,
SIFT, RANSAC and Viola–Jones through ImageNet, U-Net, the R-CNN line, YOLO and COLMAP to ViT, DETR,
CLIP, DINOv2, Segment Anything, LLaVA and VGGT. Articles, lectures (Nayar, Johnson, Geiger,
Stachniss), courses (Kaggle, OpenCV, Hugging Face, CS231n, CS231A notes, a PyTorch detection
tutorial), tools and further reading (CVF Open Access, surveys, ImageNet's generalisation and
texture-bias results, *Gender Shades*, *Excavating AI*) round it out. Every link was checked first;
the three bot-walled ones (ACM, Kaggle, Packt) were confirmed through Crossref and OpenAlex, the live
page title, and an Open Library ISBN plus the book's official repo.

The page joins the AI cluster with six reciprocal cross-links (AI, ML, Deep Learning, Transformers,
LLMs, GenAI), so the original six pages plus Computer Vision are still a complete graph; GA/GP is
left unlinked. Its card sits between LLMs and GenAI. The checker reports 18 pages and 43 reciprocal
pairs; the `--online` sweep has 0 FAIL, and a browser pass at 1280px and 375px was clean.

---

## 2026-09-27 — Add a Reinforcement Learning topic

> add a topic on reinforcement learning.

Planned first; the user approved with "implement the plan." The new page explains RL as learning
by trial and error from a reward (agent, environment, policy, delayed credit, exploring versus
exploiting, MDPs and value functions), its two roots and Barto and Sutton's 2024 Turing Award, the
deep-RL milestones and RL's role in post-training language models, and why it is hard to get
working. It then lists 51 external resources along a learning path: Morales, Sutton & Barto, Lapan,
Kochenderfer's free *Algorithms for Decision Making*, Murphy's free overview, *Bandit Algorithms* and
the MARL book; primary papers from Sutton's 1988 TD paper, Q-learning, TD-Gammon and the policy
gradient theorem through DQN, PPO, SAC, AlphaZero, DreamerV3 and champion drone racing to
Christiano's RLHF paper, GRPO and two evaluation critiques; articles (Karpathy's *Pong from Pixels*,
Weng, Distill, Irpan, reward hacking, Raschka, PPO's 37 details, RL debugging), lectures
(hide-and-seek, Mutual Information, DeepMind × UCL 2021, Abbeel, Schulman ×2), courses (Hugging
Face, Alberta, Spinning Up, PyTorch DQN, CS234, CS 185/285, CS224R), tools (an in-browser
playground, Gymnasium, Stable-Baselines3, CleanRL, TRL) and further reading (RL theory, Bertsekas,
offline RL, *Era of Experience*). Every link was checked first; the bot-walled ones (ACM, Packt,
Nature, ScienceDirect) were confirmed through Crossref, OpenAlex, doi.org and search-index hits.

The page joins the AI cluster with five reciprocal cross-links (AI, ML, Deep Learning, LLMs, GA/GP);
Transformers, GenAI and CV are left unlinked, and an RL ↔ DSA edge is left to the user. Its card sits
between GenAI and GA/GP, so the two reward-driven branches sit together. The checker reports 19
pages and 48 reciprocal pairs; the `--online` sweep has 0 FAIL, and the new page's only
non-OK results are the five expected bot-wall SKIPs; a browser pass at 1280px and 375px was clean.

---

## 2026-09-27 — Add a Critical Theory topic

> add a topic on critical theory.

Planned first. "Critical theory" has a narrow meaning (the Frankfurt School) and a broad one
(any theory that criticises society in order to change it), so the scope was asked before any
research. The user chose **"Frankfurt School + heirs"**: the page is built around the school's
generations and ends with a short part on the feminist, critical race, postcolonial and queer
theory that took up the name. After the plan was written, the user asked twice to reread the
question and its choices; the plan-approval prompt was hiding the text replies, so the exact
wording was put at the top of the plan file for them to read and then removed on request. The
user then approved with "implement the plan."

The new page explains the Institute for Social Research (1923), Horkheimer's 1937 contrast
between critical and "traditional" theory, exile and the question of why fascism and mass
culture came instead of revolution; then Habermas (who died on 14 March 2026, confirmed on the
Kyoto Prize's official notice and in the SEP) and his quarrel with Foucault and Derrida, Honneth
and Fraser on recognition, and the broad sense of the term. It lists 47 external resources:
Bronner, Jeffries, Jay, *Dialectic of Enlightenment*, *Minima Moralia*, *The Authoritarian
Personality*, *One-Dimensional Man*, *Structural Transformation*, Honneth, Fraser & Honneth,
Jaeggi and Geuss; free primary texts from Marx's 1843 letter, Lukács, Horkheimer's 1931 address,
Benjamin ×2, "The Culture Industry" and "Repressive Tolerance", Habermas's Kyoto lecture and
three JSTOR papers; SEP/IEP entries and Alex Ross's *New Yorker* essay; three videos and two
courses (Yale ENGL 300, *Philosophize This!*); and a Further Reading section that follows the
name into feminist, critical race, postcolonial and queer theory, adds Kołakowski's critique and
Martin Jay on the "cultural Marxism" conspiracy theory. Horkheimer's "Traditional and Critical
Theory" has no legitimate free copy and its publisher can't be reached from here, so it is named
in a note rather than linked.

The page is cross-linked both ways with Structuralism and Post-Structuralism — the two
traditions argued with each other directly, so each is a next step from the other — and the two
now form a **Humanities** cluster on the landing page, before the Standalone group (which keeps
DSA only). The checker reports 20 pages and 49 reciprocal pairs; the `--online` sweep has 0 FAIL,
and the new page's only non-OK results are nine expected bot-wall SKIPs; a browser pass at 1280px
and 375px was clean.

---

## 2026-12-07 — Add a World Models topic

> Plan to add a topic on world models.

Planned first. The plan settled four choices up front: a broad scope (model-based RL,
interactive generative world simulators, JEPA, and the debate over whether LLMs and video models
learn a world model at all), six reciprocal cross-links (RL, Generative AI, Deep Learning, LLMs,
Computer Vision, AI), a card between Generative AI and Reinforcement Learning, and committing on
the session's assigned branch. The user approved the plan as written.

The new page explains a world model as a learned internal simulator: it predicts what happens
next given the current situation and an action, so an agent can plan and practise in imagination.
It traces the idea from Craik's "small-scale model" (1943), Tolman's cognitive maps and Sutton's
Dyna to Ha & Schmidhuber's 2018 paper. It then covers the three lines of work the term names
today, and why the field is hard: compounding errors, model exploitation, physics that only looks
right, and no agreed definition. It lists 54 external resources along a learning path:

- **Books:** Bennett and Plaat.
- **Papers:** 21, from Tolman and Dyna through Dreamer, MuZero, DreamerV3, DayDreamer, TD-MPC2
  and Dreamer 4; Genie, GameNGen, UniSim, GAIA-1 and Cosmos; LeCun's 2022 position paper,
  V-JEPA 2 and LeWorldModel; Othello-GPT, Vafa et al.'s taxi-map test and Richens et al.'s
  proof; and Kang et al. on physical laws.
- **Articles:** Quanta, Melanie Mitchell, Fei-Fei Li, Genie 3, Waymo, OpenAI's Sora report
  (noting the app's March 2026 shutdown), BAIR, Schmidhuber, and two Othello-GPT posts.
- **Videos:** Fei-Fei Li, Yannic Kilcher, LeCun at ETH Zurich, Hafner, and the TWIML podcast on
  Genie 3.
- **Courses:** the ICML 2020 model-based RL tutorial, NYU's deep learning course, the NeurIPS 2023
  tutorial, and Penn's Fall 2026 CIS 6280.
- **Tools:** DIAMOND, DreamerV3, the Othello-GPT notebook, Genie 4 and Marble.
- **Further reading:** surveys, a critique, Battaglia et al., Lake et al., and LeCun & Fung's
  2026 *AI Magazine* paper.

Every link was checked first. The bot-walled ones (OpenReview, Wiley, PNAS) were confirmed
through search-index hits, Crossref, OpenAlex and Europe PMC.

The page is cross-linked both ways with six AI-cluster pages. Its card sits between Generative
AI and Reinforcement Learning, the two pages it bridges. The checker reports 21 pages and 55
reciprocal pairs. In the `--online` sweep the new page has no FAIL, and each of its four non-OK
results is explained. A browser pass at 1280px and 375px was clean.

---

## 2026-12-07 — Refresh the links flagged by the World Models sweep

> work on the follow up task.

The follow-up came from the World Models session's `--online` sweep. It flagged a 404 on the
Structuralism page, eight cross-site redirects, a generic "DSpace" title, and a present-tense
Sora mention on the Generative AI page. Each was checked before anything changed:

- **Columbia University Press** (Saussure's *Course in General Linguistics*): the 404 was
  transient. The same URL now returns the right edition (Baskin's translation, edited by Meisel
  and Saussy, 336-page paperback), so the link was kept unchanged.
- **a16z crypto → a16z Frontier** (rebranded October 2026): the four canon and SNARK articles kept
  their slugs, titles, authors and dates. Their URLs and source lines were updated on the DAO, NFT
  and ZK pages, and the note naming Kominers's role now says a16z Frontier (his profile confirms
  it).
- **L2BEAT → ETHBEAT** (rebranded November 2026; the site's own title says "formerly L2BEAT"):
  the four Layer 2 page links now point to `ethbeat.org`, the names say both, a dated note
  records the change, and the landing card's tags gained `ethbeat`.
- **JHU's Derrida recordings:** couldn't be verified from here. Every handle, real or invented,
  returns the same "DSpace" shell, and Cloudflare blocks every other route. The link is kept
  (it was browser-verified in September) and listed for a browser check.
- **Sora:** the Generative AI page's DiT note now says the Sora app and API were shut down in
  March 2026.

The transient errors from the sweep were rechecked. Scholarpedia, algorithmsbook.com, otexts.com
and bishopbook.com load again; image-net.org refuses this environment but still resolves and is
archived, so it is listed for a browser check.

---

## 2026-12-15 — Editorial review of every topic (feedback document only, no site changes)

> Think of yourself as an editor and go through the repo and see if there are any improvements or
> updates that can be done to the various topics. Do not edit but create a new feedback
> document/artifact which can be worked on by an AI model later on to act on the feedback.

All 21 topic pages, the landing page and the docs were read as an editor would read them, and the
findings were written up as a work list at `feedback/2026-12-15-editorial-review.md`. No topic
page, `index.html`, `styles.css`, the template or the checker was changed.

The document is built for a later session to act on: every item has an ID, a priority and a
checkbox, and an evidence label — `[Checked]` (confirmed against a live source on the day) or
`[Lead]` (unverified). Candidate resources are named but deliberately not linked, so nothing
ships on a guessed URL.

- **Corrections (12):** a figure count on the LLM page that contradicts the Transformers page and
  the book's own site; an editor's "check whether…" left in a bank-page note; the Yellow Paper
  called "the authority" although its repo says it is out of date; an "HTTP-only" note for a site
  that now serves HTTPS; Gitcoin described as it was before its 2025 wind-down; a newer PyTorch
  edition of Géron's book; and six smaller ones.
- **Refresh calendar (7):** Willison's year-in-review, *Algorithms for Optimization* 2nd ed.
  (5 January 2027), Ethereum's Glamsterdam upgrade (tentatively 26 January 2027, four pages),
  course terms, and the annual reports.
- **Site-wide (18):** three level-pill conventions; cross-links ordered by creation date;
  descriptions and notes that have outgrown the contract's limits; 11 rows shared by the
  Transformers and LLM pages; Coursera cost claims after the audit option changed; search tags
  with no matching content; five links that can move to HTTPS.
- **Page by page:** gaps and candidates for all 21 pages, the largest being that no page in the
  crypto cluster mentions FTX.
- **Owner decisions (7)**, new-topic suggestions (8) and checker ideas (9).

---

## 2026-12-15 — Review of the project's `CLAUDE.md` (feedback document only)

> Similarly, also give a feedback/improvements for the project's claude file. Do not update it
> yet.

`CLAUDE.md` was read against what the repo actually does and the findings were written to
`feedback/2026-12-15-claude-md-review.md`. `CLAUDE.md` itself was not changed.

The main finding: rules that are specific, show the exact shape and are checked have held on all
21 pages; rules stated as an adjective or a bare number (description and note length, "optional"
pills, open-ended search tags, what `Last updated` means) have drifted. The document also lists
situations the file does not cover (refreshes, overlap between pages, freshness, where
documentation and courses go), statements in it that are stale, a housekeeping section that
depends on a file outside the repo, eleven rules the checker could enforce today, and nine
decisions for the owner.

---

## 2026-12-15 — Apply the `CLAUDE.md` review, then re-check the topic feedback

> Work on the whole claude file feedback and after that review if it changes any of the topic
> feedback that you had given.


---

## 2026-12-16 — Act on the editorial review of the topic pages

> Work on the whole feedback for the topic fixes.

> continue

---

## 2026-12-16 — Log the rows taken off pages

> You mentioned you cut some resources in generative AI and other places. Can you log it
> somewhere?

---

## 2026-12-16 — Should the size ceiling rise for big topics? (advice)

> It's fine. We can skip the prompt engineering course. Also, in terms of the limits of the
> resources, don't you think if a topic warrants a certain number of resources and there are a
> good number of resources, the ceiling should be raised?

---

## 2026-12-16 — Raise the Generative AI ceiling; add an in-page jump list

> Yes, raise it, and you can also add the in page jump list.

---

## 2026-12-28 — In-depth review of the content (feedback document only)

> Do an in-depth review of the content.

---

## 2026-12-28 — Act on the whole content review

> Okay, work on everything.

---

## 2026-12-29 — Plan a Robotics topic (plan only)

> plan to add a topic on robotics and wait for my word.

---

## 2026-12-29 — Build the Robotics page, with hardware

> Yes, but also, point number 4 will be good to have.

---

## 2026-12-29 — Raise the Robotics ceiling for the rows worth it

> If things that were mentioned to be left out to be under sixty are genuinely worth it, make an exception for those(only the ones worth it).

---

## 2026-12-29 — Label the unverified Robotics links on the page

> Also the links that block scripts, if they are worth it list them, but mention in the brackets that they could not be verified instead of adding them in the backlog(if they are really worth it).

---

## 2026-12-29 — Make the unverified-link rule site-wide

> Yes, the rule can be made that unverified links can be kept if they are really worth it. Rest can go to backlog.

---

## 2026-12-30 — Which resources did the 60-row limit keep out? (advice)

> Can you go through the topics and look for the resources that were worth adding but were not added because of the 60 resources limit?

---

## 2026-12-30 — Add the six left-out resources

> Yes, add all six to their pages
