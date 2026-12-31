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

## Implementation

This system has a runnable implementation:
[`atlas/systems/multi_agent_financial_trading_system.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/multi_agent_financial_trading_system.py)
in atlas-orchestrator, reachable from an install as
`atlas systems multi-agent-financial-trading-system --run`. It runs offline, with
no API key and no dependencies.

**All six governance rules above are enforced by a mechanism.**

The page does not ask whether the trading is better than doing nothing. So the
part for everybody is `luckcheck`, a program with
[a guide](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/docs/luckcheck.md).
It tests a trading idea on old prices, against simply holding and against luck.
On 114 shares over up to twenty years, ten famous rules were ahead of holding in
7.5% of the trials. On the same prices with their days shuffled, where nothing can
be known, it called 3.9% more than luck.

The four agents trade on made-up markets with made-up money, and `luckcheck` does
not call what they earned skill. They could not know anything there: these markets
have no pattern. Where there is one, the predictor learns it.

The dashboard is an ASGI application. FastAPI mounts it as it is, and that was
tried. Real money and a broker's API are left out on purpose, and so is the
Gumroad product, because the whole of it is free.

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
