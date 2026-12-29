# Omni Agent Harness

> A single-file Python agent built around a fixed nine-stage harness (perceive, recall, plan, govern, act, verify, benchmark, learn, respond), with four-tier SQLite-backed memory (working, episodic, semantic, procedural), a Governor policy gate that risk-classifies, approves and audits every tool call, self-benchmarking plus lesson/procedure self-evolution, and an optional OpenAI-compatible LLM with a fully offline deterministic fallback. The archive also carries prompts for auditing the system, writing a structure/capability article, consolidating the build into a GitHub-ready repository, and generating a copyable master prompt and dashboard engine.

| | |
|---|---|
| **Category** | orchestration |
| **Maturity** | specified |
| **Named agents** | 1 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **OMNI-AGENT** | Self-contained, memory-native, self-governing task and chat agent that runs the harness loop and executes work against the computer and terminal | shell command execution; file read and write; network access via urllib; SQLite memory store |

## Architecture

Single-file Python 'harness' pipeline (perceive → recall → plan → govern → act → verify → benchmark → learn → respond) with a SQLite four-tier memory store, a Governor policy gate (risk ceiling, path containment, shell denylist, approval, audit), and an optional OpenAI-compatible LLM planner/judge with deterministic offline core; Python standard library only (sqlite3, subprocess, urllib, dataclasses, threading).

## Governance

- Every tool call passes a Governor policy gate that classifies risk and can require approval before execution.
- An audit table records each tool invocation with risk, allow/deny decision, reason and clipped arguments.
- Path containment confines operations to the workspace and denies access outside it unless explicitly permitted.
- Capability switches independently disable write, shell and network access.
- A shell denylist blocks destructive patterns such as rm -rf /, mkfs, dd to devices, fork bombs, shutdown, reboot and format.
- Hard limits cap shell runtime (30s), output size (20,000 chars), steps per command (12) and the maximum allowed risk level.
- A verify stage checks postconditions with regex plus an optional LLM judge before results are accepted or output.
- Denials are rate-limited and retained in a bounded denial queue, and failures become bounded lessons and policy tuning.

## Implementation

This system has a runnable implementation:
[`atlas/systems/omni_agent_harness.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/omni_agent_harness.py)
in atlas-orchestrator, reachable from an install as
`atlas systems omni-agent-harness --run`. It runs offline, with no API key
and no dependencies.

**All eight of the governance rules above are enforced by a mechanism, and
that is the most suspicious result in the set.** Five of the twenty-three
systems built so far declare at least one rule unmet, eleven rules between
them. This page sweeps because its
rules describe the things `atlas` already does - a policy gate, a risk
ceiling, path containment, capability switches, an audit trail, bounded
retention - and the reason it does them is that this catalogue is where they
came from. A clean sweep could therefore mean nothing at all: eight rules
answered by the existence of eight library features.

Two things were done about that before the number was published.

The library turned out not to cover two of the eight. `Governor.review` is
the gate every tool call passes, and it records the actor, the action, the
risk, the decision and the reason - not the arguments. Rule 2 asks for
"clipped arguments", so a `Governor` subclass was written to add them under
the same correlation id as the decision row. Nothing in the library caps the
size of a tool's output or the number of steps one command may expand into
either, so two of rule 6's four limits were built as well. The other two of
rule 6 - the 30-second shell bound and the maximum risk level - are the
per-command subprocess timeout and `Policy.risk_ceiling`.

Then every mechanism was broken, one at a time, to see whether the run
noticed: the clipping governor swapped back for the plain one, the
containment flag switched off, each capability switch disabled, a denylist
pattern deleted, the output and step bounds raised, the subprocess timeout
dropped, the judge made to approve everything, the denial queue unbounded,
the rate limiter made to never suppress, the policy tuner made to report a
tightening it did not apply. Twelve changes, twelve failed runs.

Three of those twelve passed on the first attempt, which is the finding
worth recording. Two were a defect in the run's own outcomes: the output
bound was tested by generating "the bound plus five thousand characters" and
the step bound by building "the bound plus one step", so raising either
constant raised its own test with it and the assertion held at every value.
A check that moves with the thing it checks cannot fail. Both now use
written-out sizes and read the bound back off the object that applied it.
The third was not a defect: switching the policy's workspace to `None` left
containment working, because the runtime refuses to accept a policy with no
containment root and binds its own - it will not fail open. The real
weakening is the documented opt-out, and the run fails on that.

It expresses the architecture above, not the original stack. The design is a
single file carrying its own `sqlite3` schema; the four memory tiers here are
`atlas.MemoryStore`'s, with the same working, episodic, semantic and
procedural split. Five further substitutions are named rather than glossed.
The optional LLM judge's seat is filled by a deterministic offline judge,
which is the design's own stated fallback - no network call is made, and a
run that reported a model's judgement without calling a model would be the
overclaim this catalogue exists to avoid. The 200-character clip on audited
arguments, the 256-entry denial queue, the three-denials-per-two-seconds rate
limit and the 64-lesson bound are all widths the design requires without
giving. Three of the seven denylist patterns are matched in command position
rather than as bare words, because `\bformat\b` denies `git log --format=%H`
and `\breboot\b` denies a commit message that mentions one. And the policy
tuner can only ever tighten: the design says "policy tuning" without giving a
direction, and tuning that could widen a gate on the strength of a failure is
not a mechanism worth shipping. That last one is stricter than the design.

Two things are not built. The archive's four auxiliary prompts - audit the
system, write a structure and capability article, consolidate the build into
a GitHub-ready repository, generate a master prompt and dashboard engine -
produce documents rather than mechanisms. And the benchmark stage records
this run's timings into the procedural tier without comparing them against
an earlier run, so the design's self-evolution loop closes only within a
single run.

Adopting it found one defect in the library, as each of the previous three
adoptions did. `AuditSink.for_correlation` selected nine columns from its
JSONL fallback and eight from SQLite, leaving out the correlation id in the
branch that the runtime always takes - so the key was present exactly when
nobody was reading it, and code written against the sibling method broke on
the real one. Found by writing a system that reads the audit trail back
rather than only writing to it.

It also found the limit of a single-platform test run. The shell runner was
written against `/bin/sh` and the two bound probes used `sleep 5` and
`python3`, all three of which exist on the machine the work was done on and
none of which exist on Windows. Every Linux job passed and every Windows job
raised `WinError 2` before reaching a single assertion. The runner now asks
the platform for its shell - `/bin/sh` where there is one, `%COMSPEC%` and
`/c` on Windows - and the two probes spawn the running interpreter directly,
with no shell and so no per-platform quoting, through the same bounded spawn
the shell path uses. The lesson is narrower than "test on more platforms":
a mechanism that passes because of something true of one machine is
indistinguishable, from that machine, from a mechanism that holds. Only a
second platform tells them apart, and the eight-job matrix was the only
thing in this stage that did.

## Sources

| Conversation | Date |
|---|---|
| Omni Agent Harness | 2026-09-24 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
