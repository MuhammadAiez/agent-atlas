#!/usr/bin/env python3
"""Check that this repository's own claims hold.

Agent Atlas asks to be trusted on arithmetic: 240 agents across 40 systems, a
maturity split, a visible denominator of 66 conversations, and a promise that
every page cites a source that is actually in that denominator. Those claims sit
in four places at once - the README, ``registry/CATALOG.csv``,
``registry/SOURCES.md`` and the 40 pages - and nothing stopped them drifting
apart on the next edit.

This script is the check. It reads no network, imports nothing outside the
standard library, and exits non-zero on the first inconsistency it can describe.

    python scripts/verify_catalog.py          # report everything
    python scripts/verify_catalog.py --quiet  # only failures

Every check here corresponds to a sentence in the README. If a check is wrong,
the README is the specification - fix the claim or fix the data, not the test.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENTS = ROOT / "agents"

# Number words, because these documents write small counts out. A
# sentence that says "three" and a table that says 3 are the same
# claim, and the point of this script is that they are compared.
WORDS = {word: value for value, word in enumerate(
    ("zero one two three four five six seven eight nine ten eleven "
     "twelve thirteen fourteen fifteen sixteen seventeen eighteen "
     "nineteen").split())}
# up to the 40 systems that there are, so that the table does not end at the
# last number that somebody needed
WORDS.update({ten + ("-" + one if one else ""): start + value
              for ten, start in (("twenty", 20), ("thirty", 30),
                                 ("forty", 40))
              for value, one in enumerate([""] + list(WORDS)[1:10])})
CATALOG = ROOT / "registry" / "CATALOG.csv"
SOURCES = ROOT / "registry" / "SOURCES.md"
README = ROOT / "README.md"
CONTRIBUTING = ROOT / "CONTRIBUTING.md"

REQUIRED_SECTIONS = ["Agents", "Architecture", "Governance", "Sources"]
MATURITIES = {"specified", "partial", "concept"}
CONFIDENCES = {"high", "medium", "low"}


class Report:
    def __init__(self, quiet: bool = False) -> None:
        self.failures: list[str] = []
        self.checks = 0
        self.quiet = quiet
        self.groups: list[str] = []

    def group(self, name: str) -> None:
        """Open a group, recording its name as well as printing it.

        The names used to be bare prints and the documented list was a
        constant, so the two could not disagree with reality - only with
        each other. They did: a ninth group was added and the constant,
        the table in CONTRIBUTING and the words "eight groups" all stayed
        as they were, because the check compared the constant with the
        table and neither with the script.
        """
        self.groups.append(name)
        print(f"\n{name}")

    def ok(self, label: str, detail: str = "") -> None:
        self.checks += 1
        if not self.quiet:
            print(f"  ok    {label}{(' - ' + detail) if detail else ''}")

    def fail(self, label: str, detail: str) -> None:
        self.checks += 1
        self.failures.append(f"{label}: {detail}")
        print(f"  FAIL  {label} - {detail}")

    def check(self, label: str, condition: bool, detail: str = "") -> bool:
        """``detail`` explains a failure, so it is printed only on one.

        It used to be printed either way, which produced lines like
        "ok  README states the size of the archive scored - claim not
        found": a passing check reporting that it found nothing. The check
        was sound; the line was not.
        """
        if condition:
            self.ok(label)
        else:
            self.fail(label, detail or "condition not met")
        return condition


# -- parsing ----------------------------------------------------------------

def table_rows(block: str) -> list[list[str]]:
    """Cells of every data row in a markdown table, header and rule removed.

    The first non-rule row of a table is its header, so it is dropped: these
    tables are counted, and counting the header is how an off-by-one gets into
    a figure the README then publishes.
    """
    rows = []
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        if re.fullmatch(r"\|[\s\-|:]+\|", line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        rows.append(cells)
    return rows[1:] if rows else rows


def normalise_title(value: str) -> str:
    """Lowercase, alphanumeric-only form of a conversation title.

    Pages carry a title-cased, punctuation-stripped, truncated rendering of the
    name that ``SOURCES.md`` holds in full ("Aurgus Control Plan" against
    "AURGUS - Control plan"). Comparing the raw strings would report a drift
    that is only a difference of rendering.
    """
    return re.sub(r"[^a-z0-9]", "", value.lower())


def names_a_tool(page: str) -> bool:
    """Does any agent on this page have a named tool?

    Mirrors ``atlas.catalog.System.tools_specified`` in the orchestrator,
    which reads the same Tools column out of the shipped catalogue data. The
    two must agree: a count derived here that disagrees with the one the
    library reports would make a figure true in one repository and false in
    the other, which is the drift this script exists to stop.
    """
    for line in section(page, "Agents").splitlines():
        if not line.strip().startswith("|") or "---" in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] == "Agent":
            continue
        if cells[2].lower() not in ("not specified", "", "-"):
            return True
    return False


def rule_count(page: str) -> int:
    """How many governance rules a page states.

    A rule is a top-level bullet under ``## Governance``. Three checks now
    count them - the per-system column, the catalogue-wide denominator and
    CONTRIBUTING.md's total - and they must count the same way or they can
    disagree while all three pass.
    """
    return len([line for line in section(page, "Governance").splitlines()
                if line.startswith("- ")])


def section(text: str, name: str) -> str:
    """The body of one ``## name`` section."""
    match = re.search(rf"^## {re.escape(name)}\s*$(.*?)(?=^## |\Z)",
                      text, re.S | re.M)
    return match.group(1) if match else ""


