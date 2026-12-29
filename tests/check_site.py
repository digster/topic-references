#!/usr/bin/env python3
"""Dev-only structural validator for the Topic References static site.

This is NOT part of the site and is never shipped — it just gives a quick
sanity check that the hand-maintained links stay consistent. It uses only the
Python standard library, so it runs anywhere:

    uv run tests/check_site.py                  # offline checks (fast; what CI should run)
    uv run tests/check_site.py --warnings       # also list every house-style warning
    uv run tests/check_site.py --warnings world # ... only pages whose name contains "world"
    uv run tests/check_site.py --report         # cross-page reports (duplicates, search tags)
    uv run tests/check_site.py --online         # also fetch every external link (slow)

Offline checks (always run):
  1. Every topics/<slug>.html is linked from index.html (no orphan pages).
  2. Every topic link in index.html points to a file that exists (no dead links).
  3. Each topic page has the expected skeleton: links ../styles.css, has an
     <h1>, a "Last updated:" line holding a real YYYY-MM-DD date, and a back
     link to the index.
  4. Every external link — including links nested inside a resource note —
     opens in a new tab: target="_blank" rel="noopener".
  5. Every relative link is either ../index.html, a bare sibling filename
     that exists in topics/ (never ./slug.html or ../topics/slug.html), or a
     #fragment naming a section on the same page.
  6. Cross-link rows follow the CLAUDE.md contract: bare sibling href, no
     target/rel, "— on this site" as the source, and no level pill.
  7. Cross-links are reciprocal: if page A links to sibling B, B links back.
  8. Level pills use data-level beginner|intermediate|advanced, and the label
     text matches the value.
  9. No resource URL is listed twice on the same page.
 10. Section headings are the seven named in CLAUDE.md, in that order, once each.
 11. The description block exists and comes before the first resource section.
 12. No template leftovers: no {{PLACEHOLDER}} and no HTML comments.
 13. The <head> has a favicon and a meta description, <title> is
     "<h1> — Topic References", and the page ends with the site footer.
 14. Every resource row has a source line and a note.
 15. Cross-link rows sit in Further Reading only, after every external row.
 16. The page is self-contained: no <script>, no <style>, no external assets.
 17. A sibling linked from the prerequisites box is also cross-linked in a row
     (so reciprocity, which reads rows, still describes every internal link).
 18. Landing cards: one per page, <h3> equal to the page's <h1>, and non-empty
     lower-case data-tags.
 19. Every resource <section> carries its fixed id (books, papers, articles,
     videos, courses, tools, further-reading), and one jump list
     (<nav class="jump-list">) sits between the description and the first
     section, linking exactly the sections on the page, in order, with their
     fixed labels.
 20. Every entry in CEILING_EXCEPTIONS names a page that exists and section ids
     that are real, and gives a reason.

House-style warnings (never change the exit code; a count is always printed,
`--warnings` lists them). These are the CLAUDE.md rules that carry a number —
a number with no check behind it is a rule that drifts:
  - description longer than 200 words or 2 paragraphs;
  - a note longer than 45 words;
  - level pills: required on every external row outside Tools, never in Tools;
  - cross-link rows not in landing-page order;
  - a section over 15 rows, or a page over 60 external rows — unless the
    owner has raised that page's ceiling in CEILING_EXCEPTIONS;
  - a Videos or Articles row whose source line gives neither a year nor one of
    the four words that explain why there is none (maintained, ongoing, annual,
    undated);
  - a landing card with more than 80 tag words.

Reports (`--report`) list things worth a look that are not errors: the same
URL as a row on more than one page (and whether its level or title differ),
the same title at two addresses on two pages, how many notes on each page lean
on a superlative, search-tag words that never appear on the page they lead to, and a staleness
list — pages by date, rows tied to a course term or a dated URL, and notes
whose wording dates them ("is due in", "was offline", "check whether"); and
each raised ceiling with how much of it the page uses.

Online mode (--online) additionally fetches every unique external URL and
sorts the results into:
  FAIL   definitely broken — 404/410, a host that no longer resolves, a removed
         YouTube video, a missing GitHub repo. Makes the exit code 1.
  ERROR  could not connect or timed out; may be transient — recheck by hand.
  WARN   worth a human look — redirected to another site, or a 200 whose page
         title shares almost nothing with the listed title (how a recycled URL
         that now shows *different content* shows up; a status check alone
         passes it).
  SKIP   unverifiable from a script — bot walls (Cloudflare challenges,
         403/429 access blocks, "One moment, please..." hosting challenges).
         Check these in a browser.
A 200 HTML page that redirects by meta refresh, or is titled "Redirecting…",
is a WARN (link the destination); a tiny page with no <title> is a WARN (a
shell or soft-404); a refresh that reloads the same page is a bot challenge
(SKIP). Every http:// link is also tried over https://,
and those that work are listed so the link can be upgraded.
YouTube links are checked through the oEmbed endpoint and GitHub repos through
`git ls-remote`, because both hosts block scripted page requests.
Whatever their status, pages and GitHub READMEs that announce their own end or a
new name near the top ("no longer maintained", "will be discontinued", "is now
called") are listed under NOTICES: a link can answer 200 long after the thing it
points at has been retired. Client-rendered pages can hide such a notice, so a
commercial product still needs a search at each refresh.

Exit code is 0 when everything passes, 1 otherwise — handy for CI later.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html as html_lib
import http.cookiejar
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

# Resolve paths relative to the repo root (this file lives in tests/).
ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
TOPICS_DIR = ROOT / "topics"

# Matches HTML comment blocks so example markup inside <!-- ... --> (e.g. the
# `topics/<slug>.html` pattern documented in index.html) is not mistaken for a
# real link or element.
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)

# The source text that marks a row as an internal cross-link (CLAUDE.md).
ON_THIS_SITE = "— on this site"
LEVELS = {"beginner", "intermediate", "advanced"}

# The seven resource sections, in the only order a page may use them (CLAUDE.md,
# "Resource sections"). A page may omit any of them, never reorder or rename.
SECTIONS = [
    "📚 Books",
    "📄 Papers & Primary References",
    "✍️ Articles & Blog Posts",
    "🎥 Videos & Talks",
    "🎓 Courses & Tutorials",
    "🔧 Tools & Interactive",
    "🔗 Further Reading / Going Deeper",
]
TOOLS = SECTIONS[5]
FURTHER = SECTIONS[6]
# Each section's fixed anchor id and its label in the page's jump list
# (CLAUDE.md, "Page anatomy"). The id goes on the <section>; the jump list
# links "#<id>" with exactly this label, so every page reads the same.
SECTION_ANCHORS = {
    SECTIONS[0]: ("books", "Books"),
    SECTIONS[1]: ("papers", "Papers"),
    SECTIONS[2]: ("articles", "Articles"),
    SECTIONS[3]: ("videos", "Videos"),
    SECTIONS[4]: ("courses", "Courses"),
    SECTIONS[5]: ("tools", "Tools"),
    SECTIONS[6]: ("further-reading", "Further reading"),
}
TITLE_SUFFIX = " — Topic References"

# House-style limits (CLAUDE.md). Each is the point at which the checker warns;
# the prose in CLAUDE.md asks for a little less, so there is some slack.
DESCRIPTION_MAX_WORDS = 200
DESCRIPTION_MAX_PARAGRAPHS = 2
NOTE_MAX_WORDS = 45
SECTION_MAX_ROWS = 15
PAGE_MAX_ROWS = 60
TAGS_MAX_WORDS = 80
# Owner-approved exceptions to the two size ceilings, keyed by page filename;
# "sections" is keyed by section id. This is the only place a page may be
# given more room, and only the owner grants it (CLAUDE.md, "Page anatomy"):
# the reason must be that the topic spans distinct sub-areas, each with its own
# canonical sources — not that good resources exist. Check 20 keeps entries
# well-formed; `--report` shows how much of each raised ceiling is used.
CEILING_EXCEPTIONS: dict[str, dict] = {
    "generative-ai-beyond-llms.html": {
        "page": 75,
        "sections": {"papers": 30},
        "granted": "2026-12-16",
        "reason": "four modalities (image, audio, video, 3D), each with its own landmark papers",
    },
    "robotics.html": {
        "page": 61,
        "granted": "2026-12-29",
        "reason": "control, SLAM, planning, robot learning and hardware each have their own canonical "
        "sources; raised only as far as the rows the owner let back in need",
    },
}


def page_ceilings(fname: str) -> tuple[int, dict[str, int]]:
    """The page ceiling and per-section ceilings (by section id) for one page."""
    exc = CEILING_EXCEPTIONS.get(fname, {})
    sections = {sid: exc.get("sections", {}).get(sid, SECTION_MAX_ROWS) for sid, _ in SECTION_ANCHORS.values()}
    return exc.get("page", PAGE_MAX_ROWS), sections
# A bare sibling filename, e.g. "machine-learning.html" — no directories.
SIBLING_RE = re.compile(r"^[a-z0-9-]+\.html$")


def strip_comments(html: str) -> str:
    """Remove HTML comments so they aren't scanned as real markup."""
    return COMMENT_RE.sub("", html)


