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

## Implementation

This system has a runnable implementation:
[`atlas/systems/aurgus_control_plane.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/aurgus_control_plane.py)
in atlas-orchestrator, reachable from an install as
`atlas systems aurgus-control-plane --run`. It runs offline, with no API key
and no dependencies.

It expresses the architecture above, not the original stack. The source
conversation specified an eight-layer control plane with MCP servers
(skill-repo, eval-harness, governance-audit), an Obsidian vault as the skill
source, GitHub Actions workflows and a REST API on `/v1/*`; none of that is in
this repository and none was reproduced. What runs is the governance of the
promotion path, against fixture skills on disk, following the design's own
six-stage loop MEDIATE -> PREDICT -> GATE -> ACT -> RECORD -> LEARN.

**Ten of the twelve governance rules above are enforced by a mechanism; two
are not, and the implementation reports them as unmet rather than describing
them as kept.** Rule 9 asks for per-plugin budgets capping *tokens per day*:
wallclock and step caps per run are enforced, but there is no token accounting
and no daily window, so the rule as written is not kept. Rule 12 bundles eight
mandatory guardrails, of which four have mechanisms (human-override, rate
limits, explainability, redaction) and four do not exist at all (consent, data
minimization, bias check, incident disclosure); a rule half kept is reported
unmet. `atlas.systems.get("aurgus-control-plane").unmet` returns both at
runtime.

Three substitutions trade a stronger mechanism for a weaker one and are named
rather than glossed: path containment plus capability scoping stands in for
CELL sandboxes, which confine a process where this refuses a request;
append-only JSONL and SQLite stand in for an immutable audit log, which
nothing cryptographically prevents a later hand from editing; and a second
held-out scoring pass stands in for oracle or second-model review, there being
no model here at all.

Adopting this system found a defect in the orchestrator itself. Four of the
forty catalogued systems name an agent "Orchestrator", and the runtime's own
orchestrator answers to that name on its message bus. A worker registered
under it took the orchestrator's replies: the step reported success with its
output silently dropped, and the run then timed out waiting for itself.
`Atlas.worker` now refuses the name with an error that says what to use
instead, and the scaffold generator no longer emits it.

Measuring that defect at the message bus found it to be more general than
the one name. Registration there is idempotent per event loop, so a second
holder overwrites nothing - it is handed the same queue. Both then await it,
one message arrives, and whichever awaits first takes it. So the bus itself
now refuses a second holder for any name, not only for this one.

## Sources

| Conversation | Date |
|---|---|
| Aurgus Control Plan | 2026-11-06 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
