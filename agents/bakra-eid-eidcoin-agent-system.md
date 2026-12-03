# Bakra Eid EidCoin agent system

> A 36-agent hierarchical multi-agent architecture for real-time processing of Bakra Eid (Eid al-Adha) livestock market data to generate 'digitalized money' called EidCoin, a utility token convertible to fiat through Stripe/crypto payment gateways. Agents are arranged in seven categories under a top-down 'governess hierarchy' with feedback loops and communicate over a Redis Pub/Sub event bus (channels for market, decisions, errors, dreams, profit); each is described as backed by a shared LLMClient (OpenAI GPT-4 or a local LLM) for its 'super-professional general intelligence'. A MoneyLedger mints and transfers EidCoin between agents and an initial system reserve of 100,000 coins, with the design packaged as a deployable, sellable asset including Docker, Kubernetes, API spec and business model.

| | |
|---|---|
| **Category** | trading |
| **Maturity** | partial |
| **Named agents** | 2 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **SI_LearningEngine** | Self-Improvement agent that analyzes past trades and updates agent prompt libraries. | LLMClient (GPT-4 or local LLM); Redis Pub/Sub channels |
| **SI_PerformanceScorer** | Self-Improvement agent that scores each agent's contribution and rewards it with EidCoin. | LLMClient (GPT-4 or local LLM); Redis Pub/Sub channels |

## Architecture

Hierarchical 'governess' multi-agent pattern (7 categories, top-down control with feedback loops) over a Redis Pub/Sub message bus; Python 3.10+ with asyncio, FastAPI orchestrator, OpenAI GPT-4 or local LLM via a shared LLMClient with async caching and mock mode, Redis persistence, and Docker/docker-compose/Kubernetes deployment.

## Governance

- A governess hierarchy imposes top-down control with feedback loops across all seven agent categories.
- The MoneyLedger records every mint and transfer as a transaction persisted in Redis, forming an audit trail.
- A transfer is rejected when the sending agent's EidCoin balance is insufficient, enforcing funds limits.
- The Governess Hierarchy agents are the only category wired directly to the EidCoin ledger.
- EidCoin is minted only through explicit MoneyLedger.mint calls carrying a stated reason.

## Sources

| Conversation | Date |
|---|---|
| Multiagentsystembakraeidmoney | 2026-05-17 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