def linked_topics(index_html: str) -> set[str]:
    """Return the set of topic filenames referenced from index.html.

    Matches href="topics/<name>.html" in the card anchors.
    """
    return set(re.findall(r'href="topics/([^"/]+\.html)"', index_html))


def existing_topics() -> set[str]:
    """Return the set of *.html filenames present in topics/."""
    if not TOPICS_DIR.is_dir():
        return set()
    return {p.name for p in TOPICS_DIR.glob("*.html")}


# --------------------------------------------------------------------------
# Page parsing
# --------------------------------------------------------------------------


@dataclass
class Anchor:
    """One <a> element on a topic page."""

    href: str
    target: str
    rel: str
    line: int


@dataclass
class Item:
    """One <li class="resource-item"> row."""

    line: int
    title: str = ""
    href: str = ""
    target: str = ""
    rel: str = ""
    source: str = ""
    level: str | None = None  # data-level value; None when the row has no pill
    level_label: str = ""
    section: str = ""  # text of the <h2> this row sits under ("" if none)
    note: str = ""  # text of the note, inline links included
    has_source: bool = False  # the row has a res-source element at all
    has_note: bool = False  # the row has a resource-note element at all


@dataclass
class Page:
    """What the checks need to know about a topic page."""

    anchors: list[Anchor] = field(default_factory=list)
    items: list[Item] = field(default_factory=list)
    updated: str = ""
    title: str = ""  # text of <title>
    h1: str = ""  # text of the page's <h1>
    sections: list[tuple[str, int]] = field(default_factory=list)  # (<h2> text, line)
    section_ids: list[str] = field(default_factory=list)  # id of each section's <section>, "" if none
    jump_lines: list[int] = field(default_factory=list)  # line of each <nav class="jump-list">
    jump_links: list[tuple[str, str]] = field(default_factory=list)  # (href, link text) in the jump list
    description_line: int = 0  # line of the description block; 0 if absent
    description: str = ""  # description text, prerequisites box excluded
    description_paragraphs: int = 0
    prereq_links: list[Anchor] = field(default_factory=list)  # anchors inside the prereq box


@dataclass
class Card:
    """One landing-page card: <a class="topic-card"> in index.html."""

    href: str  # e.g. "topics/machine-learning.html"
    tags: str  # raw data-tags value
    title: str = ""  # <h3> text
    blurb: str = ""  # <p> text
    line: int = 0

    @property
    def page(self) -> str:
        """The topic filename this card points at, e.g. "machine-learning.html"."""
        return self.href.rsplit("/", 1)[-1]


class _PageParser(HTMLParser):
    """Collect what the checks need from a topic page in one pass.

    Resource rows never nest, so a flag plus the currently captured field is
    enough state; comments are ignored by HTMLParser itself. Three regions are
    tracked by a flag each — the description <section>, the prerequisites
    <div> inside it, and the current resource row — because none of them nests
    inside another of its own kind.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.page = Page()
        self._item: Item | None = None
        # "title" | "source" | "level" | "note" | "updated" | "h1" | "h2" | "doctitle"
        self._capture: str | None = None
        self._section = ""  # heading of the resource section being read
        self._h2 = ""  # text of the <h2> being read
        self._in_description = False
        self._in_prereq = False
        self._in_jump = False  # inside <nav class="jump-list">
        self._section_id: str | None = None  # id of the resource <section> just opened
        self._jump_text = ""  # text of the jump-list link being read

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}
        classes = a.get("class", "").split()
        line = self.getpos()[0]
        if tag == "a":
            anchor = Anchor(a.get("href", ""), a.get("target", ""), a.get("rel", ""), line)
            self.page.anchors.append(anchor)
            if self._in_prereq:
                self.page.prereq_links.append(anchor)
            if self._in_jump:
                self.page.jump_links.append((anchor.href, ""))
                self._jump_text = ""
                self._capture = "jump"
        if tag == "title":
            self._capture = "doctitle"
        elif tag == "h1":
            self._capture = "h1"
        elif tag == "h2":
            self._h2 = ""
            self._capture = "h2"
        elif tag == "section" and "resource-section" in classes:
            self._section_id = a.get("id", "")
        elif tag == "nav" and "jump-list" in classes:
            self._in_jump = True
            self.page.jump_lines.append(line)
        elif tag == "section" and "description" in classes:
            self._in_description = True
            self.page.description_line = line
        elif tag == "div" and "prereq" in classes:
            self._in_prereq = True
        elif tag == "p" and self._in_description and not self._in_prereq:
            self.page.description_paragraphs += 1
        if tag == "p" and "last-updated" in classes:
            self._capture = "updated"
        elif tag == "li" and "resource-item" in classes:
            self._item = Item(line=line, section=self._section)
        elif self._item is not None:
            if tag == "a" and "res-title" in classes:
                self._item.href = a.get("href", "")
                self._item.target = a.get("target", "")
                self._item.rel = a.get("rel", "")
                self._capture = "title"
            elif tag == "span" and "res-source" in classes:
                self._item.has_source = True
                self._capture = "source"
            elif tag == "span" and "level" in classes:
                self._item.level = a.get("data-level", "")
                self._capture = "level"
            elif tag == "p" and "resource-note" in classes:
                self._item.has_note = True
                self._capture = "note"

    def handle_endtag(self, tag: str) -> None:
        if tag == "li" and self._item is not None:
            self.page.items.append(self._item)
            self._item = None
            self._capture = None
        elif tag == "h2" and self._capture == "h2":
            self._section = " ".join(self._h2.split())
            self.page.sections.append((self._section, self.getpos()[0]))
            self.page.section_ids.append(self._section_id or "")
            self._section_id = None
            self._capture = None
        elif tag == "a" and self._capture == "jump":
            href, _ = self.page.jump_links[-1]
            self.page.jump_links[-1] = (href, " ".join(self._jump_text.split()))
            self._capture = None
        elif tag == "nav" and self._in_jump:
            self._in_jump = False
        elif tag == "section" and self._in_description:
            self._in_description = False
        elif tag == "div" and self._in_prereq:
            self._in_prereq = False
        elif (
            (tag == "a" and self._capture == "title")
            or (tag in ("span", "p") and self._capture in ("source", "level", "updated"))
            or (tag == "p" and self._capture == "note")  # a note ends at </p>, not at an inline tag
            or (tag == "h1" and self._capture == "h1")
            or (tag == "title" and self._capture == "doctitle")
        ):
            self._capture = None

    def handle_data(self, data: str) -> None:
        if self._capture == "updated":
            self.page.updated += data
        elif self._capture == "doctitle":
            self.page.title += data
        elif self._capture == "h1":
            self.page.h1 += data
        elif self._capture == "h2":
            self._h2 += data
        elif self._capture == "jump":
            self._jump_text += data
        elif self._item is not None and self._capture == "title":
            self._item.title += data
        elif self._item is not None and self._capture == "source":
            self._item.source += data
        elif self._item is not None and self._capture == "level":
            self._item.level_label += data
        elif self._item is not None and self._capture == "note":
            self._item.note += data
        elif self._in_description and not self._in_prereq:
            self.page.description += data


def parse_page(html: str) -> Page:
    """Parse a topic page into anchors, resource rows and its date line."""
    parser = _PageParser()
    parser.feed(strip_comments(html))
    page = parser.page
    for it in page.items:
        it.title = " ".join(it.title.split())
        it.source = " ".join(it.source.split())
        it.level_label = " ".join(it.level_label.split())
        it.note = " ".join(it.note.split())
    page.updated = " ".join(page.updated.split())
    page.title = " ".join(page.title.split())
    page.h1 = " ".join(page.h1.split())
    page.description = " ".join(page.description.split())
    return page


class _IndexParser(HTMLParser):
    """Collect the landing-page cards, in source order."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.cards: list[Card] = []
        self._card: Card | None = None
        self._capture: str | None = None  # "title" | "blurb"

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}
        if tag == "a" and "topic-card" in a.get("class", "").split():
            self._card = Card(href=a.get("href", ""), tags=a.get("data-tags", ""), line=self.getpos()[0])
        elif self._card is not None and tag == "h3":
            self._capture = "title"
        elif self._card is not None and tag == "p":
            self._capture = "blurb"

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self._card is not None:
            self._card.title = " ".join(self._card.title.split())
            self._card.blurb = " ".join(self._card.blurb.split())
            self.cards.append(self._card)
            self._card = None
        if tag in ("h3", "p"):
            self._capture = None

    def handle_data(self, data: str) -> None:
        if self._card is not None and self._capture == "title":
            self._card.title += data
        elif self._card is not None and self._capture == "blurb":
            self._card.blurb += data


