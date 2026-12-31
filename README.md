# Agent Atlas

[![verify](https://github.com/MuhammadAiez/agent-atlas/actions/workflows/verify.yml/badge.svg)](https://github.com/MuhammadAiez/agent-atlas/actions/workflows/verify.yml)
[![license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**240 named agents across 40 agent systems, recovered from two years of design work.**

A library, not a framework: one page per system, each listing its agents, its
architecture, and the control mechanisms it actually specified.

---

## Demo

![agent-atlas demo: a terminal walkthrough of a real run](demo/demo.gif)

Video version: [demo/demo.mp4](demo/demo.mp4)

## What this is

Between 2025 and 2026 I designed agent systems in conversation with DeepSeek -
hierarchies, meshes, single-file harnesses, trading swarms, exam-integrity
detectors, personal butlers, and a few that never left the whiteboard. This
repository is the library of them.

Every page is transcribed from the source material:

- **Agents** are listed only where the conversation named them.
- **Tools** are listed only where the conversation specified them, otherwise `not specified`.
- **Governance** lists only mechanisms that were actually described.
- **Nothing is invented.** Where the record is thin, the page says so.

## Reading order

| If you want | Read |
|---|---|
| The patterns that repeat across all 40 systems | [framework/ARCHITECTURE.md](framework/ARCHITECTURE.md) |
| How these systems control themselves | [governance/POLICY.md](governance/POLICY.md) |
| A specific system | the index below |
| Every conversation this was built from | [registry/SOURCES.md](registry/SOURCES.md) |
| Machine-readable data | [registry/CATALOG.csv](registry/CATALOG.csv) |
| The systems that actually run | [Hub of Agents](agents/hub-of-agents-data-integrity-layer.md#implementation), [FDE Reflex Arc](agents/fde-reflex-arc-infrastructure.md#implementation), [Urdu Language Algorithms](agents/urdu-language-algorithms-multi-agent-platform.md#implementation), [Urdu Learning](agents/urdu-learning-multi-agent-platform.md#implementation), [AURGUS Control Plane](agents/aurgus-control-plane.md#implementation), [SPIM Agent Hub](agents/spim-agent-hub.md#implementation), [Omni Agent Harness](agents/omni-agent-harness.md#implementation), [AEGIS](agents/aegis.md#implementation), [Financial System Stack AGI](agents/financial-system-stack-agi.md#implementation), [Real-Time Agent Source Allocation Pipeline](agents/real-time-agent-source-allocation-pipeline.md#implementation), [Dockerized RAG Records Agent](agents/dockerized-rag-records-agent.md#implementation), [Sovereign Agent](agents/sovereign-agent.md#implementation), [Nexus Play Entertainment Graph](agents/nexus-play-entertainment-graph.md#implementation), [Digital Housing Enterprise](agents/digital-housing-enterprise-agent-system.md#implementation), [Scalable Economy AI Agent](agents/scalable-economy-ai-agent.md#implementation), [C++ Finance AI Skills](agents/c-finance-ai-skills.md#implementation), [Nexus Personal Automation](agents/nexus-personal-automation-system.md#implementation), [AgentGate](agents/agentgate.md#implementation), [Agent Engineering Concepts](agents/agent-engineering-concepts.md#implementation), [Project Nexus](agents/project-nexus.md#implementation), [AI Care Companion](agents/ai-care-companion.md#implementation), [Personal Memory Exocortex](agents/personal-memory-exocortex-protocol.md#implementation), [Reddit Remote Skills](agents/reddit-remote-skills.md#implementation), [Phone Orchestra](agents/phone-orchestra-under-laptop-command.md#implementation), [Multi-Agent Financial Trading](agents/multi-agent-financial-trading-system.md#implementation) |

## The systems

### Orchestration and harnesses

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [SPIM Agent Hub](agents/spim-agent-hub.md) | 23 | specified | 2026-07-19 |
| [Digital Housing Enterprise Agent System](agents/digital-housing-enterprise-agent-system.md) | 20 | specified | 2026-05-06 |
| [Hub of Agents Data Integrity Layer](agents/hub-of-agents-data-integrity-layer.md) | 6 | specified | 2026-05-31 |
| [AION End-to-End AI System](agents/aion-end-to-end-ai-system.md) | 5 | partial | 2026-08-26 |
| [Financial System Stack AGI](agents/financial-system-stack-agi.md) | 5 | specified | 2026-09-15 |
| [WHO-AI Orchestrator](agents/who-ai-orchestrator.md) | 5 | partial | 2026-09-15 |
| [Agent Signal Machine](agents/agent-signal-machine.md) | 3 | specified | 2026-05-31 |
| [Phone Orchestra Under Laptop Command](agents/phone-orchestra-under-laptop-command.md) | 3 | partial | 2026-05-03 |
| [Omni Agent Harness](agents/omni-agent-harness.md) | 1 | specified | 2026-09-24 |
| [Sovereign Agent](agents/sovereign-agent.md) | 1 | specified | 2026-10-03 |

### Security and trust

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [AEGIS](agents/aegis.md) | 6 | specified | 2026-09-29 |
| [AgentGate](agents/agentgate.md) | 0 | specified | 2026-11-08 |

### Trading and markets

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [Multi-Agent Financial Trading System](agents/multi-agent-financial-trading-system.md) | 4 | specified | 2026-05-07 |
| [Bakra Eid EidCoin agent system](agents/bakra-eid-eidcoin-agent-system.md) | 2 | partial | 2026-05-17 |

### Commerce and operations

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [AgentCommerce](agents/agentcommerce.md) | 35 | specified | 2026-05-13 |
| [Books to Board](agents/books-to-board.md) | 7 | specified | 2026-11-03 |

### Education and language

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [Urdu Learning Multi-Agent Platform](agents/urdu-learning-multi-agent-platform.md) | 11 | specified | 2026-04-30 |
| [Urdu Language Algorithms Multi-Agent Platform](agents/urdu-language-algorithms-multi-agent-platform.md) | 9 | specified | 2026-05-25 |

### Content and media

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [YouTube Automation Agent System](agents/youtube-automation-agent-system.md) | 5 | specified | 2026-05-16 |
| [Nexus Play Entertainment Graph](agents/nexus-play-entertainment-graph.md) | 4 | partial | 2026-09-19 |
| [Reddit Remote Skills](agents/reddit-remote-skills.md) | 1 | partial | 2026-09-09 |

### Personal automation

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [AI Care Companion](agents/ai-care-companion.md) | 5 | partial | 2026-10-04 |
| [Personal Memory Exocortex Protocol](agents/personal-memory-exocortex-protocol.md) | 5 | concept | 2026-06-01 |
| [Nexus Personal Automation System](agents/nexus-personal-automation-system.md) | 1 | partial | 2026-08-10 |

### Infrastructure and deployment

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [AURGUS Control Plane](agents/aurgus-control-plane.md) | 12 | specified | 2026-11-06 |
| [FDE Reflex Arc Infrastructure](agents/fde-reflex-arc-infrastructure.md) | 5 | specified | 2026-09-22 |
| [Real-Time Agent Source Allocation Pipeline](agents/real-time-agent-source-allocation-pipeline.md) | 5 | specified | 2026-06-09 |

### Research and architecture

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [AGI Architecture for Biological Instrument Departments](agents/agi-architecture-for-biological-instrument-departments.md) | 11 | partial | 2026-06-12 |
| [Dockerized RAG Records Agent](agents/dockerized-rag-records-agent.md) | 2 | specified | 2026-09-22 |
| [Number of Running Agents](agents/number-of-running-agents.md) | 1 | concept | 2026-06-09 |

### Developer tooling

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [Sovereign Kernel Skills Agent](agents/sovereign-kernel-skills-agent.md) | 6 | partial | 2026-09-20 |
| [Build Dev Platform](agents/build-dev-platform.md) | 5 | concept | 2026-08-28 |
| [CLI Hub for Agents](agents/cli-hub-for-agents.md) | 5 | specified | 2026-06-01 |
| [Scalable Economy AI Agent](agents/scalable-economy-ai-agent.md) | 4 | specified | 2026-07-25 |
| [C++ Finance AI Skills](agents/c-finance-ai-skills.md) | 3 | partial | 2026-09-10 |
| [Agent Engineering Concepts](agents/agent-engineering-concepts.md) | 1 | partial | 2026-08-02 |
| [CreativeKey Key Management System](agents/creativekey-key-management-system.md) | 1 | specified | 2026-06-01 |
| [Supreme Agent Forge](agents/supreme-agent-forge.md) | 1 | concept | 2026-09-24 |

### Command surfaces

| System | Agents | Maturity | First seen |
|---|---:|---|---|
| [Project Nexus](agents/project-nexus.md) | 8 | concept | 2026-08-02 |
| [AURORA-X1 Command OS](agents/aurora-x1-command-os.md) | 3 | specified | 2026-07-20 |

## What repeats

Counting the 40 pages:

- **16 of 40** describe explicit layers or supervisors, and
  **23** name an orchestrator role. **6** use a
  mesh or swarm instead of a hierarchy.
- **11 of 40** move work over a message bus (Redis, NATS, or pub/sub).
- **7 of 40** put a policy gate or governor in the path of actions.
- **13 of 40** specify an approval or human-review step.
- **20 of 40** require audit logging.
- **16 of 40** define some memory model.
- **2 of 40** add self-healing loops; **7** add self-improvement.

Maturity, as judged from the evidence in each conversation:

| Level | Meaning | Systems |
|---|---|---:|
| specified | Architecture plus real code or config | 23 |
| partial | Described with some code | 12 |
| concept | Mostly narrative | 5 |

## Why one page per system

An agent has no meaning outside the system that runs it -  its tools, its budget,
and its supervisor are what make it real. Splitting into 240 agent files would
have produced 240 pages that each say `tools: not specified`. Grouping by system
keeps every role in the context where it was actually defined.

Two families were **documented more than once** under different names. Those are
merged, and each merged page says so at the top rather than hiding the seam.

## What is not here

- **No prompts.** This is a catalogue of systems and roles, not a prompt dump.
- **No implementation code.** The code blocks from the source conversations live
  there, not here. The only script in this repo is the one that checks it
  ([scripts/verify_catalog.py](scripts/verify_catalog.py)). One system has since
  been *reimplemented* elsewhere - see below - but nothing in this repository
  runs.
- **22 conversations with agent content are not catalogued in depth.** The archive
  holds 66 agent-bearing conversations; 44 were substantive enough to catalogue
  precisely. All 66 are listed in [registry/SOURCES.md](registry/SOURCES.md) so the
  denominator is visible.

## Twenty-five of these run

A catalogue of designs invites one question: did any of it work? Nothing here
was ever executed - the conversations produced code that was never run, and
this repository holds no implementation.

Twenty-five systems have now been built, and all twenty-five run on
[atlas-orchestrator](https://github.com/MuhammadAiez/atlas-orchestrator)
offline, with no API key and no dependencies:

| System | Designed | Named here | Agents running | Governance enforced |
|---|---|---|---|---|
| [Hub of Agents Data Integrity Layer](agents/hub-of-agents-data-integrity-layer.md#implementation) | 2026-05-31 | 6 | 6 | 5 of 5 rules |
| [Urdu Learning Multi-Agent Platform](agents/urdu-learning-multi-agent-platform.md#implementation) | 2026-04-30 | 11 | 11 | 4 of 4 rules |
| [Urdu Language Algorithms Multi-Agent Platform](agents/urdu-language-algorithms-multi-agent-platform.md#implementation) | 2026-05-25 | 9 | 48 | 4 of 4 rules |
| [FDE Reflex Arc Infrastructure](agents/fde-reflex-arc-infrastructure.md#implementation) | 2026-09-22 | 5 | 5 | 6 of 8 rules |
| [AURGUS Control Plane](agents/aurgus-control-plane.md#implementation) | 2026-11-06 | 8 | 8 | 10 of 12 rules |
| [SPIM Agent Hub](agents/spim-agent-hub.md#implementation) | 2026-07-19 | 23 | 10 | 18 of 20 rules |
| [Omni Agent Harness](agents/omni-agent-harness.md#implementation) | 2026-09-24 | 1 | 1 | 8 of 8 rules |
| [AEGIS](agents/aegis.md#implementation) | 2026-09-29 | 6 | 6 | 16 of 16 rules |
| [Financial System Stack AGI](agents/financial-system-stack-agi.md#implementation) | 2026-09-15 | 5 | 5 | 9 of 13 rules |
| [Real-Time Agent Source Allocation Pipeline](agents/real-time-agent-source-allocation-pipeline.md#implementation) | 2026-06-09 | 5 | 5 | 8 of 8 rules |
| [Dockerized RAG Records Agent](agents/dockerized-rag-records-agent.md#implementation) | 2026-09-22 | 2 | 2 | 5 of 5 rules |
| [Sovereign Agent](agents/sovereign-agent.md#implementation) | 2026-10-03 | 1 | 1 | 7 of 7 rules |
| [Nexus Play Entertainment Graph](agents/nexus-play-entertainment-graph.md#implementation) | 2026-09-19 | 4 | 4 | 8 of 8 rules |
| [Digital Housing Enterprise Agent System](agents/digital-housing-enterprise-agent-system.md#implementation) | 2026-05-06 | 20 | 20 | 6 of 6 rules |
| [Scalable Economy AI Agent](agents/scalable-economy-ai-agent.md#implementation) | 2026-07-25 | 4 | 4 | 4 of 4 rules |
| [C++ Finance AI Skills](agents/c-finance-ai-skills.md#implementation) | 2026-09-10 | 3 | 3 | 8 of 8 rules |
| [Nexus Personal Automation System](agents/nexus-personal-automation-system.md#implementation) | 2026-08-10 | 1 | 1 | 8 of 8 rules |
| [AgentGate](agents/agentgate.md#implementation) | 2026-11-08 | 0 | 0 | 10 of 10 rules |
| [Agent Engineering Concepts](agents/agent-engineering-concepts.md#implementation) | 2026-08-02 | 1 | 1 | 10 of 10 rules |
| [Project Nexus](agents/project-nexus.md#implementation) | 2026-08-02 | 8 | 5 | 6 of 7 rules |
| [AI Care Companion](agents/ai-care-companion.md#implementation) | 2026-10-04 | 5 | 5 | 8 of 8 rules |
| [Personal Memory Exocortex Protocol](agents/personal-memory-exocortex-protocol.md#implementation) | 2026-06-01 | 5 | 5 | 6 of 6 rules |
| [Reddit Remote Skills](agents/reddit-remote-skills.md#implementation) | 2026-09-09 | 1 | 1 | 8 of 8 rules |
| [Phone Orchestra Under Laptop Command](agents/phone-orchestra-under-laptop-command.md#implementation) | 2026-05-03 | 3 | 12 | 5 of 5 rules |
| [Multi-Agent Financial Trading System](agents/multi-agent-financial-trading-system.md#implementation) | 2026-05-07 | 4 | 4 | 6 of 6 rules |

AgentGate has no agents in either column: its page describes a tool, for
whoever runs agents. Four of the "named here" and "agents running" counts differ, and each
difference is one of the catalogue's conventions showing through rather than
a shortfall. The Urdu Algorithms page has nine agent rows, one of which
reads `worker_01 - worker_40` and stands for forty agents, so nine named
rows become forty-eight running. The Urdu Learning page names eleven agents
and states a total of 47-52; the implementation runs the eleven and leaves
the rest absent, because they are never named. The SPIM page names 23
agents for what four conversations described as ten roles - `SelfImprover`,
`Self-Improver` and `Self-Improvement Agent` are one role under three names
- so 23 named rows become ten running, and the page says which name
collapses into which role. The Project Nexus page tells the same work twice in
the same way, and its eight names become five.

```bash
pip install atlas-governed
atlas systems                 # which run, and how much of their governance holds
```

The Hub and the Reflex Arc were chosen on evidence rather than preference:
of the pages whose named tools have standard-library equivalents, those two
had the most agents whose tools the source conversation actually named.

The two Urdu platforms were chosen for a different reason. They are **the
same system designed twice**, 25 days apart, and comparing them says
something the pages alone do not. The April design describes self-healing;
the May one specifies it, down to three retries with exponential backoff and
a fallback. Confidence rose from medium to high in between. Both converged on
the hierarchy and the message bus that the orchestrator was later built
around, independently of it.

What makes all six worth running is that each implementation's governance
claims are **measured, not asserted**. The Reflex Arc's central rule is that
a Spoke must keep working when the Hub goes dark; the implementation stops
the Hub's socket and runs the Spoke again. The Urdu algorithms platform
routes error analysis to an LLM mind over a real socket, then closes it, and
asserts that the resulting plan is labelled a local default rather than
attributed to a model that never answered. And where a rule is *not* kept -
GitOps reconciliation, image signing - the runtime says so, rule by rule,
instead of omitting it.

Two things these implementations refuse to do are worth naming. Machine
translation is **refused rather than stubbed**: no model ships with the
package, so `translate` raises instead of returning plausible Urdu. And the
forty-odd unnamed workers are simply absent, because inventing names to
reach a headline figure would break this catalogue's one rule.

And where a rule is only half kept, the half is what counts. The SPIM hub's
rule 7 asks for a per-agent retry bound *and* a per-agent timeout; the retry
bound is carried by every worker and the timeout is applied to nothing, so
the rule is reported unmet rather than ticked off. That one was found by
writing a test, not by running the program: the run had been comparing two
constants with themselves, which would have passed with both of them wired
to nobody.

Across the whole catalogue that arithmetic is deliberately visible, and it has
passed half: **265 governance rules designed, 193 enforced in code.** The library
reports those two numbers side by side.

"Enforced in code" is now a checkable statement rather than a description.
For five of the library's stages it was not: a rule counted as enforced once
somebody wrote a sentence about the mechanism, and the firmest test anywhere
was that the sentence ran past twenty characters. A deliberately fraudulent
system — tools returning `refused: True` as a dictionary value, mechanisms
citing functions that had never existed — raised the figure and broke only
arithmetic and word-count tests, none of them about the governance being
fictional. Each enforced rule now names the callables it rests on, and the
library resolves every name against the package and asserts it was entered
while that system ran. The figure did not move when the check changed, which
is the point: it was true by luck and is now true by construction.

## Method

1. **Score** all 242 conversations in the archive for agent vocabulary.
2. **Digest** the 66 that qualified into compact files holding architecture, roles,
   code blocks, and control mechanisms.
3. **Catalogue** 44 substantive digests with independent readers, each bound to a
   strict schema and instructed to extract only what is explicit.
4. **Merge** duplicate families, **filter** personas that were not agents in the
   system, and **render** one page per system.

## Verifying the figures

Every number on this page is derived, not typed, and a script checks that it
still is:

```bash
python scripts/verify_catalog.py          # 685 checks
python scripts/verify_catalog.py --quiet  # failures only
```

It asserts what this repository claims about itself:

| Claim | Check |
|---|---|
| 240 agents across 40 systems | the headline, the index, and the CSV all sum the same |
| Each page's count is real | declared count = rows in its agent table = CSV row |
| The maturity split | the summary table is recounted from the CSV |
| Every system is reachable | one index row per page, every link resolves |
| 66 agent-bearing conversations | SOURCES' stated total matches its own table |
| The inclusion bar | every listed conversation scores at or above the stated bar of 15 |
| **44 catalogued** | recomputed as the distinct conversations the 40 pages cite |
| **22 not catalogued** | recomputed as 66 minus those 44 |
| Two families were merged | recounted as the pages citing more than one conversation, each of which must disclose it |
| One system per conversation | no conversation is cited by two pages |
| **Nothing is invented** | every conversation a page cites is in SOURCES, matched on date |

The last one is load-bearing: a page cannot cite a conversation outside the
declared archive. It runs in CI on every pull request, so the figures and the
pages cannot drift apart silently.

**One figure is attested, not derived.** The archive held 242 conversations
before scoring - a fact about the source export, not about anything in this
repository, so no script here can recompute it. What is checked is that it is
stated and consistent with what *is* countable: the archive cannot be smaller
than the 66 agent-bearing conversations drawn from it, and the method's counts
must match the summary's.

[registry/SOURCES.md](registry/SOURCES.md) also states the bar those 66 had to
clear - 15 or more agent mentions - and the checker enforces it, so the source
set cannot quietly widen to take in thinner material. That constrains the
selection in one direction only. It cannot prove the reverse, because a
conversation above the bar was still excluded on reading if it described no
system; making the 66 fully reproducible would take a manifest of all 242 rows,
which is not published here. Every other number on this page is recomputed from
the data.

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) says what this repository will and will
not take, and why. The short version: new systems are not accepted, because
nobody but the author holds the archive these pages are recovered from, so
nobody else can add to it truthfully. Corrections to a page that misreports
its source are the most useful thing you can send. The open end of the work
is implementing a catalogued system as governed code in
[atlas-orchestrator](https://github.com/MuhammadAiez/atlas-orchestrator) -
25 of the 40 are done.

It also records what the verifier here can and cannot establish. It cannot
tell whether a page's prose came from the conversation it cites; that was
tested with a fabricated page rather than assumed, and the limit is written
down instead of glossed over.

## Provenance

Recovered from the author's own DeepSeek account export. Personal account data was
stripped during recovery; no email, phone, or account identifiers appear in this
repository.

## License

MIT.
