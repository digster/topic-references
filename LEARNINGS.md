# Learnings

Things this codebase has taught us the hard way. Read before adding or refreshing resources.
Most of it is about one problem: **proving a link is right, not just alive.**

## A 200 is not proof

- **URLs get recycled.** A Christie's lot URL for Beeple's *Everydays* later served a 1990
  Château Lafite-Rothschild wine lot, and a Penguin URL for *Banking On It* served Sinclair
  McKay's *Dresden*. Both returned a healthy 200. Always compare the live page title with the
  resource you think you're linking; `tests/check_site.py --online` does this automatically.
- **Penguin UK routes by ISBN and reuses its numeric book IDs.** Verify the ISBN in the URL, not
  just the ID. Penguin Random House US is the same: a guessed `/books/<id>/` served a children's
  book, while `penguinrandomhouse.com/books/isbn/<isbn>` redirects to the right page. Christie's
  online sales use the stable `onlineonly.christies.com/s/<sale>/<lot>/<id>` form.
- **Soft redirects to a home page.** Some hosts (occ.gov) bounce deep links to their home page
  for scripted clients. The status is 200 and a menu item can even contain your keyword. If the
  final URL is the site root, you have not verified anything.
- **Soft-404s.** Several unrelated paths returning byte-identical pages means an error page.
  JHU's DSpace repository (`jscholarship.library.jhu.edu`) is the extreme case: a real handle, a
  made-up one and `1774.2/1` all return the same 2,221-byte 200 page titled "DSpace". Cloudflare
  blocks its REST API, its OAI-PMH feed and headless Chromium, and the global Handle System
  doesn't know its prefix, so only a real browser can confirm an item there.
- **Publishers can route by ISBN and soft-404 unknown ones.** Columbia University Press's
  `/book/<slug>/<isbn>/` redirects a wrong slug to the right one, and an unknown ISBN returns a 200
  with an empty title ("| Columbia University Press"), which the title check catches. Its rebuilt
  site also returned two transient 404s for a live book page on 2026-12-07, so retry a publisher
  404 before replacing the link.
- **Lapsed domains redirect somewhere unrelated.** The companion site of a standard textbook
  (`evolutionarycomputation.org`) now lands on a restaurant; `ti.arc.nasa.gov` paper links
  soft-redirect to NASA's home page; `picbreeder.org` now opens a different project. The
  checker's cross-site `WARN` catches these — never wave one through.
