#!/usr/bin/env python3
"""Self-tests for tests/check_site.py — prove each check catches what it claims.

Standard library only, like the validator itself:

    uv run tests/test_check_site.py        # or: python3 -m unittest discover -s tests

Every test builds a tiny topic page in memory, so nothing here touches the
real site or the network.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_site as cs  # noqa: E402  (import after the path tweak above)

SIBLINGS = {"a.html", "b.html", "c.html"}


FAVICON = '<link rel="icon" href="data:image/svg+xml,<svg xmlns=\'http://www.w3.org/2000/svg\'></svg>" />'
META = '<meta name="description" content="A topic." />'


def page(
    rows: str,
    *,
    updated: str = "2026-09-25",
    extra: str = "",
    section: str = cs.FURTHER,
    head: str = FAVICON + META,
    title: str = "Topic — Topic References",
    description: str = "<p>What it is.</p><p>Why it matters.</p>",
    prereq: str = "",
    before: str = "",
    jump: str | None = None,
    footer: str = '<footer class="site-footer"><a href="../index.html">← Back to all topics</a></footer>',
) -> str:
    """A minimal topic page that passes every check, wrapping the given rows.

    Each keyword replaces one piece of the page, so a test can break exactly
    one rule: `section` is the heading the rows sit under, `before` is markup
    placed ahead of the description (for ordering tests), `prereq` is the
    inside of the prerequisites box, and `jump` replaces the jump list (which
    otherwise links the one section). The jump list shares the description's
    line, so row line numbers stay where the tests expect them.
    """
    box = f'<div class="prereq"><strong>Good to know first:</strong> {prereq}</div>' if prereq else ""
    sid, label = cs.SECTION_ANCHORS.get(section, ("", ""))
    if jump is None:
        jump = f'<nav class="jump-list"><ul><li><a href="#{sid}">{label}</a></li></ul></nav>'
    id_attr = f' id="{sid}"' if sid else ""
    return f"""<!DOCTYPE html><html><head><title>{title}</title>{head}
<link rel="stylesheet" href="../styles.css" /></head>
<body><a class="site-title" href="../index.html">Home</a>
<main><a class="back-link" href="../index.html">← All topics</a>
<h1>Topic</h1><p class="last-updated">Last updated: {updated}</p>
{before}
<section class="description">{description}{box}</section>{jump}
{extra}
<section class="resource-section"{id_attr}><h2>{section}</h2>
<ul class="resource-list">{rows}</ul></section></main>{footer}</body></html>"""


EXTERNAL_ROW = """<li class="resource-item">
  <a class="res-title" href="https://example.org/book" target="_blank" rel="noopener">A Book</a>
  <span class="res-source">— Someone (2024)</span>
  <span class="level" data-level="beginner">Beginner</span>
  <p class="resource-note">Good. Free copy <a href="https://example.org/free" target="_blank" rel="noopener">here</a>.</p>
</li>"""

CROSS_ROW = """<li class="resource-item">
  <a class="res-title" href="b.html">Topic B</a>
  <span class="res-source">— on this site</span>
  <p class="resource-note">Where B takes you next.</p>
