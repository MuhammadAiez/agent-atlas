# Contributing

This repository is a catalogue, not a codebase. It holds 240 named agents
across 40 agent systems and 265 governance rules, transcribed from about two
years of weekly design conversations with DeepSeek. The author prompted,
DeepSeek returned designs, and none of it was ever executed. These pages are
the record of what was designed.

That origin sets the one rule everything else follows from.

## The one rule: nothing here is invented

Every page ends with the same footer, and it is a factual claim:

> _Recovered from the author's DeepSeek chat archive. Fields read "not
> specified" where the source did not state them; nothing here was invented._

A gap in a source is written as "not specified", never filled in with
something plausible. A system that described no control mechanisms says so
under **Governance** rather than acquiring rules that sound right. This is
the whole value of the catalogue: the figure "265 governance rules designed,
71 enforced in code" means nothing if the 265 can grow by writing prose.

## What the verifier enforces, exactly

`python scripts/verify_catalog.py` runs 685 checks in eleven groups, and CI
runs it on every push and pull request. They are, in the order it prints:

| Group | What it holds |
|---|---|
| Pages | Every page has the four required sections, in order; maturity and confidence are known values; no blank cell in an agent table; the provenance footer is present |
| Catalogue | `registry/CATALOG.csv` and the 40 pages agree on every system's slug, category, agent count, maturity and confidence |
| README | The headline totals, the index, and every per-maturity count are the CSV's |
| Sources | Every conversation a page cites is listed in `registry/SOURCES.md`, by name **and** date |
| Derived figures | The provenance arithmetic reconciles: 66 agent-bearing conversations, 44 catalogued, 22 left out |
| Implementations | Pages with an `## Implementation` section agree with what the orchestrator actually enforces |
| Attested figures | The archive-size claims match what `SOURCES.md` can support |
| Links | Every relative link resolves |
| Contributing | This file's own claims: the table below, the provenance rule in the pages' words, the limit on outside contributions, and that it points at the orchestrator |
| Prose | No sentence in this file or the README runs past 80 words, and the extractor that checks it actually found the prose |
| The total this script reports | The check count and the group count both documents quote, and this table, against what the run actually did |

## What the verifier cannot enforce, and why that matters to you

It cannot tell whether a page's prose came from the conversation it cites.

This was tested rather than assumed. A wholly fabricated system page was
written, given the required sections, the provenance footer, a row in the
CSV, and a citation to a real conversation from `SOURCES.md`. The verifier
rejected it with ten failures - but nine of those were README arithmetic,
which it tells you how to fix, and the tenth was the citation, which failed
only because the date was off by a day. Correct the date and the provenance
check passes.

So the guarantee is: a page must cite a conversation that exists in the
declared archive, by name and date, and every count in the repository must
reconcile. Whether the page describes what that conversation said rests on
the person writing it. There is no mechanism that can check it, and
pretending otherwise would be the same kind of dishonesty the catalogue
exists to avoid.

That is why **new systems are not accepted from contributors.** Not because
outside work is unwelcome, but because nobody but the author holds the
archive these pages are recovered from, so nobody else can add to it
truthfully.

## What you can contribute

**Corrections.** If a page misreports what a system was designed to do, that
is the most valuable thing you can send. Say which page, which field, and
what the source actually said. Corrections that remove an invented-looking
detail are welcome even if they shrink a figure.

**Implementations.** This is the open end. Of the 40 catalogued systems, 25
run as governed code in
[atlas-orchestrator](https://github.com/MuhammadAiez/atlas-orchestrator),
which enforces 193 of the 265 designed rules. Picking up a twenty-sixth means
writing code there, not prose here - start from its CONTRIBUTING.md, which
has a scaffold generator and the rule that a governance claim may never be
bigger than its mechanism.

Worth knowing before you choose, and all of it derived from the pages
rather than estimated:

- 3 of the 15 unimplemented systems state no governance rules at all.
  Implementing one adds nothing to the coverage figure, because the figure
  counts rules.
- 20 of the 40 systems name no tools anywhere in their agent table, and 12
  of those are unimplemented. That is not a bar: eight systems that name no
  tools already run - AgentGate and Agent Engineering Concepts at 10 of 10
  rules each, the AI Care Companion and Reddit Remote Skills at 8 of 8, the SPIM Agent Hub at 18 of 20, the Multi-Agent
  Financial Trading System at 6 of 6, the Urdu learning platform at 4 of 4, and AEGIS at 16 of 16. It does mean the
  implementer chooses the
  tool surface, which the source did not state. What may not be invented is
  the governance: the rules are the claim, and they have to survive into
  code as the page words them.

There is no published figure for how much of the 265 is reachable, because
no derivation of one has survived contact with the pages. An earlier
estimate put it near 236 by treating a missing tool list as disqualifying,
and the two systems above are the counter-examples.

**The source manifest.** `README.md` discloses that the 242-conversation
archive total is attested rather than derived, and that a full manifest is
not published. Building one needs the DeepSeek account export, which only
the author has. It is a known gap, written down on purpose.

## Running the checks

```bash
python scripts/verify_catalog.py
```

No dependencies. It exits non-zero and lists every failure with the figure
it expected, so a pull request that changes a count will tell you which
other counts now disagree. Run it before you open one; CI runs the same
command.

## What this repository will not take

A page for a system that is not in the archive. A field filled in because
the blank looked untidy. A governance rule phrased more strongly than the
source phrased it. A figure updated in one place and not the four others
that quote it - the verifier will catch that one, but it is still the
contributor's job.