def meta_field(text: str, field: str) -> str | None:
    match = re.search(rf"\|\s*\*\*{re.escape(field)}\*\*\s*\|\s*([^|]*?)\s*\|", text)
    return match.group(1) if match else None


def read_catalog() -> list[dict[str, str]]:
    with CATALOG.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def read_pages() -> dict[str, str]:
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted(AGENTS.glob("*.md"))}


# -- checks -----------------------------------------------------------------

def check_pages(report: Report, pages: dict[str, str]) -> None:
    report.group("Pages")
    for slug, text in pages.items():
        missing = [s for s in REQUIRED_SECTIONS if not re.search(rf"^## {s}\s*$", text, re.M)]
        report.check(f"{slug}: has every section", not missing,
                     f"missing {missing}" if missing else "")

        order = [s for s in REQUIRED_SECTIONS if re.search(rf"^## {s}\s*$", text, re.M)]
        report.check(f"{slug}: sections in order", order == REQUIRED_SECTIONS,
                     f"found {order}" if order != REQUIRED_SECTIONS else "")

        for field, allowed in (("Maturity", MATURITIES), ("Confidence", CONFIDENCES)):
            value = meta_field(text, field)
            report.check(f"{slug}: {field.lower()} is a known value",
                         value in allowed, f"got {value!r}")

        report.check(f"{slug}: declares a category",
                     bool((meta_field(text, "Category") or "").strip()), "empty")

        # "Nothing is invented" shows up as an explicit placeholder, never a gap.
        empty = [
            row for row in table_rows(section(text, "Agents"))
            if any(cell == "" for cell in row)
        ]
        report.check(f"{slug}: no empty cells in the agent table", not empty,
                     f"{len(empty)} row(s) with a blank cell")

        report.check(f"{slug}: keeps the provenance footer",
                     "nothing here was invented" in text.lower(), "footer missing")


def check_catalog(report: Report, pages: dict[str, str],
                  rows: list[dict[str, str]]) -> None:
    report.group("Catalogue")
    by_slug = {row["slug"]: row for row in rows}

    report.check("one CSV row per page", set(by_slug) == set(pages),
                 f"only in csv: {sorted(set(by_slug) - set(pages))}; "
                 f"only in agents/: {sorted(set(pages) - set(by_slug))}")
    report.check("no duplicate slugs in the CSV", len(by_slug) == len(rows),
                 f"{len(rows)} rows, {len(by_slug)} distinct slugs")

    for slug, row in sorted(by_slug.items()):
        text = pages.get(slug)
        if text is None:
            continue
        declared = meta_field(text, "Named agents")
        counted = len(table_rows(section(text, "Agents")))
        try:
            csv_count = int(row["agents"])
            declared_count = int(declared or "")
        except ValueError:
            report.fail(f"{slug}: agent counts are numbers",
                        f"csv={row['agents']!r} page={declared!r}")
            continue
        report.check(
            f"{slug}: agent count agrees three ways",
            csv_count == declared_count == counted,
            f"csv={csv_count} page={declared_count} table rows={counted}",
        )
        report.check(f"{slug}: maturity matches the CSV",
                     row["maturity"] == meta_field(text, "Maturity"),
                     f"csv={row['maturity']!r} page={meta_field(text, 'Maturity')!r}")
        report.check(f"{slug}: confidence matches the CSV",
                     row["confidence"] == meta_field(text, "Confidence"),
                     f"csv={row['confidence']!r} page={meta_field(text, 'Confidence')!r}")
        report.check(f"{slug}: first_seen is an ISO date",
                     bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["first_seen"])),
                     f"got {row['first_seen']!r}")