</li>"""


def problems(html: str, name: str = "topics/a.html") -> list[str]:
    return cs.check_page(name, html, SIBLINGS)


class OfflineChecks(unittest.TestCase):
    def test_valid_page_has_no_problems(self) -> None:
        self.assertEqual(problems(page(EXTERNAL_ROW + CROSS_ROW)), [])

    def test_external_title_link_needs_target_and_rel(self) -> None:
        row = EXTERNAL_ROW.replace(' target="_blank" rel="noopener">A Book', ">A Book")
        self.assertTrue(any("target=\"_blank\"" in p and "example.org/book" in p for p in problems(page(row))))

    def test_link_nested_in_note_is_checked_too(self) -> None:
        row = EXTERNAL_ROW.replace('free" target="_blank" rel="noopener"', 'free" target="_blank"')
        self.assertTrue(any('rel="noopener"' in p and "example.org/free" in p for p in problems(page(row))))

    def test_cross_link_must_not_open_new_tab(self) -> None:
        row = CROSS_ROW.replace('href="b.html"', 'href="b.html" target="_blank" rel="noopener"')
        self.assertTrue(any("must not set target/rel" in p for p in problems(page(row))))

    def test_cross_link_must_not_carry_level_pill(self) -> None:
        row = CROSS_ROW.replace("</span>\n", '</span>\n  <span class="level" data-level="beginner">Beginner</span>\n', 1)
        self.assertTrue(any("must not carry a level pill" in p for p in problems(page(row))))

    def test_cross_link_needs_on_this_site_source(self) -> None:
        row = CROSS_ROW.replace("— on this site", "— this site")
        self.assertTrue(any("must use the source" in p for p in problems(page(row))))

    def test_on_this_site_row_must_link_a_bare_sibling(self) -> None:
        row = CROSS_ROW.replace('href="b.html"', 'href="../topics/b.html"')
        found = problems(page(row))
        self.assertTrue(any("must link a bare sibling filename" in p for p in found))
        self.assertTrue(any("relative link must be" in p for p in found))

    def test_dot_slash_and_missing_sibling_are_rejected(self) -> None:
        self.assertTrue(any("relative link must be" in p for p in problems(page(CROSS_ROW.replace("b.html", "./b.html")))))
        self.assertTrue(any("does not exist" in p for p in problems(page(CROSS_ROW.replace("b.html", "zzz.html")))))

    def test_self_link_is_rejected(self) -> None:
        self.assertTrue(any("links to itself" in p for p in problems(page(CROSS_ROW.replace("b.html", "a.html")))))

    def test_unknown_level_value_and_mismatched_label(self) -> None:
        bad_value = EXTERNAL_ROW.replace('data-level="beginner">Beginner', 'data-level="expert">Expert')
        self.assertTrue(any("unknown data-level" in p for p in problems(page(bad_value))))
        bad_label = EXTERNAL_ROW.replace('data-level="beginner">Beginner', 'data-level="beginner">Advanced')
        self.assertTrue(any("does not match data-level" in p for p in problems(page(bad_label))))

    def test_duplicate_resource_on_one_page(self) -> None:
        self.assertTrue(any("already listed" in p for p in problems(page(EXTERNAL_ROW + EXTERNAL_ROW))))

    def test_last_updated_must_be_a_real_date(self) -> None:
        self.assertTrue(any("not a real date" in p for p in problems(page(EXTERNAL_ROW, updated="2026-13-40"))))
        self.assertTrue(any("not YYYY-MM-DD" in p for p in problems(page(EXTERNAL_ROW, updated="Sept 2026"))))

    def test_markup_inside_comments_is_not_parsed_but_the_comment_is_reported(self) -> None:
        # The links inside the comment must not be read as real links (index.html documents its
        # card pattern in a comment); on a topic page the leftover comment itself is the problem.
        commented = '<!-- <a class="res-title" href="./nope.html">x</a> <a href="http://x.org">y</a> -->'
        found = problems(page(EXTERNAL_ROW, extra=commented))
        self.assertEqual(len(found), 1)
        self.assertIn("HTML comments left", found[0])

    def test_missing_skeleton_pieces_are_reported(self) -> None:
        found = problems("<html><body><p>no skeleton</p></body></html>")
        for piece in ("styles.css", "<h1>", "Last updated", "back link"):
            self.assertTrue(any(piece in p for p in found), piece)


class Structure(unittest.TestCase):
    """Checks 10–17 and 19: the structural half of the CLAUDE.md contract."""

    def has(self, text: str, html: str) -> None:
        found = problems(html)
        self.assertTrue(any(text in p for p in found), f"{text!r} not in {found}")

    def test_unknown_section_heading(self) -> None:
        self.has("unknown section heading", page(EXTERNAL_ROW, section="📦 Podcasts"))

    def test_sections_out_of_order_and_repeated(self) -> None:
        second = '<section class="resource-section"><h2>{}</h2><ul></ul></section>'
        self.has("out of order", page(EXTERNAL_ROW, section=cs.FURTHER, extra="").replace(
            "</main>", second.format(cs.SECTIONS[0]) + "</main>"))
        self.has("appears twice", page(EXTERNAL_ROW).replace("</main>", second.format(cs.FURTHER) + "</main>"))

    def test_description_must_exist_and_come_first(self) -> None:
        self.has("missing the description block", page(EXTERNAL_ROW).replace('class="description"', 'class="intro"'))
        early = f'<section class="resource-section"><h2>{cs.SECTIONS[0]}</h2><ul></ul></section>'
        self.has("must come before the first resource section", page(EXTERNAL_ROW, before=early))

    def test_template_leftovers(self) -> None:
        self.has("unfilled {{PLACEHOLDER}}", page(EXTERNAL_ROW, description="<p>{{WHAT THE TOPIC IS}}</p>"))

    def test_head_title_and_footer(self) -> None:
        self.has("missing the favicon", page(EXTERNAL_ROW, head=META))
        self.has("meta description", page(EXTERNAL_ROW, head=FAVICON))
        self.has("meta description", page(EXTERNAL_ROW, head=FAVICON + '<meta name="description" content="  " />'))
        self.has("<title> should be", page(EXTERNAL_ROW, title="Topic"))
        self.has("missing the site footer", page(EXTERNAL_ROW, footer=""))

    def test_row_needs_a_source_and_a_note(self) -> None:
        no_source = EXTERNAL_ROW.replace('<span class="res-source">— Someone (2024)</span>', "")
        self.has("has no source line", page(no_source))
        empty_note = CROSS_ROW.replace("Where B takes you next.", " ")
        self.has("has no note", page(empty_note))

    def test_cross_links_belong_last_in_further_reading(self) -> None:
        self.has("must sit in", page(CROSS_ROW, section=cs.SECTIONS[0]))
        self.has("cross-links go last", page(CROSS_ROW + EXTERNAL_ROW))
        self.assertEqual(problems(page(EXTERNAL_ROW + CROSS_ROW)), [])

    def test_page_must_be_self_contained(self) -> None:
        self.has("no <script>", page(EXTERNAL_ROW, extra="<script>alert(1)</script>"))
        self.has("no inline <style>", page(EXTERNAL_ROW, extra="<style>p{color:red}</style>"))
        self.has("external asset", page(EXTERNAL_ROW, extra='<img src="https://cdn.example.org/x.png" alt="" />'))
        cdn = '<link rel="stylesheet" href="https://cdn.example.org/a.css" />'
        self.has("external asset", page(EXTERNAL_ROW, head=FAVICON + META + cdn))
        # The favicon's data: URI mentions http://www.w3.org inside its value and must not trip this.
        self.assertEqual(problems(page(EXTERNAL_ROW)), [])

    def test_section_needs_its_fixed_id(self) -> None:
        self.has('needs id="further-reading"', page(EXTERNAL_ROW).replace(' id="further-reading"', ""))
        wrong = page(EXTERNAL_ROW).replace('id="further-reading"', 'id="more"')
        self.has("not id='more'", wrong)

    def test_jump_list_exists_once_between_description_and_sections(self) -> None:
        nav = '<nav class="jump-list"><ul><li><a href="#further-reading">Further reading</a></li></ul></nav>'
        self.has("missing the jump list", page(EXTERNAL_ROW, jump=""))
        self.has("must come after the description", page(EXTERNAL_ROW, jump="", before=nav))
        late = page(EXTERNAL_ROW, jump="").replace("</main>", nav + "</main>")
        self.has("must come before the first resource section", late)
        self.has("a second jump list", page(EXTERNAL_ROW, extra=nav))

    def test_jump_list_matches_the_sections_present(self) -> None:
        def nav(*links: tuple[str, str]) -> str:
            items = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in links)
            return f'<nav class="jump-list"><ul>{items}</ul></nav>'

        self.has("must link, in order: Further reading (#further-reading)",
                 page(EXTERNAL_ROW, jump=nav(("#further-reading", "Going deeper"))))
        # A link to a section the page does not have is wrong twice over.
        extra_link = nav(("#books", "Books"), ("#further-reading", "Further reading"))
        self.has("#books names no section", page(EXTERNAL_ROW, jump=extra_link))
        self.has("must link, in order", page(EXTERNAL_ROW, jump=extra_link))
        # Two sections: both linked, in page order.
        books = f'<section class="resource-section" id="books"><h2>{cs.SECTIONS[0]}</h2><ul></ul></section>'
        two = page(EXTERNAL_ROW, extra=books, jump=extra_link)
        self.assertEqual(problems(two), [])
        reversed_ = nav(("#further-reading", "Further reading"), ("#books", "Books"))
        self.has("must link, in order", page(EXTERNAL_ROW, extra=books, jump=reversed_))

    def test_fragment_link_must_name_a_section(self) -> None:
        to_section = EXTERNAL_ROW.replace("Good.", 'See <a href="#further-reading">below</a>.')
        self.assertEqual(problems(page(to_section)), [])
        self.has("#nowhere names no section", page(EXTERNAL_ROW.replace("Good.", '<a href="#nowhere">x</a>.')))

    def test_prereq_link_needs_a_cross_link_row(self) -> None:
        link = 'see <a href="b.html">Topic B</a>'
        self.has("has no cross-link row", page(EXTERNAL_ROW, prereq=link))
        self.assertEqual(problems(page(EXTERNAL_ROW + CROSS_ROW, prereq=link)), [])
        # ...and it does not count towards reciprocity, which reads rows only.
        self.assertEqual(cs.cross_link_targets(cs.parse_page(page(EXTERNAL_ROW, prereq=link))), set())


class Cards(unittest.TestCase):
    """Check 18 and the landing-card parser."""

    INDEX = """<section id="topic-grid">
      <!-- <a class="topic-card" href="topics/<slug>.html" data-tags="kw"> pattern, not a card -->
      <a class="topic-card" href="topics/a.html" data-tags="alpha one"><h3>Topic</h3><p>First.</p></a>
      <a class="topic-card" href="topics/b.html" data-tags="beta two"><h3>Topic B</h3><p>Second.</p></a>
    </section>"""

    def pages(self) -> dict[str, cs.Page]:
        b = page(EXTERNAL_ROW).replace("<h1>Topic</h1>", "<h1>Topic B</h1>")
        return {"a.html": cs.parse_page(page(EXTERNAL_ROW)), "b.html": cs.parse_page(b)}

    def test_cards_are_parsed_in_order_and_comments_skipped(self) -> None:
        cards = cs.parse_index(self.INDEX)
        found = [(c.page, c.title, c.tags) for c in cards]
        self.assertEqual(found, [("a.html", "Topic", "alpha one"), ("b.html", "Topic B", "beta two")])

    def test_matching_cards_have_no_problems(self) -> None:
        self.assertEqual(cs.check_cards(cs.parse_index(self.INDEX), self.pages()), [])

    def test_duplicate_card_title_mismatch_and_bad_tags(self) -> None:
        bad = self.INDEX.replace("<h3>Topic B</h3>", "<h3>Something Else</h3>")
        bad = bad.replace('data-tags="beta two"', 'data-tags="Beta Two"')
        bad += '<a class="topic-card" href="topics/a.html" data-tags=""><h3>Topic</h3><p>Again.</p></a>'
        found = cs.check_cards(cs.parse_index(bad), self.pages())
        for text in ("differs from the page's <h1>", "must be lower-case", "second card for", "has no data-tags"):
            self.assertTrue(any(text in p for p in found), f"{text!r} not in {found}")


class Warnings(unittest.TestCase):
    """House-style warnings: reported, counted, and never failures."""

    ORDER = ["a.html", "b.html", "c.html"]

    def rules(self, html: str) -> list[str]:
        return [w.rule for w in cs.page_warnings("topics/a.html", cs.parse_page(html), self.ORDER)]

    def test_clean_page_has_no_warnings(self) -> None:
        self.assertEqual(self.rules(page(EXTERNAL_ROW + CROSS_ROW)), [])

    def test_long_description(self) -> None:
        wordy = "<p>" + "word " * (cs.DESCRIPTION_MAX_WORDS + 1) + "</p>"
        self.assertEqual(self.rules(page(EXTERNAL_ROW, description=wordy)), ["description"])
        three = "<p>One.</p><p>Two.</p><p>Three.</p>"
        self.assertEqual(self.rules(page(EXTERNAL_ROW, description=three)), ["description"])
        # The prerequisites box is not part of the description's budget.
        self.assertEqual(self.rules(page(EXTERNAL_ROW, prereq="word " * 300)), [])

    def test_long_note_counts_link_text(self) -> None:
        long_note = EXTERNAL_ROW.replace("Good.", "word " * cs.NOTE_MAX_WORDS)
        self.assertEqual(self.rules(page(long_note)), ["note"])

    def test_pill_rules_by_section(self) -> None:
        unpilled = EXTERNAL_ROW.replace('<span class="level" data-level="beginner">Beginner</span>', "")
        self.assertEqual(self.rules(page(unpilled, section=cs.SECTIONS[0])), ["pill"])
        self.assertEqual(self.rules(page(unpilled, section=cs.FURTHER)), ["pill"])
        self.assertEqual(self.rules(page(unpilled, section=cs.TOOLS)), [])
        self.assertEqual(self.rules(page(EXTERNAL_ROW, section=cs.TOOLS)), ["pill"])
        # A cross-link never carries a pill, and is never asked for one.
        self.assertEqual(self.rules(page(CROSS_ROW)), [])

    def test_videos_and_articles_must_be_dated(self) -> None:
        undated = EXTERNAL_ROW.replace("— Someone (2024)", "— Someone")
        for section in (cs.SECTIONS[2], cs.SECTIONS[3]):
            self.assertEqual(self.rules(page(undated, section=section)), ["date"])
            # A year glued to a name counts (TED2015), and so does a word saying why there is none.
            for source in ("— Someone, TED2015", "— Someone (rev. 2024)", "— Someone (maintained)",
                           "— Someone (ongoing)", "— Someone (annual)", "— Someone (undated)"):
                row = EXTERNAL_ROW.replace("— Someone (2024)", source)
                self.assertEqual(self.rules(page(row, section=section)), [], source)
        # Other sections hold living sites and references, and are not checked.
        self.assertEqual(self.rules(page(undated, section=cs.SECTIONS[4])), [])
        # A long number is not a year.
        self.assertFalse(cs.SOURCE_DATE_RE.search("— Paper 120245"))

    def test_cross_link_order_follows_the_landing_page(self) -> None:
        to_c = CROSS_ROW.replace("b.html", "c.html")
        self.assertEqual(self.rules(page(CROSS_ROW + to_c)), [])
        self.assertEqual(self.rules(page(to_c + CROSS_ROW)), ["order"])

    def test_section_and_page_size(self) -> None:
        def rows(n: int) -> str:
            return "".join(EXTERNAL_ROW.replace("example.org/book", f"example.org/book{i}") for i in range(n))

        self.assertEqual(self.rules(page(rows(cs.SECTION_MAX_ROWS))), [])
        self.assertEqual(self.rules(page(rows(cs.SECTION_MAX_ROWS + 1))), ["size"])

    def test_raised_ceiling_applies_to_its_page_and_section_only(self) -> None:
        def rows(n: int) -> str:
            return "".join(EXTERNAL_ROW.replace("example.org/book", f"example.org/book{i}") for i in range(n))

        saved = cs.CEILING_EXCEPTIONS
        cs.CEILING_EXCEPTIONS = {
            "a.html": {"page": 18, "sections": {"further-reading": 17}, "reason": "r", "granted": "2026-12-16"}
        }
        try:
            sixteen = cs.parse_page(page(rows(16)))
            self.assertEqual(self.rules(page(rows(16))), [])  # a.html: within its raised ceiling
            other = [w.rule for w in cs.page_warnings("topics/b.html", sixteen, self.ORDER)]
            self.assertEqual(other, ["size"])  # b.html: the default still holds
            self.assertEqual(self.rules(page(rows(18))), ["size"])  # over the raised section ceiling
            books = page(rows(16), section=cs.SECTIONS[0])
            self.assertEqual(self.rules(books), ["size"])  # Books was not raised
            self.assertEqual(self.rules(page(rows(17))), [])  # exactly at both raised ceilings
            self.assertEqual(self.rules(page(rows(19))), ["size", "size"])  # section 19 > 17 and page 19 > 18
        finally:
            cs.CEILING_EXCEPTIONS = saved

    def test_tag_count(self) -> None:
        many = cs.Card(href="topics/a.html", tags=" ".join(f"t{i}" for i in range(cs.TAGS_MAX_WORDS + 1)), line=3)
        few = cs.Card(href="topics/b.html", tags="one two", line=4)
        self.assertEqual([w.rule for w in cs.card_warnings([many, few])], ["tags"])


class Reports(unittest.TestCase):
    """--report: cross-page duplicates and search-tag coverage."""

    def test_same_url_on_two_pages_with_a_level_mismatch(self) -> None:
        other = EXTERNAL_ROW.replace('data-level="beginner">Beginner', 'data-level="advanced">Advanced')
        pages = {"topics/a.html": cs.parse_page(page(EXTERNAL_ROW)), "topics/b.html": cs.parse_page(page(other))}
        lines = cs.duplicate_rows(pages)
        self.assertIn("https://example.org/book", lines[0])
        self.assertIn("levels differ", lines[0])
        self.assertEqual(len(lines), 3)
        # A URL on one page only, or only inside a note, is not a duplicate.
        self.assertEqual(cs.duplicate_rows({"topics/a.html": pages["topics/a.html"]}), [])

    def test_same_title_at_two_addresses(self) -> None:
        row = EXTERNAL_ROW.replace("A Book", "Human-level control (2nd ed.)")
        copy = row.replace("https://example.org/book", "https://example.net/copy.pdf").replace(" (2nd ed.)", "")
        pages = {"topics/a.html": cs.parse_page(page(row)), "topics/b.html": cs.parse_page(page(copy))}
        lines = cs.duplicate_titles(pages)
        self.assertEqual(len(lines), 3)
        self.assertIn("example.net/copy.pdf", lines[2])
        # The same address twice is duplicate_rows' business, not this report's.
        same = {"topics/a.html": cs.parse_page(page(row)), "topics/b.html": cs.parse_page(page(row))}
        self.assertEqual(cs.duplicate_titles(same), [])

    def test_superlatives_are_counted_per_page(self) -> None:
        praised = EXTERNAL_ROW.replace("Good.", "The single best book there is.")
        pages = {"topics/a.html": cs.parse_page(page(praised + CROSS_ROW)), "topics/b.html": cs.parse_page(page(EXTERNAL_ROW))}
        self.assertEqual(cs.superlative_report(pages), ["    1 of 1   topics/a.html"])

    def test_staleness_report(self) -> None:
        termed = EXTERNAL_ROW.replace("https://example.org/book", "https://example.edu/cs101/fa26/")
        dated = EXTERNAL_ROW.replace("https://example.org/book", "https://example.org/x").replace(
            "Good.", "A second edition is due in January.")
        lines = cs.staleness_report({"topics/a.html": cs.parse_page(page(termed + dated))})
        text = "\n".join(lines)
        self.assertIn("2026-09-25", text)
        self.assertIn("topics/a.html:10  A Book", text)  # the term-scoped row
        self.assertIn("is due in", text)
        clean = cs.staleness_report({"topics/a.html": cs.parse_page(page(EXTERNAL_ROW))})
        self.assertEqual(clean.count("    none"), 2)

    def test_tag_words_absent_from_the_page(self) -> None:
        card = cs.Card(href="topics/a.html", tags="book books example zebra ml", line=1)
        lines = cs.tag_report([card], {"a.html": page(EXTERNAL_ROW)})
        # "book" is on the page, "books" matches by its stem, "example" is in a link target,
        # "ml" is too short to compare; only "zebra" is reported.
        self.assertEqual(lines, ["  a.html: zebra"])


class CeilingExceptions(unittest.TestCase):
    """Check 20 and the --report line for owner-raised ceilings."""

    def setUp(self) -> None:
        self.saved = cs.CEILING_EXCEPTIONS

    def tearDown(self) -> None:
        cs.CEILING_EXCEPTIONS = self.saved

    def test_entries_must_name_real_pages_and_sections_and_say_why(self) -> None:
        cs.CEILING_EXCEPTIONS = {
            "a.html": {"page": 70, "sections": {"papers": 20}, "reason": "four sub-areas", "granted": "2026-12-16"},
            "zzz.html": {"page": 70, "reason": "x", "granted": "2026-12-16"},
            "b.html": {"sections": {"paper": 20}, "reason": "", "granted": ""},
        }
        found = cs.check_ceiling_exceptions(SIBLINGS)
        self.assertEqual(len(found), 3, found)
        self.assertTrue(any("'zzz.html'" in p and "no such page" in p for p in found))
        self.assertTrue(any("unknown section id 'paper'" in p for p in found))
        self.assertTrue(any("'b.html'" in p and "reason" in p for p in found))

    def test_report_shows_how_much_of_the_ceiling_is_used(self) -> None:
        cs.CEILING_EXCEPTIONS = {
            "a.html": {"page": 70, "sections": {"further-reading": 20}, "reason": "why", "granted": "2026-12-16"}
        }
        lines = cs.ceiling_report({"topics/a.html": cs.parse_page(page(EXTERNAL_ROW + CROSS_ROW))})
        self.assertEqual(lines, ["a.html: page 1/70, further-reading 1/20 — why (granted 2026-12-16)"])

    def test_the_real_exceptions_are_well_formed(self) -> None:
        cs.CEILING_EXCEPTIONS = self.saved
        self.assertEqual(cs.check_ceiling_exceptions(cs.existing_topics()), [])


class Reciprocity(unittest.TestCase):
    def test_one_way_link_is_reported(self) -> None:
        found = cs.check_reciprocity({"a.html": {"b.html"}, "b.html": set()})
        self.assertEqual(found, ["topics/a.html links b.html, but topics/b.html does not link back"])

    def test_symmetric_but_incomplete_family_is_fine(self) -> None:
        # a–b and b–c linked both ways, a–c not linked at all: symmetry, not completeness.
        graph = {"a.html": {"b.html"}, "b.html": {"a.html", "c.html"}, "c.html": {"b.html"}}
        self.assertEqual(cs.check_reciprocity(graph), [])

    def test_cross_link_targets_reads_only_sibling_rows(self) -> None:
        self.assertEqual(cs.cross_link_targets(cs.parse_page(page(EXTERNAL_ROW + CROSS_ROW))), {"b.html"})


class OnlineHelpers(unittest.TestCase):
    """The pure decision helpers behind --online; no network involved."""

    def test_recycled_url_with_unrelated_title_is_flagged(self) -> None:
        # The two real cases from the 2026-09-25 review: recycled URLs showing other content.
        beeple = ("Beeple, Everydays: The First 5000 Days", "— Christie's (2021)")
        self.assertFalse(cs.titles_match(*beeple, "Château Lafite-Rothschild 1990 | Christie's"))
        self.assertTrue(cs.titles_match(*beeple, "Beeple (b. 1981), EVERYDAYS: THE FIRST 5000 DAYS | Christie's"))
        boden = ("Banking On It: How I Disrupted an Industry", "— Anne Boden, Penguin (2020)")
        self.assertFalse(cs.titles_match(*boden, "Dresden"))
        self.assertTrue(cs.titles_match(*boden, "Banking On It"))

    def test_short_brand_titles_are_not_false_alarms(self) -> None:
        # Seen as noise in the first --online run: brand names diluted by the source text.
        self.assertTrue(cs.titles_match("CryptoZombies", "— Loom Network", "#1 Solidity Tutorial | CryptoZombies"))
        self.assertTrue(cs.titles_match("Applying ML", "— Eugene Yan", "ApplyingML - Papers, Guides, and Interviews"))
        self.assertTrue(cs.titles_match("CS231n Course Notes", "— Stanford", "CS231n Deep Learning for Computer Vision"))

    def test_same_site_ignores_www_and_path_changes(self) -> None:
        self.assertTrue(cs.same_site("https://ethereum.org/en/dao/", "https://ethereum.org/dao/"))
        self.assertTrue(cs.same_site("http://www.example.org/a", "https://example.org/b"))
        self.assertFalse(cs.same_site("https://docs.makerdao.com/", "https://developers.skyeco.com/"))

    def test_http_error_classification(self) -> None:
        self.assertEqual(cs.classify_http_error(404, "")[0], "FAIL")
        self.assertEqual(cs.classify_http_error(410, "")[0], "FAIL")
        self.assertEqual(cs.classify_http_error(403, "<title>Just a moment...</title>")[0], "SKIP")
        self.assertEqual(cs.classify_http_error(429, "")[0], "SKIP")
        self.assertEqual(cs.classify_http_error(503, "")[0], "ERROR")
        # A redirect loop (urllib reports it as the 3xx) is a bot/cookie symptom, not a dead page.
        self.assertEqual(cs.classify_http_error(302, "")[0], "SKIP")

    def test_hosting_interstitial_is_a_bot_wall(self) -> None:
        self.assertTrue(cs.CHALLENGE_RE.search("One moment, please..."))

    def test_untrustworthy_200_pages(self) -> None:
        u = "https://example.org/old/"
        f = cs.page_signal_problem
        self.assertEqual(f(u, "", "<html><body>x</body></html>", "text/html")[0], "WARN")  # tiny, no title
        self.assertIsNone(f(u, "", "<p>" + "x" * cs.SHELL_BYTES + "</p>", "text/html"))  # full page, no title
        self.assertIn("destination", f(u, "Redirecting…", "", "text/html")[1])
        moved = '<meta http-equiv="refresh" content="0;url=/f22" />'
        self.assertEqual(f(u, "Old page", moved, "text/html"), ("WARN", "meta refresh to https://example.org/f22 — link the destination"))
        same = '<meta http-equiv="refresh" content="5; URL=\'/old/\'" />'
        self.assertEqual(f(u, "", same, "text/html")[0], "SKIP")  # a challenge that reloads itself
        self.assertIsNone(f(u, "A Real Title", "<p>body</p>", "text/html"))
        self.assertIsNone(f(u, "", "%PDF", "application/pdf"))

    def test_lifecycle_notices_seen_in_december_2026(self) -> None:
        f = cs.lifecycle_notice
        for text in (
            "⚠ No longer maintained. This tutorial was written for models that have been retired",
            "Please note that this resource is no longer actively maintained.",
            "This repository is not under active development anymore",
            "Marble and the Marble API will be discontinued on January 8, 2027.",
            "These docs are being revamped as part of the platform transition and may be out of date.",
            "Tally is now Cactus. New name, same platform.",
        ):
            self.assertTrue(f(f"<body><p>{text}</p></body>"), text)
        # Ordinary prose, script source and text far down the page are not notices.
        self.assertEqual(f("<p>The institute was closed by the Gestapo in 1933. Rollups are now cheap.</p>"), "")
        self.assertEqual(f("<script>var s = 'no longer maintained';</script><p>Fine.</p>"), "")
        self.assertEqual(f("<p>" + "word " * cs.NOTICE_CHARS + "no longer maintained</p>"), "")
        # False alarms from the first full sweep: an encyclopedia's phrasing, an HTML comment
        # about a CSS library, and an interface string for a removed forum post.
        self.assertEqual(f("<p>Turing proposed what is now known as the Turing Test.</p>"), "")
        self.assertEqual(f("<!-- <p>The layout classes are deprecated</p> --><p>GAN Lab</p>"), "")
        self.assertEqual(f("<p>This item is no longer available</p>"), "")

    def test_https_variant(self) -> None:
        self.assertEqual(cs.https_variant("http://example.org/a?b=1"), "https://example.org/a?b=1")
        self.assertIsNone(cs.https_variant("https://example.org/"))

    def test_youtube_and_github_routing(self) -> None:
        self.assertIsNotNone(cs.youtube_oembed_url("https://www.youtube.com/watch?v=bBC-nXj3Ng4"))
        self.assertIsNotNone(cs.youtube_oembed_url("https://www.youtube.com/playlist?list=PL123"))
        self.assertIsNone(cs.youtube_oembed_url("https://www.youtube.com/@berkeley-cs188"))
        self.assertEqual(cs.github_repo("https://github.com/karpathy/nanoGPT"), "karpathy/nanoGPT")
        self.assertIsNone(cs.github_repo("https://github.com/karpathy/nanoGPT/tree/master/data"))
        self.assertIsNone(cs.github_repo("https://gist.github.com/x/y"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