def parse_index(index_html: str) -> list[Card]:
    """Parse index.html into its cards, in the order they appear."""
    parser = _IndexParser()
    parser.feed(strip_comments(index_html))
    return parser.cards


def is_external(href: str) -> bool:
    return href.startswith(("http://", "https://"))


def is_cross_link(item: Item) -> bool:
    """A row is an internal cross-link if it links a sibling or says so."""
    return bool(SIBLING_RE.match(item.href)) or item.source == ON_THIS_SITE


# --------------------------------------------------------------------------
# Offline checks — pure functions returning lists of problems
# --------------------------------------------------------------------------


def check_skeleton(name: str, html: str) -> list[str]:
    """Check 3: the page skeleton every topic page shares."""
    problems: list[str] = []
    body = strip_comments(html)
    if "../styles.css" not in body:
        problems.append(f"{name}: missing link to ../styles.css")
    if not re.search(r"<h1[^>]*>.*?\S.*?</h1>", body, re.S):
        problems.append(f"{name}: missing a non-empty <h1> title")
    if "Last updated:" not in body:
        problems.append(f"{name}: missing 'Last updated:' line")
    if "../index.html" not in body:
        problems.append(f"{name}: missing a back link to ../index.html")
    return problems


def check_structure(name: str, html: str, page: Page) -> list[str]:
    """Checks 10–17 and 19: the parts of the CLAUDE.md contract that are pure structure.

    Checks 10–17 held on all 21 pages before they were enforced; the point of
    checking them is to keep it that way. Check 19 arrived with the jump list
    and was satisfied by adding it to every page.
    """
    problems: list[str] = []
    body = strip_comments(html)

    # 10: section headings — known names, canonical order, no repeats.
    last = -1
    for heading, line in page.sections:
        if heading not in SECTIONS:
            problems.append(f"{name}:{line}: unknown section heading {heading!r}")
            continue
        pos = SECTIONS.index(heading)
        if pos == last:
            problems.append(f"{name}:{line}: section {heading!r} appears twice")
        elif pos < last:
            problems.append(f"{name}:{line}: section {heading!r} is out of order")
        last = max(last, pos)

    # 11: description first.
    if not page.description_line:
        problems.append(f"{name}: missing the description block")
    elif page.sections and page.description_line > page.sections[0][1]:
        problems.append(f"{name}: the description must come before the first resource section")

    # 12: template leftovers. Comments are looked for in the raw HTML, since
    # everything else here reads the comment-stripped copy.
    if "{{" in body:
        problems.append(f"{name}: an unfilled {{{{PLACEHOLDER}}}} is left on the page")
    if COMMENT_RE.search(html):
        problems.append(f"{name}: HTML comments left on the page (remove the template's comments)")

    # 13: head and footer.
    if not re.search(r"<link[^>]+rel=\"icon\"", body):
        problems.append(f"{name}: missing the favicon <link>")
    if not re.search(r"<meta\s+name=\"description\"\s+content=\"\s*[^\"\s][^\"]*\"", body):
        problems.append(f"{name}: missing a non-empty meta description")
    if "site-footer" not in body:
        problems.append(f"{name}: missing the site footer")
    if page.h1 and page.title != page.h1 + TITLE_SUFFIX:
        problems.append(f"{name}: <title> should be {page.h1 + TITLE_SUFFIX!r}, not {page.title!r}")

    # 14 & 15: rows.
    cross_link_seen = False
    for it in page.items:
        where = f"{name}:{it.line}"
        if not it.source:
            problems.append(f"{where}: row {it.title!r} has no source line")
        if not it.note:
            problems.append(f"{where}: row {it.title!r} has no note")
        if is_cross_link(it):
            if it.section != FURTHER:
                problems.append(f"{where}: cross-link to {it.href} must sit in {FURTHER!r}")
            else:
                cross_link_seen = True
        elif it.section == FURTHER and cross_link_seen:
            problems.append(f"{where}: external row {it.title!r} comes after a cross-link; cross-links go last")

    # 16: self-contained — one shared stylesheet, no script, nothing loaded from elsewhere.
    if re.search(r"<script\b", body):
        problems.append(f"{name}: topic pages carry no <script> (the only script is the landing-page filter)")
    if re.search(r"<style\b|@import", body):
        problems.append(f"{name}: no inline <style> or @import — styles.css is the one stylesheet")
    external_asset = re.compile(
        r"<(?:link|img|iframe|source|video|audio|embed|object)\b[^>]*\b(?:href|src|data)=\"(https?://[^\"]+)\""
    )
    for m in external_asset.finditer(body):
        problems.append(f"{name}: loads an external asset ({m.group(1)}); keep the page self-contained")

    # 19: section anchors and the jump list. The jump list is generated by hand,
    # so the check derives what it must say from the sections actually present.
    expected: list[tuple[str, str]] = []
    for (heading, line), sid in zip(page.sections, page.section_ids):
        if heading not in SECTION_ANCHORS:
            continue  # already reported by check 10
        want, label = SECTION_ANCHORS[heading]
        if sid != want:
            found = f", not id={sid!r}" if sid else ""
            problems.append(f'{name}:{line}: the {heading!r} <section> needs id="{want}"{found}')
        expected.append((f"#{want}", label))
    if page.sections and not page.jump_lines:
        problems.append(f'{name}: missing the jump list (<nav class="jump-list">) after the description')
    elif len(page.jump_lines) > 1:
        problems.append(f"{name}:{page.jump_lines[1]}: a second jump list; a page has one")
    elif page.jump_lines:
        line = page.jump_lines[0]
        if page.description_line and line < page.description_line:
            problems.append(f"{name}:{line}: the jump list must come after the description")
        if page.sections and line > page.sections[0][1]:
            problems.append(f"{name}:{line}: the jump list must come before the first resource section")
        if page.jump_links != expected:
            want_text = ", ".join(f"{label} ({href})" for href, label in expected)
            problems.append(f"{name}:{line}: the jump list must link, in order: {want_text}")

    # 17: a sibling named in the prerequisites box must also be a cross-link row.
    linked = cross_link_targets(page)
    for a in page.prereq_links:
        if SIBLING_RE.match(a.href) and a.href not in linked:
            problems.append(
                f"{name}:{a.line}: the prerequisites box links {a.href}, which has no cross-link row in {FURTHER!r}"
            )
    return problems