def check_readme(report: Report, rows: list[dict[str, str]]) -> None:
    report.group("README")
    text = README.read_text(encoding="utf-8")
    by_slug = {row["slug"]: row for row in rows}

    index = {}
    for line in text.splitlines():
        match = re.match(
            r"\|\s*\[([^\]]+)\]\(agents/([a-z0-9-]+)\.md\)\s*\|\s*(\d+)\s*\|"
            r"\s*(\w+)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|", line.strip())
        if match:
            name, slug, agents, maturity, first_seen = match.groups()
            index[slug] = (name, int(agents), maturity, first_seen)

    report.check("every system is in the README index", set(index) == set(by_slug),
                 f"missing from README: {sorted(set(by_slug) - set(index))}; "
                 f"unknown in README: {sorted(set(index) - set(by_slug))}")

    for slug, (name, agents, maturity, first_seen) in sorted(index.items()):
        row = by_slug.get(slug)
        if row is None:
            continue
        report.check(f"index row {slug} matches the CSV",
                     (agents, maturity, first_seen)
                     == (int(row["agents"]), row["maturity"], row["first_seen"]),
                     f"README=({agents}, {maturity}, {first_seen}) "
                     f"CSV=({row['agents']}, {row['maturity']}, {row['first_seen']})")
        report.check(f"index link for {slug} resolves",
                     (AGENTS / f"{slug}.md").exists(), "target file missing")

    total_agents = sum(int(r["agents"]) for r in rows)
    headline = re.search(r"\*\*(\d+) named agents across (\d+) agent systems", text)
    if report.check("headline states the totals", headline is not None,
                    "pattern not found"):
        claimed_agents, claimed_systems = (int(g) for g in headline.groups())
        report.check("headline agent total matches the CSV",
                     claimed_agents == total_agents,
                     f"README says {claimed_agents}, CSV sums to {total_agents}")
        report.check("headline system total matches the CSV",
                     claimed_systems == len(rows),
                     f"README says {claimed_systems}, CSV has {len(rows)}")

    report.check("index agent counts sum to the headline",
                 sum(v[1] for v in index.values()) == total_agents,
                 f"index sums to {sum(v[1] for v in index.values())}, "
                 f"CSV to {total_agents}")

    actual = {m: sum(1 for r in rows if r["maturity"] == m) for m in MATURITIES}
    for maturity, count in sorted(actual.items()):
        claimed = re.search(
            rf"^\|\s*{maturity}\s*\|[^|]*\|\s*(\d+)\s*\|", text, re.M)
        if report.check(f"maturity table lists {maturity}", claimed is not None,
                        "row not found"):
            report.check(f"maturity count for {maturity} matches the CSV",
                         int(claimed.group(1)) == count,
                         f"README says {claimed.group(1)}, CSV has {count}")

    for label, pattern in (
        ("'counting the 40 pages' matches the CSV", r"Counting the (\d+) pages"),
        ("'N of 40' denominators match the CSV", r"\*\*\d+ of (\d+)\*\*"),
    ):
        found = {int(m) for m in re.findall(pattern, text)}
        report.check(label, found <= {len(rows)} or not found,
                     f"README uses denominators {sorted(found)}, "
                     f"but there are {len(rows)} systems")


def check_sources(report: Report, pages: dict[str, str]) -> None:
    report.group("Sources")
    text = SOURCES.read_text(encoding="utf-8")
    rows = [r for r in table_rows(text) if len(r) >= 2]
    # (date, normalised title) pairs, so a citation is matched on both.
    listed = [(r[0], normalise_title(r[1])) for r in rows]

    # The inclusion bar makes the selection checkable in one direction: nothing
    # below the stated score got in. It cannot prove the reverse - a
    # conversation above the bar may still have been excluded on reading for
    # describing no system - so this checks containment, not reconstruction.
    bar = re.search(r"\*\*Inclusion bar:\*\*\s*(\d+) or more agent mentions", text)
    if report.check("SOURCES states an inclusion bar", bar is not None,
                    "claim not found"):
        threshold = int(bar.group(1))
        scored = [r for r in rows if len(r) >= 3 and r[2].isdigit()]
        report.check("every listed conversation carries a numeric score",
                     len(scored) == len(rows),
                     f"{len(rows) - len(scored)} row(s) without a score")
        below = [(r[1], r[2]) for r in scored if int(r[2]) < threshold]
        report.check(f"every listed conversation clears the bar of {threshold}",
                     not below,
                     "; ".join(f"{t!r} scores {s}" for t, s in below))
        if scored:
            floor = min(int(r[2]) for r in scored)
            report.check("the stated bar is not above the table's own floor",
                         threshold <= floor,
                         f"bar is {threshold} but the lowest row scores {floor}")

    claimed = re.search(r"\*\*Total conversations with agent content:\*\*\s*(\d+)", text)
    if report.check("SOURCES states a total", claimed is not None, "claim not found"):
        report.check("SOURCES total matches its own table",
                     int(claimed.group(1)) == len(rows),
                     f"claims {claimed.group(1)}, table has {len(rows)}")

    readme = README.read_text(encoding="utf-8")
    archive = re.search(r"archive\s*holds (\d+) agent-bearing conversations", readme)
    if report.check("README states the denominator", archive is not None,
                    "claim not found"):
        report.check("README denominator matches SOURCES",
                     int(archive.group(1)) == len(rows),
                     f"README says {archive.group(1)}, SOURCES lists {len(rows)}")

    # The strongest provenance check: every conversation a page cites must be
    # in the declared denominator. This is what "nothing is invented" means.
    unlisted: dict[str, list[str]] = {}
    for slug, page in pages.items():
        missing = []
        for row in table_rows(section(page, "Sources")):
            if len(row) < 2 or not row[0]:
                continue
            title, date = normalise_title(row[0]), row[1]
            # Page titles are truncated, so a prefix match on the same date is
            # the honest test of "this conversation is in the denominator".
            if not any(d == date and (t == title or t.startswith(title))
                       for d, t in listed):
                missing.append(f"{row[0]!r} ({date})")
        if missing:
            unlisted[slug] = missing
    report.check("every cited conversation is listed in SOURCES", not unlisted,
                 "; ".join(f"{s} cites {m}" for s, m in sorted(unlisted.items())))


