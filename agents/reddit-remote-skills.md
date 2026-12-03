# Reddit Remote Skills

> A prompt-driven skill factory that mines Reddit remote job listings (AI agent, backend/fullstack, machine learning, database/network roles) and packages each one as a copyable skill.md file containing complete context, description, suggestions, instructions, prompt, and expected output. A Reddit MCP server performs the browsing and posting via human-like accessibility-tree automation so the resulting skills are directly usable by AI agents for job search, screening, and outreach.

| | |
|---|---|
| **Category** | content |
| **Maturity** | partial |
| **Named agents** | 1 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Machine Learning Engineer** | Builds auction, bidding, and budgeting systems for Reddit Ads, including CPC, CPA, and ROAS-based bid models with smooth budget pacing across accounts, campaigns, segments, surfaces, and time zones. | not specified |

## Architecture

Model Context Protocol (MCP) server for Reddit reached through natural-language prompts, with accessibility-tree selectors (roles, labels, context) preferred over static DOM IDs; deliverables are portable skill.md prompt/instruction modules, and code blocks show 'navigate:' search URLs for Reddit job queries.

## Governance

- Publishing requires explicit user approval: draft the post, show the user, then submit, because posting is an irreversible public action.
- Public actions on Reddit are confirmation-gated.
- Subreddit rules must be checked first, before publishing any content.
- AI features must be designed for data isolation, permissioning, and auditability.
- LLM and agent workflows require structured outputs, retries, cost controls, and tracing.
- AI systems get reusable security primitives: guardrails, scanners, policy checks, and sandboxes.
- Prompt injection, jailbreaks, tool misuse, and data leakage must be detected and prevented.
- Deployments use progressive rollouts with automated rollbacks.

## Sources

| Conversation | Date |
|---|---|
| Reddit Remote Skills | 2026-09-09 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