def check_page(name: str, html: str, siblings: set[str]) -> list[str]:
    """Checks 3–6, 8–17 and 19 for one topic page.

    `siblings` is the set of topic filenames that exist, so cross-links to a
    page that doesn't exist are caught here rather than 404ing in a browser.
    """
    problems = check_skeleton(name, html)
    page = parse_page(html)
    problems += check_structure(name, html, page)
    own = name.rsplit("/", 1)[-1]

    # 3 (date): "Last updated:" must hold a real calendar date.
    m = re.fullmatch(r"Last updated:\s*(\d{4}-\d{2}-\d{2})", page.updated)
    if page.updated and not m:
        problems.append(f"{name}: 'Last updated' is not YYYY-MM-DD: {page.updated!r}")
    elif m:
        try:
            dt.date.fromisoformat(m.group(1))
        except ValueError:
            problems.append(f"{name}: 'Last updated' is not a real date: {m.group(1)}")

    # 4 & 5: every anchor, wherever it sits on the page.
    for a in page.anchors:
        where = f"{name}:{a.line}"
        if is_external(a.href):
            if a.target != "_blank" or "noopener" not in a.rel.split():
                problems.append(f'{where}: external link needs target="_blank" rel="noopener": {a.href}')
        elif a.href == "../index.html":
            continue
        elif a.href.startswith("#"):
            if a.href[1:] not in page.section_ids:
                problems.append(f"{where}: {a.href} names no section on this page")
        elif SIBLING_RE.match(a.href):
            if a.href not in siblings:
                problems.append(f"{where}: links sibling {a.href}, which does not exist")
            elif a.href == own:
                problems.append(f"{where}: page links to itself")
        else:
            problems.append(
                f"{where}: relative link must be ../index.html, a bare sibling filename or a #section: {a.href!r}"
            )

    seen: dict[str, int] = {}
    for it in page.items:
        where = f"{name}:{it.line}"
        # 6: the four ways a cross-link row differs from an external row.
        if is_cross_link(it):
            if not SIBLING_RE.match(it.href):
                problems.append(f"{where}: '{ON_THIS_SITE}' row must link a bare sibling filename, not {it.href!r}")
            if it.source != ON_THIS_SITE:
                problems.append(f"{where}: cross-link to {it.href} must use the source '{ON_THIS_SITE}'")
            if it.target or it.rel:
                problems.append(f"{where}: cross-link to {it.href} must not set target/rel (opens in the same tab)")
            if it.level is not None:
                problems.append(f"{where}: cross-link to {it.href} must not carry a level pill")
        # 8: pills drive the colour, so the value must be one CSS knows.
        if it.level is not None:
            if it.level not in LEVELS:
                problems.append(f"{where}: unknown data-level {it.level!r} on {it.title!r}")
            elif it.level_label != it.level.capitalize():
                problems.append(
                    f"{where}: level label {it.level_label!r} does not match data-level {it.level!r} on {it.title!r}"
                )
        # 9: the same resource listed twice on one page.
        if it.href:
            if it.href in seen:
                problems.append(f"{where}: {it.href} is already listed on line {seen[it.href]}")
            else:
                seen[it.href] = it.line
    return problems


def cross_link_targets(page: Page) -> set[str]:
    """The sibling filenames a page links to from its resource rows."""
    return {it.href for it in page.items if SIBLING_RE.match(it.href)}


def check_reciprocity(graph: dict[str, set[str]]) -> list[str]:
    """Check 7: every cross-link A → B needs a matching B → A.

    Derived from the actual link graph rather than a hardcoded family list, so
    it keeps working as topics are added (ARCHITECTURE.md: symmetry, not
    completeness, is the rule).
    """
    problems: list[str] = []
    for src in sorted(graph):
        for dst in sorted(graph[src]):
            if dst in graph and src not in graph[dst]:
                problems.append(f"topics/{src} links {dst}, but topics/{dst} does not link back")
    return problems


def check_ceiling_exceptions(present: set[str]) -> list[str]:
    """Check 20: a raised ceiling must name a real page and real sections, and say why.

    A typo in a filename or a section id would otherwise leave the default in
    force without a word, which is the opposite of what the owner asked for.
    """
    problems: list[str] = []
    ids = {sid for sid, _ in SECTION_ANCHORS.values()}
    for fname, exc in CEILING_EXCEPTIONS.items():
        where = f"CEILING_EXCEPTIONS[{fname!r}]"
        if fname not in present:
            problems.append(f"{where}: no such page in topics/")
        for sid in exc.get("sections", {}):
            if sid not in ids:
                problems.append(f"{where}: unknown section id {sid!r}")
        if not str(exc.get("reason", "")).strip() or not str(exc.get("granted", "")).strip():
            problems.append(f"{where}: give the owner's reason and the date it was granted")
    return problems


def check_cards(cards: list[Card], pages: dict[str, Page]) -> list[str]:
    """Check 18: the landing cards agree with the pages they point at.

    `pages` maps a topic filename ("machine-learning.html") to its parsed page.
    """
    problems: list[str] = []
    seen: dict[str, int] = {}
    for card in cards:
        where = f"index.html:{card.line}"
        if card.page in seen:
            problems.append(f"{where}: second card for {card.href} (first on line {seen[card.page]})")
        seen.setdefault(card.page, card.line)
        if not card.tags.strip():
            problems.append(f"{where}: card for {card.href} has no data-tags")
        elif card.tags != card.tags.lower():
            problems.append(f"{where}: data-tags for {card.href} must be lower-case")
        page = pages.get(card.page)
        if page is not None and page.h1 and card.title != page.h1:
            problems.append(f"{where}: card title {card.title!r} differs from the page's <h1> {page.h1!r}")
    return problems


# --------------------------------------------------------------------------
# House-style warnings — the CLAUDE.md rules that carry a number
# --------------------------------------------------------------------------