def check_derived_figures(report: Report, pages: dict[str, str],
                          rows: list[dict[str, str]]) -> None:
    """The provenance arithmetic: 66 agent-bearing, 44 catalogued, 22 not.

    These read like figures only the author could know, but all three fall out
    of the repository. The 44 is the number of distinct conversations the 40
    pages cite; the 22 is what is left of SOURCES after those; and the merge
    count is the number of pages citing more than one conversation. Only the
    size of the whole archive is outside the data - see ``check_attested``.
    """
    report.group("Derived figures")
    readme = README.read_text(encoding="utf-8")
    sources_rows = [r for r in table_rows(SOURCES.read_text(encoding="utf-8"))
                    if len(r) >= 2]

    cited: list[tuple[str, str]] = []
    owners: dict[tuple[str, str], list[str]] = {}
    for slug, page in sorted(pages.items()):
        page_cites = [(r[1], r[0]) for r in table_rows(section(page, "Sources"))
                      if len(r) >= 2]
        cited += page_cites
        for key in page_cites:
            owners.setdefault(key, []).append(slug)

    distinct = len(set(cited))

    # A conversation describes one system. Two pages citing it would mean a
    # family was split, not merged - and would double-count the catalogued set.
    shared = {k: v for k, v in owners.items() if len(v) > 1}
    report.check("no conversation is cited by two systems", not shared,
                 "; ".join(f"{k[1]!r} cited by {v}" for k, v in sorted(shared.items())))

    catalogued = re.search(r"(\d+) were substantive enough", readme)
    if report.check("README states how many were catalogued",
                    catalogued is not None, "claim not found"):
        report.check("catalogued count equals the conversations the pages cite",
                     int(catalogued.group(1)) == distinct,
                     f"README says {catalogued.group(1)}, pages cite {distinct} distinct")

    uncatalogued = re.search(
        r"\*\*(\d+) conversations with agent content are not catalogued", readme)
    if report.check("README states how many were left out",
                    uncatalogued is not None, "claim not found"):
        remainder = len(sources_rows) - distinct
        report.check("left-out count is SOURCES minus the catalogued",
                     int(uncatalogued.group(1)) == remainder,
                     f"README says {uncatalogued.group(1)}, "
                     f"{len(sources_rows)} - {distinct} = {remainder}")

    # The CSV carries its own count of sources per system; it must agree with
    # the page it describes, and with the catalogued total.
    by_slug = {r["slug"]: r for r in rows}
    for slug, page in sorted(pages.items()):
        row = by_slug.get(slug)
        if row is None or "sources" not in row:
            continue
        actual = len([r for r in table_rows(section(page, "Sources")) if len(r) >= 2])
        report.check(f"{slug}: CSV source count matches its citations",
                     int(row["sources"]) == actual,
                     f"csv={row['sources']} page cites {actual}")

    if rows and "sources" in rows[0]:
        total = sum(int(r["sources"]) for r in rows)
        report.check("CSV source counts sum to the catalogued total",
                     total == distinct, f"csv sums to {total}, pages cite {distinct}")

    merged = sorted(slug for slug, page in pages.items()
                    if len([r for r in table_rows(section(page, "Sources"))
                            if len(r) >= 2]) > 1)
    words = {"one": 1, "Two": 2, "two": 2, "Three": 3, "three": 3}
    claim = re.search(r"(\w+) families were \*\*documented more than once",
                      readme)
    if report.check("README states how many families were merged",
                    claim is not None, "claim not found"):
        expected = words.get(claim.group(1))
        report.check("merged-family count matches the pages",
                     expected == len(merged),
                     f"README says {claim.group(1)!r}, "
                     f"{len(merged)} page(s) cite more than one source: {merged}")
        # The README promises each merged page "says so at the top". Both such
        # pages follow one convention: an italic line in the preamble, before
        # the first section, beginning "Documented ..." - "Documented twice",
        # "Documented across four conversations".
        for slug in merged:
            preamble = pages[slug].split("## Agents")[0]
            disclosed = [
                line for line in preamble.splitlines()
                if line.strip().startswith("*") and line.strip().endswith("*")
                and re.match(r"\*+documented\b", line.strip(), re.IGNORECASE)
            ]
            report.check(f"{slug}: discloses the merge in its preamble",
                         bool(disclosed),
                         "no italic 'Documented ...' line above the first section")



