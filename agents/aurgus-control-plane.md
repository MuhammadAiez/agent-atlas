# AURGUS Control Plane

> A governed agent control plane for self-evolving skills: skills are generated from traces, sandboxed-evaluated, gated by policy and human review, promoted with evidence, then canaried and rolled back on regression. Architecture spans a frozen L0 core through runtime sandboxes, self-reverse-engineering (MIRROR), probabilistic foresight (ORACLE), a harness loop, a control-plane server (NEXUS), an ecosystem layer, and CLI/GUI/Desktop/API/Embedded surfaces. Work is organized by explicit role tags (Architect, Auditor, Observer, Orchestrator, Steward, etc.), each skill paired with a safety/audit companion and an artifact plus guardrail.

| | |
|---|---|
| **Category** | infrastructure |
| **Maturity** | specified |
| **Named agents** | 12 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Architect** | Structure: boundary sketching and separating purpose from mechanism. | not specified |
| **Builder** | Implementation of skills and primitives. | not specified |
| **Operator** | Runtime operation of the system. | not specified |
| **Observer** | Sensing; marks where the system over-hardens via a rigidity heatmap. | not specified |
| **Steward** | Governance of roles, context preferences, and resource allocation. | not specified |
| **Auditor** | Assurance and guardrail enforcement; finds hidden rules during live use. | not specified |
| **Facilitator** | Coordination; captures goals, constraints, and conflicts live. | not specified |
| **Researcher** | Modeling of primitives and outcomes. | not specified |
| **Orchestrator** | Allocation of resources across skills and roles. | not specified |
| **User-Advocate** | Context and experience; tags affected parties and power in the stakeholder map. | not specified |
| **Warden** | Companion safety role paired with every de-hardening skill alongside the Auditor. | not specified |
| **Curator agent** | Reads new traces and writes skill proposals with evidence into skills/_proposals/ for the promotion gate. | skill-repo MCP (read-only); writes to skills/_proposals/ |

## Architecture

Layered control-plane architecture (L0 frozen core, L1 runtime with CELL sandboxes/capability kernel/policy engine/audit log, L2 MIRROR reverse-engineering, L3 ORACLE foresight, L4 harness loop, L5 NEXUS control plane, L6 FORGE registry/KEEP vaults, L7 surfaces) driven by the six-stage loop MEDIATE -> PREDICT -> GATE -> ACT -> RECORD -> LEARN; MCP servers (skill-repo, eval-harness, governance-audit), Obsidian vault as skill source, GitHub Actions for scheduled and dispatched self-evolution workflows, and a REST control plane (/v1/sessions, /v1/tools, /v1/skills, /v1/rollback, /v1/audit).

## Governance

- Sessions are created with an explicit capability set and the tool list is filtered by capability, enforcing least privilege.
- A policy engine gates every action with allow / ask / refuse before execution.
- Execute only inside CELL sandboxes with scoped capability.
- Every call produces a trace, DAG edge, and immutable audit entry retrievable via the audit endpoint.
- Human approval plus a promotion-request artifact is required before a skill is promoted (Gate 3).
- L1 skills require oracle or second-model review; L0-adjacent proposals are blocked and routed to governance-audit MCP for manual review.
- The L0 frozen core (constitution, keys, audit root, disclosure protocol) never evolves; L0 violations block promotion.
- Candidates must pass sandboxed evals on a held-out task set with a positive score delta and a blast-radius classification before promotion.
- Per-plugin budgets cap tokens per day and wallclock per run, resolved during MEDIATE.
- Rollback to any prior version is always available, and regression in canary triggers auto-rollback plus a negative-evidence PR.
- The curator agent runs read-only except writing to _proposals/, and a threat-detection job scans all proposals.
- Human-override controls, consent, data minimization, redaction, rate limits, bias check, explainability, and incident disclosure are mandatory guardrails.

## Sources

| Conversation | Date |
|---|---|
| Aurgus Control Plan | 2026-11-06 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
