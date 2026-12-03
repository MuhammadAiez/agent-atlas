# AURORA-X1 Command OS

> A single-file, interactive 'Spaceship Command Center' web app presented as an in-browser OS, with a 3D scene, live ship telemetry panels, an AI Core agent hub for chatting with three ship agents, and a floating AI Copilot orb. Built as a demo aimed at CTOs, investors and AI engineers to showcase MCP plus AI agents.

| | |
|---|---|
| **Category** | other |
| **Maturity** | specified |
| **Named agents** | 3 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **AuditAgent** | Systems audit persona in the AI Core Agent Hub; reports ship status, power distribution, shield integrity, life support and comms health. | not specified |
| **NavAgent** | Navigation persona in the AI Core Agent Hub; reports course plots, position and drift, and delta-v budget. | not specified |
| **EngineAgent** | Engine persona in the AI Core Agent Hub; reports engine core stability. | not specified |

## Architecture

Single-file HTML/CSS/JavaScript WebGL app (inline PWA manifest, .glb 3D model, view-timeline/anchor-positioning/@scope/container CSS) with a hand-written 'Zustand-lite' state store; the Agent Hub is driven by per-agent canned response arrays and a chat UI rather than a real model backend.

## Governance

_No control mechanisms were described in the source._

## Sources

| Conversation | Date |
|---|---|
| Aurora X1 Command Os V3 0 | 2026-07-20 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