def number_words(top: int = 40) -> dict[int, str]:
    """1 to ``top`` as capitalised English words: 21 is "Twenty-one".

    The README's heading spells its count. This table once stopped at
    "Ten", so the eleventh adoption would have failed here for want of a
    word rather than for a wrong one. It now reaches every count the
    catalogue can hold.
    """
    ones = ("One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve "
            "Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen "
            "Nineteen").split()
    tens = {20: "Twenty", 30: "Thirty", 40: "Forty"}
    words = {}
    for n in range(1, top + 1):
        if n < 20:
            words[n] = ones[n - 1]
        elif n % 10 == 0:
            words[n] = tens[n]
        else:
            words[n] = f"{tens[n - n % 10]}-{ones[n % 10 - 1].lower()}"
    return words

def check_implementations(report: Report, pages: dict[str, str]) -> None:
    """The README's account of which systems run, against the pages.

    This section said four systems and 19 rules enforced while six ran and
    47 were, and the verifier passed, because nothing here read it. A page
    gains an "## Implementation" section when its system is built, so that
    is the fact everything else is checked against.
    """
    report.group("Implementations")
    readme = README.read_text(encoding="utf-8")
    built = sorted(slug for slug, page in pages.items()
                   if section(page, "Implementation"))

    words = number_words()
    heading = re.search(r"^## ([\w-]+) of these run", readme, re.M)
    if report.check("README has a heading for the systems that run",
                    heading is not None, "heading not found"):
        report.check("the heading's count is the number of built pages",
                     words.get(len(built)) == heading.group(1),
                     f"heading says {heading.group(1)!r}, "
                     f"{len(built)} page(s) have an Implementation section")

    linked = set(re.findall(r"agents/([a-z0-9-]+)\.md#implementation", readme))
    report.check("every built system is linked from the README",
                 set(built) <= linked,
                 f"not linked: {sorted(set(built) - linked)}")
    report.check("the README links no implementation that does not exist",
                 linked <= set(built),
                 f"linked but unbuilt: {sorted(linked - set(built))}")

    # The per-system "X of Y rules" column, against each page's own
    # governance list. Y is countable; X is the page's claim and is checked
    # against the words the page uses for it.
    table = re.search(r"\| System \| Designed \|.*?(?=\n\n)", readme, re.S)
    if report.check("README tables the systems that run", table is not None,
                    "table not found"):
        enforced_total = 0
        rows = [r for r in table_rows(table.group(0)) if len(r) >= 5]
        report.check("the table has one row per built system",
                     len(rows) == len(built),
                     f"{len(rows)} row(s) for {len(built)} built system(s)")
        for row in rows:
            slug = re.search(r"agents/([a-z0-9-]+)\.md", row[0])
            claim = re.match(r"(\d+) of (\d+) rules", row[4])
            if slug is None or claim is None or slug.group(1) not in pages:
                report.fail("a row names a system and a rule count",
                            f"unreadable row: {row[0][:40]!r} / {row[4]!r}")
                continue
            enforced, stated = int(claim.group(1)), int(claim.group(2))
            enforced_total += enforced
            listed = rule_count(pages[slug.group(1)])
            report.check(f"{slug.group(1)}: the rule total is the page's own",
                         stated == listed,
                         f"table says {stated}, the page lists {listed}")
            report.check(f"{slug.group(1)}: enforced does not exceed stated",
                         0 <= enforced <= stated,
                         f"{enforced} of {stated}")

        headline = re.search(
            r"\*\*(\d+) governance rules designed, (\d+) enforced in code\.\*\*",
            readme)
        if report.check("README states the catalogue-wide arithmetic",
                        headline is not None, "claim not found"):
            report.check("the enforced figure is the table's own column",
                         int(headline.group(2)) == enforced_total,
                         f"headline says {headline.group(2)}, the table's "
                         f"rows sum to {enforced_total}")
            # The denominator was parsed here and then dropped. 265 is the
            # most-quoted figure in either repository - both READMEs, both
            # CONTRIBUTING files, atlas.systems' docstring, the PyPI
            # description - and nothing compared it with the pages it is a
            # total of. It happened to be right.
            designed_total = sum(rule_count(page) for page in pages.values())
            report.check("the designed figure is the pages' own total",
                         int(headline.group(1)) == designed_total,
                         f"headline says {headline.group(1)}, the 40 pages "
                         f"state {designed_total}")

        check_unmet_claim(report, rows)