# Rule key -> the line printed in the summary. Order here is the print order.
WARNING_RULES = {
    "pill": "level pill missing outside Tools, or present in Tools",
    "note": f"note longer than {NOTE_MAX_WORDS} words",
    "description": f"description over {DESCRIPTION_MAX_WORDS} words or {DESCRIPTION_MAX_PARAGRAPHS} paragraphs",
    "order": "cross-link rows not in landing-page order",
    "size": f"section over {SECTION_MAX_ROWS} rows, or page over {PAGE_MAX_ROWS} external rows (or a raised ceiling)",
    "tags": f"landing card with more than {TAGS_MAX_WORDS} tag words",
    "date": "Videos or Articles row with no year (or: maintained, ongoing, annual, undated) in its source line",
}

# Sections whose rows must be dated: a talk or a post is a snapshot, and its age is the
# first thing a reader needs. Rows that are not snapshots say so in one of four words.
DATED_SECTIONS = {SECTIONS[2], SECTIONS[3]}
SOURCE_DATE_RE = re.compile(r"(?<!\d)(?:1[5-9]|20)\d{2}(?!\d)|\b(?:maintained|ongoing|annual|undated)\b", re.I)


@dataclass
class Warning_:
    """One house-style warning. (Trailing underscore: `Warning` is a builtin.)"""

    where: str  # "topics/x.html:123" or "index.html:45"
    rule: str  # a key of WARNING_RULES
    message: str


def page_warnings(name: str, page: Page, card_order: list[str]) -> list[Warning_]:
    """House-style warnings for one topic page.

    `card_order` is the list of topic filenames in landing-page order; cross-link
    rows are expected to follow it (CLAUDE.md, "Cross-linking").
    """
    out: list[Warning_] = []

    # Description: the block that has grown most, and the reader scrolls past it
    # on a phone before reaching a single resource.
    words = len(page.description.split())
    if words > DESCRIPTION_MAX_WORDS or page.description_paragraphs > DESCRIPTION_MAX_PARAGRAPHS:
        out.append(
            Warning_(name, "description", f"description is {words} words in {page.description_paragraphs} paragraph(s)")
        )

    external = [it for it in page.items if not is_cross_link(it)]
    for it in external:
        where = f"{name}:{it.line}"
        n = len(it.note.split())
        if n > NOTE_MAX_WORDS:
            out.append(Warning_(where, "note", f"note on {it.title!r} is {n} words"))
        # Pills: a level means something for a thing you read, watch or take;
        # it means little for a library or a dashboard.
        if it.section == TOOLS and it.level is not None:
            out.append(Warning_(where, "pill", f"Tools row {it.title!r} carries a level pill"))
        elif it.section != TOOLS and it.level is None:
            out.append(Warning_(where, "pill", f"{it.title!r} has no level pill"))
        if it.section in DATED_SECTIONS and not SOURCE_DATE_RE.search(it.source):
            out.append(Warning_(where, "date", f"{it.title!r} has no year in its source line"))

    # Size: a soft ceiling, set at what the largest good pages already are, and
    # raised only where the owner has granted a page more room.
    page_max, section_max = page_ceilings(name.rsplit("/", 1)[-1])
    per_section: dict[str, int] = {}
    for it in external:
        per_section[it.section] = per_section.get(it.section, 0) + 1
    for section, n in per_section.items():
        limit = section_max.get(SECTION_ANCHORS.get(section, ("", ""))[0], SECTION_MAX_ROWS)
        if n > limit:
            out.append(Warning_(name, "size", f"{section!r} has {n} rows (ceiling {limit})"))
    if len(external) > page_max:
        out.append(Warning_(name, "size", f"page has {len(external)} external rows (ceiling {page_max})"))

    # Cross-link order: the landing page's order is the cluster's learning path.
    links = [it.href for it in page.items if is_cross_link(it) and it.href in card_order]
    if links != sorted(links, key=card_order.index):
        out.append(Warning_(name, "order", "cross-link rows are not in landing-page order"))
    return out


def card_warnings(cards: list[Card]) -> list[Warning_]:
    """House-style warnings for the landing cards."""
    out: list[Warning_] = []
    for card in cards:
        n = len(card.tags.split())
        if n > TAGS_MAX_WORDS:
            out.append(Warning_(f"index.html:{card.line}", "tags", f"card for {card.page} has {n} tag words"))
    return out


def print_warnings(warnings: list[Warning_], show: str | None) -> None:
    """Print the warning summary, and the full list when `show` is not None.

    `show` is the --warnings argument: None (summary only), "" (list all), or a
    substring that the warning's location must contain (list one page).
    """
    if not warnings:
        print("✓ No house-style warnings.")
        return
    places = {w.where.split(":")[0] for w in warnings}
    print(f"⚠ {len(warnings)} house-style warning(s) in {len(places)} file(s) — list them with --warnings [page]:")
    for rule, label in WARNING_RULES.items():
        n = sum(1 for w in warnings if w.rule == rule)
        if n:
            print(f"  {n:4d}  {label}")
    if show is None:
        return
    chosen = [w for w in warnings if show in w.where or (w.rule == "tags" and show in w.message)]
    print(f"\n{len(chosen)} warning(s)" + (f" matching {show!r}:" if show else ":"))
    for w in sorted(chosen, key=lambda w: (w.where.split(":")[0], list(WARNING_RULES).index(w.rule))):
        print(f"  - {w.where}: {w.message}")


# --------------------------------------------------------------------------
# Reports — worth a look, never an error
# --------------------------------------------------------------------------


