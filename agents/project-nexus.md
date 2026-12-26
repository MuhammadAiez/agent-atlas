# Project Nexus

> Agentic B2B construction-scheduling product ('The Critical Path Agent') that ingests Primavera P6/MS Project schedules, monitors subcontractor progress, weather and material-delivery data, runs daily Monte Carlo simulations to forecast critical-path slippage, and proposes trade-swap/recovery plans that a project manager approves before the master schedule is updated.

| | |
|---|---|
| **Category** | other |
| **Maturity** | concept |
| **Named agents** | 8 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Ingestion Agent** | Parses P6/MS Project XML files and cleans unstructured data into a normalized digital twin of the project. | not specified |
| **Observation Agent** | Reads daily progress reports, weather data and material delivery tracking to observe actual site progress. | Procore, Fieldwire, weather APIs, material delivery tracking |
| **Risk Agent** | Runs daily Monte Carlo simulations on the critical path and outputs a Schedule Confidence Index. | not specified |
| **Action Agent** | Generates recovery plans and trade-swap sequencing, then updates the master schedule and communicates changes after PM approval. | not specified |
| **Supervisor** | Dispatches tasks to the specialized Reader, Planner and Actor agents. | not specified |
| **Reader** | Specialized agent that the Supervisor dispatches to perform reading tasks; no further role detail stated. | not specified |
| **Planner** | Specialized agent that the Supervisor dispatches to perform planning tasks; no further role detail stated. | not specified |
| **Actor** | Specialized agent that the Supervisor dispatches to perform acting/execution tasks; no further role detail stated. | not specified |

## Architecture

LangGraph stateful human-in-the-loop multi-agent orchestration with a Supervisor agent dispatching specialized Reader, Planner and Actor agents; Python/FastAPI microservices backend, React/Next.js approval-flow frontend, Neo4j graph/vector database for the project schedule graph.

## Governance

- Human-in-the-loop approval gate: the PM receives a proposed plan daily and must approve or override before the master schedule is changed.
- Audit logs are kept for every agent decision, for use in legal disputes.
- OAuth2 authentication with MFA via Okta/Auth0.
- Role-Based Access Control bounded by persona (PM, PE, Superintendent).
- Encryption of data at rest and in transit.
- System is scoped as GDPR/SOC2 compliant for the proprietary performance-data moat.
- Decisions are validated by an A/B Simulator that back-tests agent suggestions against historical project data.

## Implementation

This system has a runnable implementation:
[`atlas/systems/project_nexus.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/project_nexus.py)
in atlas-orchestrator, reachable from an install as
`atlas systems project-nexus --run`. It runs offline, with no API key and no
dependencies.

**Six of the seven governance rules above are enforced by a mechanism.** The
seventh, that the system is GDPR and SOC 2 compliant, is declared unmet: an
auditor and a lawyer decide on that, and no program does.

The part that reads, forecasts and suggests is a program of its own,
`critpath`, with
[a guide](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/docs/critpath.md).
It reads plans from Microsoft Project's XML and from Primavera's XER and XML,
and plays them out thousands of times with how long finished tasks really took.
A change of order is suggested only if it wins against the plan as it is, with
what happened on earlier projects.

Around it is the page's office. One proposal is made a day, and the master
schedule changes only when the project manager has said yes to just that one.
The manager signs in with a second factor, every decision is logged with what
it rested on, and the files are encrypted.

The page names eight agents, and tells the same work twice: four by what they
do, and a Supervisor with a Reader, a Planner and an Actor. Five run here.
The dates were compared with those of MPXJ on 62 plans, and the sign-in was
tried with Node's certified `oidc-provider`. No file from Microsoft Project or
Primavera itself has been tried, and no account at Okta or Auth0. Procore,
Fieldwire and the weather services are a report that the site writes.

## Sources

| Conversation | Date |
|---|---|
| Vertical Ai Agent Blueprint | 2026-08-02 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
