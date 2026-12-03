# WHO-AI Orchestrator

> A single-file HTML/CSS/JS frontend for the WHO-AI Orchestrator platform — a classical, institutional-looking dashboard for autonomous multi-domain intelligence. It presents a global status chip, a real-time dashboard, domain workspaces (medical, finance, accounting, ...), a RE-Platform module, monitoring, governance and a knowledge base, plus a live agent activity side panel and a status bar showing active agents (128), API latency, a C++ kernel gauge and a self-evaluation score. Agent behaviour is driven by static JavaScript data arrays rather than a real backend.

| | |
|---|---|
| **Category** | orchestration |
| **Maturity** | partial |
| **Named agents** | 5 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Scout** | Reconnaissance & Surface Mapping | not specified |
| **Disassembler** | Instruction Stream Recovery | not specified |
| **Decompiler** | C / C++ Reconstruction | not specified |
| **Profiler** | Hardware Counter Sampling | not specified |
| **Bottleneck** | Causal Stall Attribution | not specified |

## Architecture

Vanilla single-file HTML/CSS/JS dashboard (no JS framework or libraries named beyond Google Fonts) implementing a multi-domain agent-orchestrator UI: domain workspaces, agent cards, a live agent activity panel, RE-Platform module and governance views, with static DOMAINS and RE_AGENTS data arrays in JavaScript.

## Governance

- Per-domain human-in-the-loop (HITL) review counts are tracked and surfaced in the domain workspace data.
- A dedicated governance section is present in the dashboard navigation.

## Sources

| Conversation | Date |
|---|---|
| Who Ai Orchestrator Gui | 2026-09-15 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