def duplicate_rows(pages: dict[str, Page]) -> list[str]:
    """Report lines for every external URL that is a full row on more than one page.

    CLAUDE.md asks for one home per resource; a hinge work may be on two pages
    when each note says what that page takes from it, which only a reader can
    judge — hence a report, not a warning. Level and title differences are
    flagged because the same resource should be described the same way.
    """
    by_url: dict[str, list[tuple[str, Item]]] = {}
    for name, page in pages.items():
        for it in page.items:
            if is_external(it.href):
                by_url.setdefault(it.href.rstrip("/"), []).append((name, it))
    lines: list[str] = []
    for url, rows in sorted(by_url.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        if len({name for name, _ in rows}) < 2:
            continue
        notes = []
        if len({it.level for _, it in rows}) > 1:
            notes.append("levels differ")
        if len({it.title for _, it in rows}) > 1:
            notes.append("titles differ")
        lines.append(f"  {url}" + (f"   [{', '.join(notes)}]" if notes else ""))
        for name, it in rows:
            lines.append(f"      {name:<52} {it.level or '-':<13} {it.title}")
    return lines


def duplicate_titles(pages: dict[str, Page]) -> list[str]:
    """Report lines for one title listed on two pages at two different addresses.

    The same paper can be a row twice — once at the journal, once as a free copy — and
    `duplicate_rows`, which compares URLs, cannot see it. Text in brackets (an edition, an
    acronym) is ignored; very short titles are skipped because they repeat by chance.
    """
    by_title: dict[str, list[tuple[str, Item]]] = {}
    for name, page in pages.items():
        for it in page.items:
            key = " ".join(re.findall(r"[a-z0-9]+", re.sub(r"\([^)]*\)", "", it.title).lower()))
            if is_external(it.href) and len(key) > 12:
                by_title.setdefault(key, []).append((name, it))
    lines: list[str] = []
    for rows in by_title.values():
        if len({n for n, _ in rows}) > 1 and len({it.href.rstrip("/") for _, it in rows}) > 1:
            lines.append(f"  {rows[0][1].title}")
            lines += [f"      {name:<52} {it.level or '-':<13} {it.href}" for name, it in rows]
    return lines


# "The best", "the clearest", "the most cited": useful once a page, noise in every other note.
SUPERLATIVE_RE = re.compile(
    r"\bthe (?:single )?(?:best|clearest|fastest|most|gentlest|standard|quickest|definitive|strongest"
    r"|sharpest|canonical|closest|friendliest|tightest)\b",
    re.I,
)


def superlative_report(pages: dict[str, Page]) -> list[str]:
    """One line per page: how many external notes lean on a superlative, worst first."""
    rows = []
    for name, page in pages.items():
        notes = [it.note for it in page.items if is_external(it.href)]
        n = sum(1 for note in notes if SUPERLATIVE_RE.search(note))
        if n:
            rows.append((n / len(notes), f"  {n:3d} of {len(notes):<3d} {name}"))
    return [line for _, line in sorted(rows, key=lambda r: -r[0])]


def tag_report(cards: list[Card], raw: dict[str, str]) -> list[str]:
    """Report lines for search-tag words a page never mentions.

    `raw` maps a topic filename to its HTML. The comparison is word by word,
    so it is a prompt to look, not a verdict: a synonym or acronym is a fair
    tag, and a phrase whose words appear separately is not caught.
    """
    lines: list[str] = []
    for card in cards:
        html = raw.get(card.page)
        if html is None:
            continue
        text = re.sub(r"[^a-z0-9]+", " ", html_lib.unescape(re.sub(r"<[^>]+>", " ", html)).lower())
        hrefs = " ".join(re.findall(r'href="([^"]+)"', html)).lower()
        squashed = text.replace(" ", "")
        missing = []
        for tag in dict.fromkeys(card.tags.split()):
            norm = re.sub(r"[^a-z0-9]+", " ", tag).strip()
            if not norm or len(norm) < 3:
                continue  # one- and two-letter tags are acronyms; nothing to compare
            if norm in text or tag in hrefs or norm.rstrip("s") in text or norm.replace(" ", "") in squashed:
                continue
            missing.append(tag)
        if missing:
            lines.append(f"  {card.page}: {' '.join(missing)}")
    return lines


# A row tied to one course term or one year's edition goes stale on a schedule.
TERM_RE = re.compile(
    r"(?:/|\b)(?:fa|sp|su|wi)\d{2}\b|(?:autumn|fall|spring|summer|winter)[-_ ]?20\d{2}|/20\d{2}-[a-z-]*report", re.I
)
TERM_SOURCE_RE = re.compile(r"\b(?:Autumn|Fall|Spring|Summer|Winter) 20\d{2}\b")
# Wording that dates a note the day it is written (CLAUDE.md golden rule 7).
DATED_PHRASE_RE = re.compile(
    r"\b(?:is due (?:in|on)|was offline|check whether|is being (?:upgraded|rewritten|migrated|replaced|renamed)"
    r"|currently|recently|this year|last year"
    r"|not yet|as of now|at the time of writing)\b",
    re.I,
)


def staleness_report(pages: dict[str, Page]) -> list[str]:
    """Report lines: pages by date, term-scoped rows, and notes with dating phrases."""
    lines = ["  Pages, oldest first:"]
    for name, page in sorted(pages.items(), key=lambda kv: kv[1].updated):
        lines.append(f"    {page.updated.removeprefix('Last updated:').strip():<12} {name}")
    term_rows = []
    dated_notes = []
    for name, page in pages.items():
        for it in page.items:
            if TERM_RE.search(it.href) or TERM_SOURCE_RE.search(it.source):
                term_rows.append(f"    {name}:{it.line}  {it.title[:60]}  ({it.source[:50]})")
            m = DATED_PHRASE_RE.search(it.note)
            if m:
                dated_notes.append(f"    {name}:{it.line}  {it.title[:50]!r}: …{it.note[max(0, m.start() - 40):m.end() + 40]}…")
    lines.append("  Rows tied to a course term or a dated URL — recheck each new term:")
    lines += term_rows or ["    none"]
    lines.append("  Notes whose wording dates them — date the claim or remove it:")
    lines += dated_notes or ["    none"]
    return lines


def ceiling_report(pages: dict[str, Page]) -> list[str]:
    """How much of each raised ceiling its page uses — a stale exception shows up here."""
    out: list[str] = []
    for fname, exc in sorted(CEILING_EXCEPTIONS.items()):
        page = pages.get(f"topics/{fname}")
        if page is None:
            continue
        external = [it for it in page.items if not is_cross_link(it)]
        used = [f"page {len(external)}/{exc.get('page', PAGE_MAX_ROWS)}"]
        for sid, limit in exc.get("sections", {}).items():
            heading = next((h for h, (i, _) in SECTION_ANCHORS.items() if i == sid), "")
            used.append(f"{sid} {sum(1 for it in external if it.section == heading)}/{limit}")
        out.append(f"{fname}: {', '.join(used)} — {exc.get('reason', '')} (granted {exc.get('granted', '?')})")
    return out


def print_report(pages: dict[str, Page], cards: list[Card], raw: dict[str, str]) -> None:
    dup = duplicate_rows(pages)
    print("\nSame URL as a row on more than one page (one home per resource — CLAUDE.md):")
    print("\n".join(dup) if dup else "  none")
    titles = duplicate_titles(pages)
    print("\nSame title at two addresses on two pages:")
    print("\n".join(titles) if titles else "  none")
    print("\nNotes that lean on a superlative — say why instead, when a page is refreshed:")
    print("\n".join(superlative_report(pages)) or "  none")
    tags = tag_report(cards, raw)
    print("\nSearch-tag words that never appear on the page (synonyms are fine; check the rest):")
    print("\n".join(tags) if tags else "  none")
    print("\nStaleness:")
    print("\n".join(staleness_report(pages)))
    raised = ceiling_report(pages)
    print("\nRaised ceilings (owner-granted; CEILING_EXCEPTIONS):")
    print("\n".join(f"  {line}" for line in raised) if raised else "  none")


# --------------------------------------------------------------------------
# Online mode
# --------------------------------------------------------------------------

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
# Phrases that identify a bot challenge rather than the real page.
CHALLENGE_RE = re.compile(
    r"just a moment|attention required|access denied|client challenge|checking your browser"
    r"|captcha|cf-chl|verify you are human|establishing a secure connection"
    # Hosting-provider interstitial (seen on harpers.org, norvig.com and others, Dec 2026).
    r"|one moment, please",
    re.I,
)
STOPWORDS = set(
    "the a an of and to in on for with by from at is are how what why your you it its as or be this that".split()
)
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)


@dataclass
class Result:
    url: str
    status: str  # OK | WARN | SKIP | ERROR | FAIL
    detail: str
    pages: list[str] = field(default_factory=list)
    https_ok: bool = False  # an http:// URL that also answers over https://
    notice: str = ""  # what the page says about its own retirement or renaming, if anything


def title_words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS and len(w) > 2}


def title_overlap(listed: str, live: str) -> float:
    """Share of words the listed text and the live <title> have in common."""
    a, b = title_words(listed), title_words(live)
    if not a or not b:
        return 1.0  # nothing to compare — don't flag
    return len(a & b) / min(len(a), len(b))


