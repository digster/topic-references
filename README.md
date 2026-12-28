# 📚 Topic References

A personal, ever-growing index of topics. For each topic you get a **short description** followed
by a curated set of **resources to study it further** — books, papers, articles, videos, courses,
and tools.

It's a plain static site: **no build step, no frameworks, no dependencies.** Just HTML, one CSS
file, and a tiny bit of vanilla JavaScript for search.

🔗 **Live site:** _enable GitHub Pages (see below) and drop your URL here._

---

## How it works

- [`index.html`](index.html) is the landing page: a searchable grid of topic cards.
- Each topic is its own page under [`topics/`](topics/), e.g. `topics/transformers.html`.
- [`styles.css`](styles.css) styles everything with a single shared **"Brutalist Mono"** theme —
  monospace type, thick black borders, hard offset shadows, a yellow header, and a cobalt-blue
  accent. It's a fixed light look (no OS dark-mode variant), built entirely from system fonts.
- The search box on the landing page filters cards instantly, entirely client-side — so it works
  whether you open the file locally or visit the hosted site. Queries of up to three characters
  (`ai`, `rl`, `nft`) match the start of a word; longer ones match anywhere.
- Topics are grouped on the landing page so that related ones sit together, and pages link to
  each other where one is the next step from another.

## Adding a topic

This repo is designed to be filled in with help from an AI assistant (Claude Code). Just ask:

> "Add a topic: **Kalman Filters**"

The assistant follows the workflow in [`CLAUDE.md`](CLAUDE.md): it researches and verifies real
resources, writes `topics/<slug>.html` from the template, and links it from `index.html`. The
same file covers refreshing a page and working through a review in [`feedback/`](feedback/).
Open questions and pending decisions live in one place, [`BACKLOG.md`](BACKLOG.md).

**Prefer to do it by hand?**
1. Copy [`templates/topic-template.html`](templates/topic-template.html) to `topics/<slug>.html`.
2. Fill in the description and resource sections (delete sections you can't fill well, and their
   links in the jump list under the description), and remove the template's comments.
3. Add a card for it in `index.html`, inside the cluster it belongs to — cards are grouped so
   related topics sit together, not sorted alphabetically. Each cluster is marked by an HTML
   comment in the grid.
4. Run the checker below; it will tell you what the page still needs.

## Local preview

No server needed — just open `index.html` in your browser:

```sh
open index.html        # macOS
```

(Optional) serve it over HTTP if you prefer:

```sh
python3 -m http.server 8000   # then visit http://localhost:8000
```

## Optional: validate the site

A small, dependency-free Python script checks the hand-maintained pages. It is **dev-only** and
not required to view the site:

```sh
uv run tests/check_site.py                   # fast, offline: structure, plus a warning count
uv run tests/check_site.py --warnings        # list every house-style warning
uv run tests/check_site.py --warnings world  # ... only for pages whose name contains "world"
uv run tests/check_site.py --report          # duplicates, superlatives, unused tags, stale dates, raised ceilings
uv run tests/check_site.py --online          # also fetch every external link (a few minutes)
uv run tests/test_check_site.py              # self-tests for the checker itself
```

The offline run has two tiers. **Problems** fail the run: a page missing from `index.html` or the
reverse, a section out of order, a jump list that doesn't match the page's sections, an unfilled
placeholder, a row with no source or note, an external link that does not open in a new tab, a
cross-link that is malformed or not answered by the other page. **Warnings** never fail it: they
count the house-style limits — description and note length, level pills, undated videos and
articles, cross-link order, page size, tag count — so you can see where a page has drifted.
`--online` additionally reports links that are dead, redirected to another site, or now showing a
page whose title no longer matches the resource, and lists the hosts that block scripts so you can
check them in a browser. It also lists **notices**: pages and GitHub READMEs that say the thing is
retired or renamed, which a working link otherwise hides.

## Deploy to GitHub Pages

1. Push this repo to GitHub.
2. Repo **Settings → Pages**.
3. Under **Build and deployment**, set **Source: Deploy from a branch**, branch **`main`**,
   folder **`/ (root)`**, and save.
4. Your site goes live at `https://<username>.github.io/<repo>/` within a minute or two.

The included [`.nojekyll`](.nojekyll) file tells GitHub Pages to serve files as-is (no Jekyll
processing).

## License

[MIT](LICENSE) © digster