- **Check who uploaded a video.** oEmbed's `author_name` separates the creator's channel from a
  re-upload. For 1990s SIGGRAPH work the Internet Archive's `siggraph` collection is the official
  copy (used for Karl Sims's *Evolved Virtual Creatures*).
- **A URL printed in a paper can die.** The Segment Anything abstract still points at
  `segment-anything.com`, which no longer resolves; Meta's demo moved to
  `aidemos.meta.com/segment-anything/`. Don't copy project links from a paper without fetching them.
- **Playlist titles can be wrong, and search hits can be copies.** Google DeepMind's own playlist
  for the *RL Lecture Series 2021* is titled "Deep Learning Lecture Series 2021" on YouTube, while
  the top search results for the course were playlists re-uploaded by individuals. List the
  playlist's `videoId`s from its page and oEmbed each one: the video titles and `author_name`
  settle both questions.
- **Official hubs die quietly too.** `deepmind.com/learning-resources/…` pages and `dpmd.ai`
  short links now redirect to deepmind.google's home page — the site-root rule above applies.
- **No `<title>` means the title check can't help.** `fpcv.cs.columbia.edu` has no title element,
  so the checker passes it on content type alone. Confirm such pages by their body text. A page
  under 5 KB with no title is now a `WARN`: it is usually a shell that JavaScript fills in.
- **Client-rendered pages verify only their title.** STARK 101, Tally's docs, the CBECI and
  politybooks.com return a near-empty shell to scripts. Keep the note's claims to what the title,
  the ISBN record or another source confirms; a feature list you could not read stays out.
- **Meta-refresh redirects are a 200 too.** marcuse.org's old `/herbert/pubs/60spubs/…` URLs
  answer 200 with a "Redirecting…" page and a meta refresh to `/herbert/publications/1960s/…`.
  It is the same host, so the cross-site `WARN` can't catch it; a `<title>` of "Redirecting…"
  is the tell. Link the destination. Course sites do it across hosts too: `defi-learning.org`
  refreshes to `/f22`, `zk-learning.org` to `rdi.berkeley.edu/zk-learning`. A refresh to the
  *same* page is a bot challenge (justice.gov), which the checker reports as `SKIP`.
- **Encyclopedias move and rewrite entries.** IEP's `/frankfur/` now redirects to
  `/critical-theory-frankfurt-school/`, and the SEP replaced its *Critical Theory* entry
  outright in 2023 (new authors). Recheck slugs and author names in source lines on a refresh.
- **Web headlines differ from print titles.** The New Yorker's "The Naysayers" (its `og:title`)
  serves the `<title>` "Pop Culture and Power". Keep the print title and name the magazine in the
  source line, so the title check still has words in common.
- **arXiv titles change between versions.** METR's "Measuring AI Ability to Complete Long Tasks"
  became "…Long Software Tasks" in a later version. Take the title from the current abstract page,
  and the venue only from its Comments field.
- **Wrong identifiers look plausible.** A guessed JSTOR stable ID and a guessed ISBN each
  resolved to a real but unrelated work. For DOIs and JSTOR IDs, confirm the metadata through
  Crossref (`https://api.crossref.org/works/<doi>`), which returns title, journal, volume and
  pages without touching the bot-walled publisher.

- **A living page can announce its own death.** Five rows passed every sweep in December 2026 while
  the thing was closing or abandoned: Marble (the notice is only in its docs), Tally (now Cactus),
  Anthropic's prompt tutorial (a banner in the README), Solidity Patterns and Consensys's best
  practices (a line at the top). `--online` now lists such notices, but a client-rendered page hides
  them, so still search "<name> shut down" at each refresh.
- **A course can be live and unfinished.** Hugging Face's Robotics Course answers `200` and describes
  the whole syllabus, but its own table marked the later units "Coming Soon" in December 2026. Read
  the unit list before calling something a course.
- **"Free" on the author's site has terms.** *Introduction to Autonomous Robots* looks like a free
  book, but its README says no PDF may be posted, only the source. *Modern Robotics*' PDF is stamped
  "personal use only", so link the authors' page, not the file.
- **The right title on the wrong document.** A PDF named `1966-StructureSignAndPlay.pdf`, headed with
  the essay's full citation, was a reader's bullet-point notes on Derrida's essay plus a licence.
  Read past page one of any free copy, and check for a translator's credit at the end.
- **Quotation marks need the source open.** A famous line was quoted from memory with one word wrong
  ("tiny" for "small"). Copy quotations from the document, never from recall.

## Verifying through bot walls, without disabling TLS

- **YouTube** rate-limits page loads; use `https://www.youtube.com/oembed?format=json&url=…`,
  which returns the real title and channel. A 401 can just mean embedding is disabled.
- **Dating a video without its watch page** (which answers 429 or a sign-in): a playlist's RSS feed
  (`youtube.com/feeds/videos.xml?playlist_id=…`) gives exact dates; the creator's own site often
  does too; and `archive.org/wayback/available?url=…&timestamp=20060101` returns the earliest
  capture, a firm upper bound. If none settles the year, write `(undated)`.
- **GitHub** returns 403 to scripted page loads; use `git ls-remote https://github.com/o/r HEAD`
  for existence and `raw.githubusercontent.com` for file contents.
- **Cloudflare, Akamai and similar** block curl and Python differently: a host can pass curl and
  fail `urllib` (otexts.com, nature.com), or the reverse. When both fail, `WebFetch` sometimes
  gets through (it verified the SEC and OCC pages). If nothing verifies a host, label the
  row or leave it out (`CLAUDE.md`, *Unverified links*). Never ship on a guess.
- **Some publishers block every client here** — MIT Press, Packt, IEEE Xplore (a `202`
  challenge), `science.org`, `direct.mit.edu` and Springer book pages refuse curl, `urllib` *and*
  `WebFetch`. For a paper, confirm the DOI through Crossref and link where `https://doi.org/<doi>`
  redirects (`curl -o /dev/null -w '%{redirect_url}'`). For a book, confirm the ISBN at
  `https://openlibrary.org/isbn/<isbn>.json` (follow redirects) *and* find the exact URL in a
  search index or an official source such as the publisher's repo for the book.
- **More hosts that refuse every client here:** `sup.org` (a Vercel Security Checkpoint `429`
  for curl *and* `WebFetch`), `bloomsbury.com` (Cloudflare; `WebFetch` can't reach it and
  `WebSearch` refuses the domain, as it does `theguardian.com`). `politybooks.com` is a
  client-rendered app: a 200 with an empty `<title>`, which the checker passes on status alone.
  Confirm these books through the Open Library ISBN plus a search-index hit for the exact URL.
  YouTube watch pages and `yt-dlp` now demand a sign-in; oEmbed still gives title and channel,
  but not duration or language.
- **Springer articles sit behind a cookie redirect.** `link.springer.com/article/…` and its PDFs
  bounce through `idp.springer.com`, which curl, `urllib` and `WebFetch` can't complete, so an
  OpenAlex "bronze" (free-to-read) label can't be confirmed from here. For the classic
  *Machine Learning* papers, the authors' own copies verify cleanly (Sutton's and Dayan's pages);
  a garbled text layer can be checked by rendering page 1 with `uv run --with pymupdf`.
- **Venues come from the arXiv "Comments" field, or not at all.** "ICLR 2023 oral", "To appear in
  ICML 2025" and "NeurIPS 2024 (Spotlight)" are stated there by the authors. Where the field is
  silent (Vafa et al. 2024), leave the venue out of the source line rather than recalling one.
  An award is worth naming only when the conference itself says so (ICML's session page tags
  Genie "Best Paper"; ICLR's awards post lists UniSim).
- **OpenAlex `referenced_works` checks a citation claim behind a bot wall.** Wiley blocks every
  client here, but `api.openalex.org/works/doi:<doi>?select=referenced_works` listed the works
  LeCun & Fung's 2026 *AI Magazine* paper cites, which confirmed it cites LeWorldModel.
- **OpenAlex finds the legitimate free copy.** `https://api.openalex.org/works/doi:<doi>` reports
  whether a paper is open access and where (e.g. a university repository), with no key or email.
  Check it before calling a paper paywalled or hunting for a copy by hand. (`api.github.com`
  403s here; use `git ls-remote` and `raw.githubusercontent.com` instead.)
- **A host can refuse this environment and still be alive.** Every connection to
  `www.image-net.org`, root included, was reset from here in December 2026, but the name still
  resolved and the Wayback Machine had captured the ImageNet PDF with a 200 in October
  (`https://archive.org/wayback/available?url=<url>`). Treat that as an environment block and
  list it for a browser check.
- **Dead domain or bad connection?** Resolve the host (`socket.getaddrinfo`, or DNS-over-HTTPS
  via `https://dns.google/resolve?name=<host>&type=A`). NXDOMAIN (`Status: 3`) means dead, as
  with `docs.circom.io`. A reset or timeout means retry, and several transient resets
  (rekt.news, zkhack.dev, stephendiehl.com) passed on the second try.
- **A 406 can just be user-agent filtering.** `szeliski.org` and `export.arxiv.org` answer curl's
  default agent with 406; the checker's browser-like headers get a 200 from szeliski.org. For
  arXiv metadata in bulk, read the `citation_title` / `citation_author` / `citation_date` meta tags
  on `arxiv.org/abs/<id>` instead of the export API. `ai.meta.com/research/…` returns 400 to scripts.
- **Certificate failures aren't dead links, but keep them out of the sweep.** `web.eecs.umich.edu`
  (incomplete chain) and `vision.stanford.edu` (certificate for another host) fail verification from
  scripts. Link an equivalent that verifies — the course's YouTube playlist, another university's
  copy of the same PDF — rather than adding a known `ERROR`.
- **OpenReview now challenges every script.** Both `openreview.net/forum?id=…` and the
  `api2.openreview.net` notes API answer with "Verifying your browser" (a 403
  `ChallengeRequiredError` from the API). Confirm a forum ID through a search-index hit for the
  exact URL, as with LeCun's *A Path Towards Autonomous Machine Intelligence* (`BZ5a1r-kVsf`).
- **Intermittent 503s are not dead links.** `incompleteideas.net` (Sutton's papers and book)
  alternated 503 and 200 for the same PDF within a minute. Retry with a pause; a 200 that returns
  the same byte count as the copy you read confirms it is the same file.
- **Files inside a GitHub repo are a `SKIP`.** `git ls-remote` covers repository URLs, but a
  `github.com/<o>/<r>/blob/…` file link gets a 403 page load. Verify the file through
  `raw.githubusercontent.com` (same path, without `blob/`). Its Colab link passes with the generic
  title "Google Colab", which is no better.
- **Google Sites pages are titled "Home"**, so the checker `WARN`s on them (the ICML 2020
  model-based RL tutorial). Confirm them by the body text: the title, presenters and venue are
  in the page.
- **Headless Chromium here doesn't trust the session proxy's CA.** Don't work around it by
  ignoring certificate errors. Use curl, `urllib` (which honours `SSL_CERT_FILE`) or `WebFetch`
  instead. Localhost needs no proxy (`--no-proxy-server`) for browser checks of the site itself.
- **A screenshot taken right after a hover catches the transition.** The jump-list chips (and the
  cards) animate their colours over 0.12s, so an immediate capture showed white text on a
  half-faded blue that looked unreadable. Wait about 300 ms, or read the computed colours,
  before judging contrast.

- **Test jump links with reduced motion.** The page scrolls smoothly, so a script that measures after
  a fixed wait reports chips landing hundreds of pixels off. Open the context with
  `reducedMotion: 'reduce'`.

## PDFs

- `pdftotext`/`pdftoppm` aren't installed; use `uv run --with pypdf --with cryptography`
  (the extra `cryptography` avoids a clash with the system package).
- **Scans have no text layer.** Extract the page-1 image (`page.images`), view it, then delete
  it. Never trust PDF metadata: titles often just echo the filename.
- **An official host can serve an incomplete PDF.** IJCAI's own file for Koza's 1989 paper is
  one page of a seven-page paper; the author's copy is complete. Check the page count, not just
  that the response is a PDF.
- **`WebFetch` can't read PDFs** (it only saves the binary), and 1990s Ghostscript PDFs can use
  font encodings that garble text extraction. If the text won't come out, confirm the file
  through the host's own page that links it — a group's publication list, a proceedings contents
  page.
- **Official lecture PDFs exist for prize and named lectures.** The Kyoto Prize hosts each
  laureate's lecture script (`kyotoprize.org/wp-content/uploads/2019/07/<year>_<A|B|C>.pdf`,
  C = Arts and Philosophy) and the Tanner Lectures host their texts. The Kyoto files are
  bilingual OCR with the Japanese first — Habermas's English starts on page 13 — so say where.
- **Free-copy rule** — now golden rule 6 in `CLAUDE.md`. The cases that tested it: scans of
  whole in-print books or chapters on course sites, and copies stamped with JSTOR's "personal use
  only" terms. Link the publisher or JSTOR record instead and state the cost.

## Content pitfalls

- **Descriptions go stale when they count things.** "The four sibling pages" stayed in two
  descriptions after a fifth page was added. Don't hard-code counts of other pages.
- **A rule nobody can count is a rule that drifts.** "2–4 sentences" and "one line" were in the
  contract from the start and no page met them by December 2026, while every rule that showed an
  HTML example had held. When adding a rule, give it an example or a checker limit — and set the
  limit at what good pages already do, not at an ideal none of them meets.
- **A regex `\S` matches a quote.** `content="[^"]*\S[^"]*"` accepted an empty attribute by
  letting `\S` consume the closing quote. Exclude the delimiter explicitly: `[^"\s]`.
- **People die; descriptions say "is".** Habermas died on 14 March 2026, which only turned up
  because the Kyoto Prize's notice appeared while verifying his lecture. When a page names
  living thinkers, look for an obituary (the SEP now reads "b. 1929, d. 2026").
- **marxists.org's layout is uneven.** Its "Value of Knowledge" `works/ge/` folder has only
  `benjamin.htm`; Horkheimer, Adorno, Marcuse and Habermas live under
  `reference/archive/<name>/`, listed from `subject/frankfurt-school/`. Horkheimer's
  "Traditional and Critical Theory" has no legitimate free copy anywhere — only course-site
  scans — so it is named in a note rather than linked.
- **Markdown habits leak into HTML.** `*word*` renders as literal asterisks; use `<em>`.
- **Long unbroken tokens overflow on phones.** A repo path in a note widened a page by 58px
  at 375px. `styles.css` now sets `overflow-wrap: anywhere` on `.resource-item`, but check new
  pages at phone width anyway.
- **Semester-scoped course URLs rot** (`/sp26/`, `/autumn2025/`). Prefer the current edition
  and date it in the source line; keep an older recording in the note if it's still the classic.
  The public videos are often from a different term than the page (CS234 is Winter 2026 on its
  site, but its public lectures are Spring 2024), so date the videos separately in the note.
- **The landing search treats short queries differently.** It used to be a substring match
  throughout, so `ppo` matched "support" and "opposition", and `ai` matched 16 of 21 cards. Since
  2026-12-15 a query of three characters or fewer must match the start of a word; longer queries
  are still substring matches, so a four-letter fragment can still hit inside a word. When
  checking a new card's tags, try one acronym and one distinctive longer query such as `grpo`.
- **Fast-moving fields need a date check on every refresh**: Ethereum upgrades (Pectra, Fusaka),
  regulation (MiCA, the GENIUS Act), rebrands (MakerDAO → Sky, LM Arena → Arena AI) and retired
  courses (Coursera's MLOps specialization) all changed after the pages were written. Whole
  domains move with a rebrand: a16z crypto became a16z Frontier (`a16zfrontier.com`, October
  2026) and L2BEAT became ETHBEAT (`ethbeat.org`, November 2026). Confirm a cross-site redirect
  on the destination itself (ETHBEAT's own title says "formerly L2BEAT"; the a16z articles kept
  their slugs, titles, authors and dates) and in news coverage, then update the URL and name
  both brands in the source line. Products shut down too: OpenAI discontinued the Sora app and
  API on 24 March 2026, while its 2024 "world simulators" report stays online.
- **Coursera's free tier is per course.** Most courses are now preview-only without payment; a
  page that says "All the features of this course are available for free" is genuinely free.
  Read each course page rather than assume, and use the house wording for the access sentence.
- **Old books may have no publisher page.** Craik's *The Nature of Explanation* (Cambridge, 1943)
  survives only as reprint listings and a 1943 review on cambridge.org. When a foundational book
  has no page that verifies, name it in the prose — the World Models description and the Dyna
  note both credit Craik — rather than linking a bookseller.