def check_unmet_claim(report: Report, rows: list[list[str]]) -> None:
    """How many systems declare an unmet rule, and how many rules that is.

    Added after the Omni Agent Harness page was found saying "six of the
    seven systems built so far declare at least one rule unmet". Six was
    the count of unmet *rules*; the count of systems was three. Nothing
    caught it because the two numbers are both small, both true of
    something, and neither was derived from the table they sit near.

    The table has both: a row reading "6 of 8 rules" is a system with two
    unmet rules, and a row reading "8 of 8 rules" is a clean sweep. So
    both halves of the sentence are recomputable, and a future edit that
    swaps one for the other fails here.
    """
    shortfalls = []
    for row in rows:
        claim = re.match(r"(\d+) of (\d+) rules", row[4])
        if claim is None:
            continue
        enforced, stated = int(claim.group(1)), int(claim.group(2))
        if enforced < stated:
            shortfalls.append(stated - enforced)

    text = re.sub(r"\s+", " ", (AGENTS / "omni-agent-harness.md").read_text(
        encoding="utf-8"))
    sentence = re.search(
        r"([\w-]+) of the ([\w-]+) systems built so far declare at least one "
        r"rule unmet, ([\w-]+) rules between them", text)
    if not report.check("the clean-sweep page says how many systems do not",
                        sentence is not None,
                        "the sentence naming the systems that declare an "
                        "unmet rule is not in its expected form"):
        return
    report.check("that systems count is the table's own",
                 WORDS.get(sentence.group(1).lower()) == len(shortfalls),
                 f"the page says {sentence.group(1)}, "
                 f"{len(shortfalls)} table row(s) fall short")
    report.check("the systems-built count is the table's own",
                 WORDS.get(sentence.group(2).lower()) == len(rows),
                 f"the page says {sentence.group(2)}, the table has "
                 f"{len(rows)} row(s)")
    report.check("that rules count is the table's own",
                 WORDS.get(sentence.group(3).lower()) == sum(shortfalls),
                 f"the page says {sentence.group(3)}, the shortfalls sum "
                 f"to {sum(shortfalls)}")


def check_attested(report: Report) -> None:
    """The one figure that is not in the data: the size of the whole archive.

    242 is a fact about the author's export, not about this repository, so it
    cannot be recomputed here. What can be checked is that it is stated, and
    that it is consistent with the counts that are checkable.
    """
    report.group("Attested figures")
    readme = README.read_text(encoding="utf-8")
    sources_rows = [r for r in table_rows(SOURCES.read_text(encoding="utf-8"))
                    if len(r) >= 2]

    scored = re.search(r"\*\*Score\*\* all (\d+) conversations", readme)
    if report.check("README states the size of the archive scored",
                    scored is not None, "claim not found"):
        total = int(scored.group(1))
        report.check("the archive is at least as large as its agent-bearing subset",
                     total >= len(sources_rows),
                     f"claims {total} scored but SOURCES lists {len(sources_rows)}")

    digested = re.search(r"\*\*Digest\*\* the (\d+) that qualified", readme)
    if report.check("README states how many qualified", digested is not None,
                    "claim not found"):
        report.check("the qualified count equals the SOURCES table",
                     int(digested.group(1)) == len(sources_rows),
                     f"claims {digested.group(1)}, SOURCES lists {len(sources_rows)}")

    method = re.search(r"\*\*Catalogue\*\* (\d+) substantive digests", readme)
    claim = re.search(r"(\d+) were substantive enough", readme)
    if report.check("the method and the summary agree on the catalogued count",
                    method is not None and claim is not None, "claim not found"):
        report.check("method's catalogued count matches the summary's",
                     method.group(1) == claim.group(1),
                     f"method says {method.group(1)}, summary says {claim.group(1)}")


def check_links(report: Report) -> None:
    report.group("Links")
    broken = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        for target in re.findall(r"\]\(([^)#:]+)\)", path.read_text(encoding="utf-8")):
            if target.startswith(("http", "mailto", "#")):
                continue
            if not (path.parent / target).resolve().exists():
                broken.append(f"{path.relative_to(ROOT)} -> {target}")
    report.check("every relative link resolves", not broken, "; ".join(broken))