def titles_match(title: str, source: str, live: str, threshold: float = 0.25) -> bool:
    """Does a live page <title> plausibly belong to the listed resource?

    Takes the better of title-only and title+source overlap — source text such as
    "— Loom Network" would otherwise dilute a short brand-name title — and also
    accepts a squashed-substring match ("ApplyingML" contains "Applying ML").
    Real wrong-content cases score near zero (the recycled Christie's lot: 0.2).
    """
    squash = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())  # noqa: E731
    if title and live and (squash(title) in squash(live) or squash(live) in squash(title)):
        return True
    return max(title_overlap(title, live), title_overlap(f"{title} {source}", live)) >= threshold


def same_site(url_a: str, url_b: str) -> bool:
    """True when two URLs share a host (ignoring a leading www.)."""
    host = lambda u: urllib.parse.urlparse(u).netloc.lower().removeprefix("www.")  # noqa: E731
    return host(url_a) == host(url_b)


def youtube_oembed_url(url: str) -> str | None:
    """oEmbed endpoint for a YouTube video/playlist URL, else None."""
    p = urllib.parse.urlparse(url)
    if p.netloc.lower().removeprefix("www.") in ("youtube.com", "youtu.be") and (
        p.path in ("/watch", "/playlist") or p.netloc.endswith("youtu.be")
    ):
        return "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(url, safe="")
    return None


def github_repo(url: str) -> str | None:
    """'owner/repo' for a GitHub repository root URL, else None."""
    p = urllib.parse.urlparse(url)
    parts = [s for s in p.path.split("/") if s]
    if p.netloc.lower() == "github.com" and len(parts) == 2:
        return f"{parts[0]}/{parts[1]}"
    return None


def classify_http_error(code: int, body: str) -> tuple[str, str]:
    """Map an HTTP error status (plus its body) to a result status."""
    if CHALLENGE_RE.search(body):
        return "SKIP", f"HTTP {code} bot challenge — check in a browser"
    if 300 <= code < 400:
        # urllib raises a 3xx when it detects a redirect loop — almost always a
        # cookie or bot check (e.g. occ.gov), not a dead page.
        return "SKIP", f"HTTP {code} redirect loop (usually a cookie or bot check) — check in a browser"
    if code in (404, 410):
        return "FAIL", f"HTTP {code}"
    if code in (401, 403, 429, 451):
        return "SKIP", f"HTTP {code} access blocked for scripts — check in a browser"
    return ("ERROR" if code >= 500 else "FAIL"), f"HTTP {code}"


def host_resolves(url: str) -> bool:
    try:
        socket.getaddrinfo(urllib.parse.urlparse(url).hostname or "", 443)
        return True
    except socket.gaierror as exc:
        return exc.errno not in (socket.EAI_NONAME, getattr(socket, "EAI_NODATA", socket.EAI_NONAME))


def _fetch(url: str, timeout: int = 30) -> tuple[int, str, str, str]:
    """GET a URL (following redirects) → (status, final_url, content_type, body_prefix)."""
    req = urllib.request.Request(url, headers=HEADERS)
    # A fresh cookie jar per request, like a browser, so cookie-set-then-redirect
    # flows resolve instead of looping; per-call jars keep the threads independent.
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    with opener.open(req, timeout=timeout) as resp:
        body = resp.read(400_000).decode("utf-8", "replace")
        return resp.status, resp.geturl(), resp.headers.get("Content-Type", ""), body


REFRESH_RE = re.compile(r"<meta[^>]+http-equiv=[\"']?refresh[\"']?[^>]*?url=['\"]?([^'\">\s]*)", re.I)
# Below this size a 200 page with no <title> is a shell or soft-404, not a real page.
SHELL_BYTES = 5_000


def page_signal_problem(url: str, live_title: str, body: str, ctype: str) -> tuple[str, str] | None:
    """(status, reason) when a 200 HTML page cannot be trusted on its title alone, else None.

    - A meta refresh to another address means the content lives there (marcuse.org's old
      URLs, defi-learning.org) — WARN, link the destination. A refresh back to the same path
      is a bot challenge that reloads itself (justice.gov) — SKIP.
    - A "Redirecting…" title is the same signal without the tag.
    - A tiny page with no <title> is a shell or soft-404 — WARN. A full-sized page without
      one is a client-side app or a hand-made page (probml.github.io, worldmodels.github.io)
      and passes; the title check simply cannot help there.
    """
    if "html" not in ctype:
        return None
    m = REFRESH_RE.search(body[:20_000])
    if m:
        target = urllib.parse.urljoin(url, m.group(1))
        if urllib.parse.urlsplit(target).path.rstrip("/") == urllib.parse.urlsplit(url).path.rstrip("/"):
            return "SKIP", "bot challenge that reloads itself — check in a browser"
        return "WARN", f"meta refresh to {target} — link the destination"
    if re.match(r"redirect", live_title, re.I):
        return "WARN", f"page says {live_title[:40]!r} — link the destination"
    if not live_title and len(body) < SHELL_BYTES:
        return "WARN", f"a {len(body)}-byte page with no <title> — likely a shell or soft-404"
    return None


# How a page announces that it is finished, or has become something else. Every phrase
# here is about the page or product itself; plain prose ("the firm was shut down") is not
# matched, and only the top of the page is read, where such banners live.
_RETIRED = r"(?:maintained|updated|supported|developed)"
NOTICE_RE = re.compile(
    rf"no longer (?:being )?(?:actively )?{_RETIRED}"
    r"|not (?:under active development|actively (?:maintained|developed))"
    r"|(?:will be|has been|have been|is being|is|are) (?:discontinued|deprecated|sunset|retired|archived|shut down)"
    r"|(?:is|are) (?:shutting|winding) down"
    r"|may be out of date|being revamped"
    r"|(?<!what )is now (?:called|known as)|has been renamed|new name, same",
    re.I,
)
NOTICE_CHARS = 6_000  # visible characters read from the top of a page


def lifecycle_notice(body: str) -> str:
    """The sentence in which a page announces its own end or new name, else ""."""
    text = re.sub(r"<(script|style|svg|noscript)\b.*?</\1>", " ", strip_comments(body), flags=re.S | re.I)
    text = " ".join(html_lib.unescape(re.sub(r"<[^>]+>", " ", text)).split())[:NOTICE_CHARS]
    m = NOTICE_RE.search(text)
    return text[max(0, m.start() - 90):m.end() + 90].strip() if m else ""


def readme_notice(repo: str) -> str:
    """lifecycle_notice() of a GitHub repo's README. `git ls-remote` proves only that a
    repo exists; the README is where it says that it has been abandoned."""
    try:
        _, _, _, body = _fetch(f"https://raw.githubusercontent.com/{repo}/HEAD/README.md", timeout=20)
    except (urllib.error.URLError, OSError):
        return ""  # no README.md at the root, or a transient error: nothing to report
    return lifecycle_notice(body[:4_000])


def https_variant(url: str) -> str | None:
    """The https:// form of an http:// URL, or None for anything else."""
    return "https://" + url[len("http://"):] if url.startswith("http://") else None


