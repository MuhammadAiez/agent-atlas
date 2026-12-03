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

## Sources

| Conversation | Date |
|---|---|
| Omni Agent Harness | 2026-09-24 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
