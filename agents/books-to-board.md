# Books to Board

> A monorepo scaffold for an autonomous finance-operations platform that unifies month-end close, reconciliation, accruals, cash flow, FP&A, audit readiness and board reporting in one dashboard, offered as CLI + GUI + cloud with multi-tenant RBAC, an agent runtime and a plugin SDK. The digest captures the repo tree, pyproject dependencies, SQLAlchemy models for tenants/workspaces/users/agent runs, and JWT/bcrypt security helpers, alongside the earlier list of 52 AI-CFO naming ideas.

| | |
|---|---|
| **Category** | commerce |
| **Maturity** | specified |
| **Named agents** | 7 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **close_agent** | Month-end close agent module in the packages/agents runtime, corresponding to the month-end close capability of the platform. | not specified |
| **recon_agent** | Reconciliation agent module in the packages/agents runtime. | not specified |
| **accrual_agent** | Accruals agent module in the packages/agents runtime. | not specified |
| **cashflow_agent** | Cash-flow agent module in the packages/agents runtime. | not specified |
| **audit_agent** | Audit-readiness agent module in the packages/agents runtime. | not specified |
| **fpa_agent** | FP&A agent module in the packages/agents runtime. | not specified |
| **board_report_agent** | Board-reporting agent module in the packages/agents runtime. | not specified |

## Architecture

Monorepo scaffold with a plugin-based agent runtime (packages/agents: base.py, registry.py, runner.py plus per-domain agent modules) and a plugin SDK/loader (packages/plugins/sdk); FastAPI + Uvicorn API, async SQLAlchemy 2.0 with asyncpg/PostgreSQL and Alembic migrations, Redis + arq worker queue, Typer CLI (b2b entrypoint), pydantic/pydantic-settings, python-jose JWT and passlib/bcrypt, litellm for model access, hatchling packaging, Docker Compose, Helm/Terraform enterprise deploy templates and GitHub Actions CI/release workflows.

## Governance

- Multi-tenant RBAC scopes every user to a tenant and workspace with roles owner|admin|manager|employee|viewer|service.
- JWT access tokens carry sub, tenant_id and role and expire after 12 hours; passwords are stored bcrypt-hashed.
- Every agent execution is recorded as an AgentRun row with agent_name, status, input, output, a JSON log list, and started/finished timestamps.
- A SECURITY.md policy routes vulnerabilities privately to [email redacted] with a 72h response target and forbids public security issues.
- CI must pass and one maintainer approval is required before a PR is squash-merged into main.

## Sources

| Conversation | Date |
|---|---|
| List Of Ai Cfo Names | 2026-11-03 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
