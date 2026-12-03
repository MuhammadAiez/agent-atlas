# Multi-Agent Financial Trading System

> A containerized, decentralized multi-agent mesh (project 'ultra_agents') in which four competing market-specialist agents ingest simulated real-time feeds for stocks, crypto, NFTs, and betting, filter spam ticks, elect local leaders by performance, and trade against a simulated balance while continuously retraining and self-correcting. A message bus plus registry connects the agents, and a FastAPI dashboard exposes monitoring. The user also asked for a GitHub-ready repo, a ZIP, and a sellable Gumroad product.

| | |
|---|---|
| **Category** | trading |
| **Maturity** | specified |
| **Named agents** | 4 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **StockAgent** | Specialist agent for the stock market; predicts prices, trades, self-improves, and can be elected local leader among peers. | not specified |
| **CryptoAgent** | Specialist agent for the crypto market; predicts prices, trades, self-improves, and can be elected local leader among peers. | not specified |
| **NFTAgent** | Specialist agent for NFT floor pricing; predicts, trades, self-improves, and can be elected local leader among peers. | not specified |
| **BettingAgent** | Specialist agent for betting odds; predicts, trades, self-improves, and can be elected local leader among peers. | not specified |

## Architecture

Decentralized agent mesh: a BaseAgent class with specialized per-market subclasses, an in-memory MessageBus and agent registry (replaceable by Redis/ZeroMQ), asyncio streaming, per-agent OnlinePredictor using Passive-Aggressive incremental learning, SlidingMetrics, FastAPI dashboard, and Docker/docker-compose deployment.

## Governance

- A spam controller sanitises incoming market data by removing outliers and invalid ticks before agents act on it.
- Self-governance routine adjusts risk and position sizing when Sharpe ratio exceeds 0.5 and balance is above 1000.
- Agents elect local leaders by peer performance, and elected leaders coordinate group strategies.
- Self-awareness routine publishes each agent's balance, MAE, Sharpe ratio, and leader flag to the metrics topic for monitoring.
- A monitoring and control layer exposes real-time metrics through a FastAPI dashboard.
- Simulated capital is bounded by a configured initial balance of 10000 USD with a 0.001 commission.

## Sources

| Conversation | Date |
|---|---|
| Multi Agent System For Financial Trading | 2026-05-07 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
