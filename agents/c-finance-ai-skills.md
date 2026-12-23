# C++ Finance AI Skills

> A 150-skill taxonomy at the intersection of C++ acceleration and financial engineering, packaged as self-contained, copy-pasteable skill.md blocks for AI agent task flows. Each skill follows a uniform schema (frontmatter with version, category, complexity, dependencies and tags, plus description, context, instructions, suggestions, prompt layout/core/structure/architecture, components, features, skeleton, functions, output_contract, validation and examples) and pairs a concrete C++ engineering task with the AI-automated action that performs it, ranging from modernization and concurrency through numerical pricing, RL-based portfolio and execution agents, testing/fuzzing, and production operations.

| | |
|---|---|
| **Category** | developer-tools |
| **Maturity** | partial |
| **Named agents** | 3 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **C++ modernization agent** | Persona defined in the skill prompt core: refactors a given file to C++20 idioms while preserving semantics, following parse AST -> detect legacy pattern -> apply transformation rule -> rebuild and test -> report. | AST parser, pattern matcher/transformer, build-and-test pipeline, benchmark baseline |
| **ByteAsk** | C++-specialized AI pair-programming agent that builds, tests and debugs C++ changes. | real C++ toolchain (build, test, debug) until compiler passes |
| **Copilot** | C++-specialized AI pair-programming agent used alongside ByteAsk for agentic code changes. | real C++ toolchain (build, test, debug) until compiler passes |

## Architecture

Skill-library pattern: 150 numbered skill.md markdown blocks sharing one uniform agent-task schema (YAML-style frontmatter: version, category, complexity, dependencies, tags; sections: description, context, instructions, suggestions, prompt layout/core/structure/architecture, components, features, skeleton, functions, output_contract, validation, examples). Individual skills describe pipelines, e.g. Parser -> Pattern Matcher -> Transformer -> Rebuild+Test -> Report for modernization and Integration toolkit / RL pipeline / RL executor architectures. Named libraries and tooling referenced: Google Test, Catch2, QuickCheck-style property tests, libFuzzer, TSAN, taskset/CPU pinning, OpenTelemetry, Prometheus/Grafana, std::ranges, std::concepts, std::atomic, hazard pointers.

## Governance

- Refactoring and modernization work must pass a compiler/rebuild gate until the build compiles before changes are accepted.
- Generated pricing and numerical code is gated by unit tests (Google Test/Catch2) with golden-value regression against a baseline.
- Property-based tests enforce numerical invariants such as put-call parity and monotonicity, and market-data parsers are fuzzed with libFuzzer harnesses.
- Changes are benchmarked against a baseline and reported with a performance delta before approval.
- ABI stability must be preserved when the library is externally consumed.
- RL training loops enforce explicit risk constraints (reward = Sharpe - lambda*drawdown) rather than optimizing return alone.
- Execution agents are validated against an acceptance threshold of implementation shortfall below VWAP on backtest.
- Production skills add Prometheus/Grafana latency, throughput and PnL alerting plus OpenTelemetry tracing and correlated log aggregation for runtime oversight.

## Implementation

This system has a runnable implementation:
[`atlas/systems/c_finance_ai_skills.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/c_finance_ai_skills.py)
in atlas-orchestrator, reachable from an install as
`atlas systems c-finance-ai-skills --run`. It runs offline, with no API key,
no dependencies and no C++ compiler installed.

**All eight governance rules above are enforced by a mechanism.** The package
carries its own compiler for a subset of C++20, and runs what it builds in the
WebAssembly sandbox. Its results were checked against `clang++` and `g++`.

The modernization agent rewrites a legacy pricing library from its syntax
tree. ByteAsk and Copilot send drafts, most of them wrong on purpose. Every
change must build, pass its unit tests, match the last version's values, obey
put-call parity and five more laws, keep the exported symbols and be measured,
and only then is anyone asked to approve it. The first draft that would make
the American put faster does not compile, and the second loses early exercise.
A feed parser is fuzzed, which finds a read past the end of the line and then
an overflow. Real libFuzzer finds the same two.

A portfolio policy is trained on Sharpe less a drawdown penalty, and one
trained on return alone is refused. An execution agent is accepted only if its
shortfall is below VWAP's by more than chance. A service is deployed only
after a trial request shows up in its metrics, in a trace and in a log that
names the trace.

The pair programmers' drafts are scripted, and the markets are made up. Eight
skills are written out in the page's `skill.md` schema. The page counts 150
and does not list them, so the other 142 are not built, and neither are the
concurrency skills it mentions.

## Sources

| Conversation | Date |
|---|---|
| C Finance Ai Skills | 2026-09-10 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