def check_url(url: str, listed: tuple[str, str]) -> Result:
    """Fetch one external URL and classify it (see the module docstring)."""
    oembed = youtube_oembed_url(url)
    if oembed:
        try:
            _, _, _, body = _fetch(oembed, timeout=20)
            data = json.loads(body)
            return Result(url, "OK", f"YouTube: {data.get('title', '')!r} by {data.get('author_name', '')}")
        except urllib.error.HTTPError as exc:
            if exc.code in (400, 404):
                return Result(url, "FAIL", f"YouTube oEmbed HTTP {exc.code} — video removed or private")
            if exc.code in (401, 403, 429):  # 401 = owner disabled embedding; the video may still exist
                return Result(url, "SKIP", f"YouTube oEmbed HTTP {exc.code} — check in a browser")
            return Result(url, "ERROR", f"YouTube oEmbed HTTP {exc.code}")
        except (OSError, ValueError) as exc:
            return Result(url, "ERROR", f"YouTube oEmbed: {exc}")

    repo = github_repo(url)
    if repo and shutil.which("git"):
        try:
            proc = subprocess.run(
                ["git", "ls-remote", "--exit-code", f"https://github.com/{repo}", "HEAD"],
                capture_output=True, text=True, timeout=45,
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},  # never block on a credential prompt
            )
        except subprocess.TimeoutExpired:
            return Result(url, "ERROR", "git ls-remote timed out")
        if proc.returncode == 0:
            return Result(url, "OK", "GitHub repo exists (git ls-remote)", notice=readme_notice(repo))
        if "not found" in proc.stderr.lower():
            return Result(url, "FAIL", "GitHub repo not found")
        return Result(url, "ERROR", f"git ls-remote: {proc.stderr.strip()[:120]}")

    try:
        status, final, ctype, body = _fetch(url)
    except urllib.error.HTTPError as exc:
        try:
            err_body = exc.read(200_000).decode("utf-8", "replace")
        except OSError:
            err_body = ""
        st, detail = classify_http_error(exc.code, err_body)
        return Result(url, st, detail)
    except (urllib.error.URLError, OSError) as exc:
        if not host_resolves(url):
            return Result(url, "FAIL", "host no longer resolves (DNS)")
        reason = getattr(exc, "reason", exc)
        return Result(url, "ERROR", f"could not connect: {reason}")

    m = TITLE_RE.search(body)
    live_title = " ".join(html_lib.unescape(m.group(1)).split()) if m else ""
    if status == 202 or CHALLENGE_RE.search(live_title):
        return Result(url, "SKIP", f"HTTP {status} bot challenge — check in a browser")
    if not same_site(url, final):
        return Result(url, "WARN", f"redirected to another site: {final}")
    notice = lifecycle_notice(body) if "html" in ctype else ""
    signal = page_signal_problem(url, live_title, body, ctype)
    if signal:
        return Result(url, *signal, notice=notice)
    title, source = listed
    if "html" in ctype and title and live_title and not titles_match(title, source, live_title):
        detail = f"page title {live_title[:90]!r} shares little with the listed {title[:60]!r}"
        return Result(url, "WARN", detail, notice=notice)
    return Result(url, "OK", live_title[:90] or ctype, notice=notice)


def run_online(pages: dict[str, Page], workers: int = 8) -> int:
    """Check every unique external URL; print a grouped report; return #FAIL."""
    listed: dict[str, tuple[str, str]] = {}  # url -> (listed title, source)
    where: dict[str, set[str]] = {}
    for name, page in pages.items():
        for it in page.items:
            if is_external(it.href):
                listed.setdefault(it.href, (it.title, it.source))
        for a in page.anchors:
            if is_external(a.href):
                listed.setdefault(a.href, ("", ""))  # note links have no listed title to compare
                where.setdefault(a.href, set()).add(name)

    print(f"\nChecking {len(listed)} external URLs (this takes a few minutes)…")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(lambda u: check_url(u, listed[u]), sorted(listed)))
    for r in results:
        r.pages = sorted(where.get(r.url, ()))

    # Probe https:// for every working http:// link: a 200 over TLS means the link can be
    # upgraded. A connection failure proves nothing (a host can refuse this environment).
    def probe(r: Result) -> None:
        alt = https_variant(r.url)
        if alt and r.status == "OK":
            try:
                status, _, _, _ = _fetch(alt, timeout=20)
                r.https_ok = status == 200
            except (urllib.error.URLError, OSError):
                pass

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(probe, results))

    counts = {s: 0 for s in ("OK", "WARN", "SKIP", "ERROR", "FAIL")}
    for r in results:
        counts[r.status] += 1
    for status in ("FAIL", "ERROR", "WARN", "SKIP"):
        group = [r for r in results if r.status == status]
        if group:
            print(f"\n{status} ({len(group)}):")
            for r in group:
                print(f"  - {r.url}\n      {r.detail}  [{', '.join(r.pages)}]")
    upgradable = [r for r in results if r.https_ok]
    if upgradable:
        print(f"\nHTTPS available ({len(upgradable)}) — switch these links to https://:")
        for r in upgradable:
            print(f"  - {r.url}  [{', '.join(r.pages)}]")
    noticed = [r for r in results if r.notice]
    if noticed:
        print(f"\nNOTICES ({len(noticed)}) — the page announces its own end or a new name; read it:")
        for r in noticed:
            print(f"  - {r.url}  [{', '.join(r.pages)}]\n      …{r.notice}…")
    print("\n" + "  ".join(f"{k}: {v}" for k, v in counts.items()))
    return counts["FAIL"]


# --------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--online", action="store_true", help="also fetch every external link (slow)")
    ap.add_argument(
        "--warnings",
        nargs="?",
        const="",
        default=None,
        metavar="PAGE",
        help="list every house-style warning, or only those for pages whose name contains PAGE",
    )
    ap.add_argument("--report", action="store_true", help="print the cross-page reports (duplicate rows, search tags)")
    args = ap.parse_args(argv)

    if not INDEX.is_file():
        print("ERROR: index.html not found at repo root.", file=sys.stderr)
        return 1

    errors: list[str] = []
    raw_index = INDEX.read_text(encoding="utf-8")
    index_html = strip_comments(raw_index)
    linked = linked_topics(index_html)
    present = existing_topics()
    cards = parse_index(raw_index)
    card_order = [c.page for c in cards]

    # 1 & 2: cross-check index links against files on disk.
    for missing in sorted(linked - present):
        errors.append(f"index.html links topics/{missing} but the file is missing")
    for orphan in sorted(present - linked):
        errors.append(f"topics/{orphan} exists but is not linked from index.html")

    # 3–6, 8–17 and 19 per page; 7, 18 and 20 across pages. Warnings are gathered in
    # the same pass and never affect the exit code.
    pages: dict[str, Page] = {}
    by_file: dict[str, Page] = {}
    raw: dict[str, str] = {}
    graph: dict[str, set[str]] = {}
    warnings: list[Warning_] = []
    for fname in sorted(present):
        html = raw[fname] = (TOPICS_DIR / fname).read_text(encoding="utf-8")
        errors += check_page(f"topics/{fname}", html, present)
        page = pages[f"topics/{fname}"] = by_file[fname] = parse_page(html)
        graph[fname] = cross_link_targets(page)
        warnings += page_warnings(f"topics/{fname}", page, card_order)
    errors += check_reciprocity(graph)
    errors += check_cards(cards, by_file)
    errors += check_ceiling_exceptions(present)
    warnings += card_warnings(cards)

    if errors:
        print(f"✗ {len(errors)} problem(s) found:\n")
        for e in errors:
            print(f"  - {e}")
    else:
        edges = sum(len(v) for v in graph.values()) // 2
        print(f"✓ OK — {len(present)} topic page(s), all linked and well-formed; {edges} reciprocal cross-link pair(s).")
    print_warnings(warnings, args.warnings)
    if args.report:
        print_report(pages, cards, raw)

    failed = run_online(pages) if args.online else 0
    return 1 if errors or failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
