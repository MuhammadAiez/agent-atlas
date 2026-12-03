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

## Sources

| Conversation | Date |
|---|---|
| Vertical Ai Agent Blueprint | 2026-08-02 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
