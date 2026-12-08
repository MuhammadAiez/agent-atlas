# AEGIS

> Anti-AI-abuse and exam-integrity stack that fuses a bot/CAPTCHA detector, an online-exam proctor, an AI-generated content detector, and a behavioral-biometrics/browser-environment engine under a central orchestrator that outputs a hardened risk score and policy action. Ships with FastAPI/Pydantic service code and a browser JavaScript signal-collection SDK.

| | |
|---|---|
| **Category** | security |
| **Maturity** | specified |
| **Named agents** | 6 |
| **Confidence** | high |

*Documented twice: once as a single-agent trustworthy-AI architecture, later as a multi-detector anti-abuse orchestrator. Both are preserved below.*

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Anti-Bot Challenge Detector** | Detects automated or scripted clients and issues context-aware challenges (soft checkbox/timing through hard visual/audio/logic) using prior user input and assistant output; returns risk score, classification, top evidence, and recommended action. | not specified |
| **Exam Integrity Proctor** | Detects AI assistance, remote helpers, second-device usage, deepfake impersonation, and contract cheating during online exams while protecting student privacy and minimizing unfair flags. | not specified |
| **AI-Generated Content Detector** | Detects text, code, and short answers produced or heavily assisted by large language models in educational and professional assessment contexts, including lightly edited or paraphrased output. | not specified |
| **Behavioral Biometrics Engine** | Continuously determines whether a session is controlled by a real human on a genuine physical device or by an automated agent, remote controller, or virtualized/instrumented environment. | not specified |
| **Central Orchestrator** | Receives scores and evidence from the specialized detectors (bot/CAPTCHA, proctoring, content, biometrics) and produces the final hardened policy decision. | not specified |
| **AEGIS** | Single persistent agent with its own memory, SPIM mind, skills, loops, hooks, semantic graph and harness; executes focused tasks centrally and can also coordinate in decentralized mode. | not specified |

## Architecture

Layered detection pipeline with a central orchestrator: client SDK collects environment/behavior signals, session store tracks sessions and challenges, a weighted risk engine (weighted rules plus optional ML model) scores them, a challenge orchestrator issues progressive context-aware challenges, a policy engine maps risk to action, and an accessibility layer adjusts behavioral weights. Implemented with FastAPI, Pydantic, and a browser JavaScript SDK.

## Governance

- Hook bus consolidates subscriber decisions with priority-weighted deny-wins, so any denial blocks the action.
- Hook bus fails closed by default and records every decision in an audit log.
- Self-improvement runs through a governed skill-evolution pipeline (screen, confirm, mutate, blind-verify, persist) rather than unrestricted self-modification.
- Skill evolution enforces per-cycle budget controls and hash-linked status transitions.
- Failed skill-evolution cycles roll back to the last persisted version.
- Decentralized broker coordination requires authenticated peer messages and advisory locks with TTL expiry and fencing tokens.
- The harness supplies guardrails, safety verification loops, error handling and a dedicated policy module.
- All tunable parameters sit in a central frozen configuration registry with AEGIS_<SECTION>_<KEY> environment overrides.
- Client signals are never trusted alone; all signals are validated server-side.
- Challenge types and nonces are rotated to prevent replay and pattern learning.
- Rate limiting is applied by IP, session, and fingerprint.
- Only minimum necessary data is collected: anonymized session IDs, timestamps, and aggregated behavioral features rather than raw biometric templates.
- Evidence is logged for auditing, while sensitive raw biometrics are not stored longer than necessary.
- Exact weights, thresholds, and model details are kept private.
- A policy engine maps the risk score to a defined action.
- False positives are monitored, especially for VPN, privacy browsers, and assistive technology.

## Implementation

This system has a runnable implementation:
[`atlas/systems/aegis.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/aegis.py)
in atlas-orchestrator, reachable from an install as
`atlas systems aegis --run`. It runs offline, with no API key and no
dependencies.

**All sixteen governance rules above are enforced by a mechanism, and five
of them could not have failed.** A rule such as "only minimum necessary
data is collected", "exact weights are kept private" or "false positives
are monitored" is kept perfectly by a program that does nothing at all:
there is no raw biometric in an empty file and no weight to disclose. A
test that observes the absence passes against nothing, and mutation
testing cannot help, because there is no mechanism to mutate.

The implementation therefore builds those five as refusals rather than as
absences. It offers itself a raw biometric template and is turned away; it
asks its own risk engine for the weights and is refused; it submits a
client signal the server never observed and watches it dropped rather than
trusted; it presents a session from one of the three named cohorts and
watches a denial become a step-up. Each of the five is proved by an
attempt that fails, which is the only evidence that distinguishes a system
that refuses from a system that does nothing.

Two things the page describes are not implemented, and are recorded as
such rather than counted: the trained detector models themselves - the
behavioural biometrics, AI-generated-content and anti-bot scoring run as
weighted signals over aggregates, not as models - and peer discovery,
since the broker authenticates and fences the peers it is given and
nothing finds them.

The split of the sixteen rules into eight for the persistent agent and
eight for the anti-abuse service is the implementation's reading of this
page's "documented twice" note, not something the page asserts rule by
rule.

## Sources

| Conversation | Date |
|---|---|
| Aegis Agent Design | 2026-09-29 |
| Aegis Y | 2026-10-06 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