def check_contributing(report: Report, pages: dict[str, str],
                       rows: list[dict[str, str]]) -> None:
    """CONTRIBUTING.md's figures, read back.

    This repository already checks its README, its pages and its derived
    arithmetic. The contribution path is the one document a newcomer reads
    first and was, until now, the only prose here that nothing verified -
    which is exactly where every other stale figure in this project has
    turned up.
    """
    report.group("Contributing")
    if not CONTRIBUTING.exists():
        report.fail("CONTRIBUTING.md exists", "missing")
        return
    text = CONTRIBUTING.read_text(encoding="utf-8")
    # Matched against the text with its line wrapping flattened. The first
    # run of this group failed on "named agents across 40 agent systems"
    # because the sentence wraps between the third and fourth word, and a
    # claim that moves when a paragraph is rewrapped is not a claim about
    # anything.
    flat = re.sub(r"\s+", " ", text)

    agents = sum(int(row["agents"]) for row in rows)
    rules = sum(rule_count(page) for page in pages.values())
    implemented = [slug for slug, page in pages.items()
                   if re.search(r"^## Implementation\s*$", page, re.M)]
    unimplemented = [slug for slug in pages if slug not in implemented]

    def claims(pattern: str, label: str, expected: int) -> None:
        found = re.search(pattern, flat)
        if found is None:
            report.fail(label, f"no sentence matches {pattern!r} any more. "
                               f"If the wording changed, change this check "
                               f"with it: a pattern that matches nothing "
                               f"passes without checking anything.")
            return
        report.check(label, int(found.group(1)) == expected,
                     f"CONTRIBUTING says {found.group(1)}, the catalogue "
                     f"has {expected}")

    claims(r"holds (\d+) named agents", "agent total matches the CSV", agents)
    claims(r"named agents across (\d+) agent systems",
           "system total matches the CSV", len(rows))
    claims(r"and (\d+) governance rules", "rule total matches the pages",
           rules)
    claims(r"Of the 40 catalogued systems, (\d+) run as governed code",
           "running-system count matches the pages", len(implemented))
    claims(r"of the (\d+) unimplemented systems",
           "unimplemented count matches the pages", len(unimplemented))
    toolless = [slug for slug, page in pages.items()
                if not names_a_tool(page)]
    claims(r"(\d+) of the 40 systems name no tools",
           "the toolless count matches the pages", len(toolless))
    claims(r"and (\d+) of those are unimplemented",
           "the unimplemented toolless count matches the pages",
           len([s for s in toolless if s not in implemented]))
    # No ceiling figure is checked because none is claimed any more. One was:
    # "roughly 236 of the 265", reached by treating a page with no tool list
    # as impossible to implement. Two systems with no tool list are already
    # running, so the premise was false and the figure came out of nothing
    # the pages say. Deriving it from "systems naming no tools" instead gives
    # 139, which the same two counter-examples refute. It is left unstated
    # rather than replaced with a second unfounded number.
    report.check("no unfounded ceiling figure has crept back in",
                 not re.search(r"ceiling for this project is roughly \d+",
                               flat),
                 "a numeric ceiling is claimed again; it needs a derivation "
                 "the pages support")

    report.check("it states the one rule in the pages' own words",
                 "nothing here was invented" in text.lower(),
                 "the provenance footer is not quoted")
    report.check("it says new systems are not accepted",
                 "new systems are not accepted" in text.lower(),
                 "the limit on outside contributions is not stated")
    report.check("it points at the orchestrator",
                 "atlas-orchestrator" in text,
                 "the open end of the work is not named")

    # The README's own Contributing section repeats the running count, so it
    # is a second place that figure can go stale. It is checked here rather
    # than left as prose, which is the whole discipline of this repository.
    readme_flat = re.sub(r"\s+", " ", README.read_text(encoding="utf-8"))
    pointer = re.search(r"\[CONTRIBUTING\.md\]\(CONTRIBUTING\.md\)",
                        readme_flat)
    report.check("the README points readers at CONTRIBUTING.md",
                 pointer is not None,
                 "nothing in the README links to it, so a reader of the "
                 "README will not find it")
    running = re.search(r"(\d+) of the 40 are done", readme_flat)
    if report.check("the README's contributing section states the running "
                    "count", running is not None,
                    "no 'N of the 40 are done' sentence"):
        report.check("that count is the pages' own",
                     int(running.group(1)) == len(implemented),
                     f"README says {running.group(1)}, "
                     f"{len(implemented)} pages have an Implementation "
                     f"section")


