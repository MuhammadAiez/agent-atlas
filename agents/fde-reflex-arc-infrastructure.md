# FDE Reflex Arc Infrastructure

> A hub-and-spoke Forward Deployment Engineering blueprint (repo 'fde-reflex-arc') in which edge 'Spokes' keep running without the central Hub by reconciling locally cached artifacts and enforcing policy on-site. A ReflexAgent samples host telemetry, evaluates invariants, and either autofixes locally or escalates events to a Hub FastAPI ingester backed by NATS and Redis, where a correlator turns repeated field violations into feedback for the golden-path registry.

| | |
|---|---|
| **Category** | infrastructure |
| **Maturity** | specified |
| **Named agents** | 5 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **ReflexAgent** | Edge-side agent on each Spoke that samples host state (CPU, memory, disk, config hash, heartbeat), evaluates it against invariants, detects resource pressure and config drift, and decides whether to autofix locally or escalate to the Hub. | psutil, httpx, NATS Python client (nats.aio), hashlib, invariants.yaml, Rego policy policies/remediation.rego |
| **Hub Controller** | Central FastAPI service that ingests Spoke events at POST /events, records them in Redis, dispatches remote remediation actions to a Spoke's /remote-action endpoint on escalation, and triggers correlation on successful autofixes. | FastAPI, Pydantic, Redis, httpx, JSON |
| **Correlator** | Hub component that counts the same violation type across site event lists in the last five minutes and feeds the result into feedback compilation when a repeated pattern crosses threshold. | Redis |
| **Field engineers** | Embedded FDE engineers who jointly assess with platform engineers whether a field signal indicates a genuine platform gap or a site-specific edge case. | not specified |
| **Platform engineers** | Core platform team that pairs with embedded field engineers to interpret field signals and evolve the golden-path registry. | not specified |

## Architecture

Hub-and-spoke edge architecture where spokes are runtime-independent of the hub, using pull-based GitOps reconciliation, local artifact caching and local policy enforcement; implemented with Python (asyncio), FastAPI + Pydantic, NATS JetStream, Redis, httpx, psutil, Docker Compose, Telegraf/Prometheus, Fluent Bit, and Rego (OPA) policy-as-code.

## Governance

- Spokes must not depend on the Hub for runtime operation; the Hub governs and evolves but does not execute, so sites degrade gracefully instead of failing if it goes dark.
- Every Spoke runs a pull-based GitOps reconciliation agent that fetches desired state on its own schedule.
- Policy-as-code checks, static analysis, and vulnerability scanning gate every artifact before it enters the distribution channel.
- Container images are signed and every artifact carries provenance metadata (source commit, build timestamp, dependency manifest).
- Security policies, admission controls, and network segmentation rules are enforced locally at each Spoke rather than centrally.
- Each Spoke keeps a local artifact cache and does not fetch images at runtime.
- Remediation rules live as Rego policy files (policies/remediation.rego) alongside declarative invariants.yaml, with autofix gated on a local query.
- Hub event storage is bounded per site via Redis ltrim to the newest 1,000 events, and logs are retained 30 days searchable / 1 year cold for audit and compliance.

## Implementation

This system has a runnable implementation:
[`atlas/systems/fde_reflex_arc.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/fde_reflex_arc.py)
in atlas-orchestrator, reachable from an install as
`atlas systems fde-reflex-arc-infrastructure --run`. It runs offline, with no
API key and no dependencies.

It expresses the architecture above, not the original code. The source
conversation specified Python with FastAPI, Pydantic, NATS JetStream, Redis,
httpx, psutil, Docker Compose, Telegraf/Prometheus, Fluent Bit and Rego (OPA);
none of that is reproduced. The implementation substitutes the standard
library - `http.server` for the FastAPI ingester, `sqlite3` for Redis,
`urllib` for httpx, synthetic telemetry for psutil, JSON for `invariants.yaml`
- and **does not implement** Rego/OPA policy evaluation, NATS JetStream or
image signing.

Six of the eight rules in Governance above are enforced as mechanisms rather
than described. The first of them is the one worth running it for: the
implementation **stops the Hub's socket** and runs the same Spoke cycle again,
so hub-independence is measured rather than asserted. The sampling, invariant
evaluation and local autofix still succeed, and the undeliverable event is
spooled to disk and replayed when the Hub returns.

Two rules are **not implemented** and the runtime says so rather than
omitting them: pull-based GitOps reconciliation, and image signing with
retention tiers. `atlas systems fde-reflex-arc-infrastructure` prints each
rule with the mechanism that keeps it, or nothing where none does.

## Sources

| Conversation | Date |
|---|---|
| Fde Infrastructure Blueprint | 2026-09-22 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