def check_prose_is_readable(report: Report) -> None:
    """Whether anybody can read the documents, not only whether they are true.

    Every other group here asks whether the prose is correct. None asked
    whether it could be read, and the orchestrator's README grew a single
    sentence of 694 words - 57 commas, no full stop - because each stage
    appended its clause where the last one had put theirs. Every one of
    the 58 things it stated was true, which is the point: the honesty
    machinery was working and the paragraph was still what a reader met
    and left.

    The bound is measured. Across both repositories' README and
    CONTRIBUTING there were 366 prose sentences; exactly one passed 80
    words and the longest written deliberately was 74. When this fails,
    break the sentence up rather than raising the bound.
    """
    report.group("Prose")
    longest_sentence = 80
    for name in ("README.md", "CONTRIBUTING.md"):
        path = ROOT / name
        if not path.exists():
            continue
        text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"),
                      flags=re.S)
        found: list[str] = []
        for paragraph in text.split("\n\n"):
            one_line = " ".join(paragraph.split())
            if not one_line or one_line.startswith(
                    ("#", "|", "[!", "-", "*", ">", "1.")):
                continue
            found.extend(part for part in
                         re.split(r"(?<=[.!?])\s+(?=[A-Z`\"'(])", one_line)
                         if part.strip())
        # A bound that holds because nothing was found holds vacuously.
        report.check(f"{name}: its prose was actually located",
                     len(found) > 20,
                     f"only {len(found)} sentences found; the extractor is "
                     f"broken, so the length check below means nothing")
        over = [(len(s.split()), s) for s in found
                if len(s.split()) > longest_sentence]
        report.check(f"{name}: no sentence runs past {longest_sentence} words",
                     not over,
                     "; ".join(f"{n} words: {s[:60]}..." for n, s in over))


def check_reported_total(report: Report) -> None:
    """The check count both documents quote, against the real one.

    README.md and CONTRIBUTING.md each print a number of checks, and the
    README's had been 601 for long enough that the real figure was 623 -
    the fifth stale figure found in this project's own prose, and the only
    one in a line a reader is told to copy and run.

    The count includes this check, which is why it runs last and why the
    arithmetic says ``+ 1``. A number that counts itself looks like a trick
    and is not: it is a fixed point, it is exact, and it fails the moment a
    check is added or removed without the two documents following.
    """
    report.group("The total this script reports")

    # The group table, against the groups this run printed rather than
    # against a constant. This is checked here because it is the last
    # group to open, so report.groups is complete only now.
    #
    # The header row is "| Group | What it holds |", so it is dropped by
    # name rather than by position: a table that lost its header would
    # otherwise silently shift every row up by one and still pass.
    contributing = CONTRIBUTING.read_text(encoding="utf-8")
    table = [name.strip() for name in
             re.findall(r"^\| ([A-Z][^|]*?) \| ", contributing, re.M)
             if name.strip() != "Group"]
    report.check("the group table lists every group this run printed",
                 table == report.groups,
                 f"CONTRIBUTING lists {table}; this run printed "
                 f"{report.groups}")

    # And the count written out in words, which lived inside the regex
    # below and so was never read back at all.
    flat_contributing = re.sub(r"\s+", " ", contributing)
    stated = re.search(r"runs \d+ checks in (\w+) groups", flat_contributing)
    report.check("the number of groups it claims is the real one",
                 stated is not None
                 and WORDS.get(stated.group(1).lower()) == len(report.groups),
                 f"CONTRIBUTING says {stated.group(1) if stated else 'nothing'}"
                 f"; this run printed {len(report.groups)} groups")

    # Exactly one check, so that "+ 1" is exact. The first draft of this
    # made four and still said "+ 1", and so reported that the real total
    # was 637 while printing 640 - a check about counting that could not
    # count itself.
    sources = {
        "README.md": (README, r"verify_catalog\.py # (\d+) checks"),
        "CONTRIBUTING.md": (CONTRIBUTING,
                            r"runs (\d+) checks in \w+ groups"),
    }
    expected = report.checks + 1
    problems = []
    for name, (path, pattern) in sources.items():
        if not path.exists():
            continue
        flat = re.sub(r"\s+", " ", path.read_text(encoding="utf-8"))
        found = re.search(pattern, flat)
        if found is None:
            problems.append(f"{name} no longer quotes a check count "
                            f"({pattern!r} matches nothing; if the wording "
                            f"changed, change this pattern with it)")
        elif int(found.group(1)) != expected:
            problems.append(f"{name} says {found.group(1)}")
    report.check("the check count both documents quote is this run's own",
                 not problems,
                 f"this run made {expected}; " + "; ".join(problems))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiet", action="store_true",
                        help="print failures only")
    args = parser.parse_args()

    for required in (CATALOG, SOURCES, README, AGENTS):
        if not required.exists():
            print(f"missing {required.relative_to(ROOT)}", file=sys.stderr)
            return 2

    report = Report(quiet=args.quiet)
    pages = read_pages()
    rows = read_catalog()

    check_pages(report, pages)
    check_catalog(report, pages, rows)
    check_readme(report, rows)
    check_sources(report, pages)
    check_derived_figures(report, pages, rows)
    check_implementations(report, pages)
    check_attested(report)
    check_links(report)
    check_contributing(report, pages, rows)
    check_prose_is_readable(report)
    check_reported_total(report)

    print(f"\n{report.checks} checks, {len(report.failures)} failed")
    if report.failures:
        print("\nfailures:")
        for failure in report.failures:
            print(f"  - {failure}")
        return 1
    print("the catalogue is internally consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
