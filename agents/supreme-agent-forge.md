# Supreme Agent Forge

> A copy-paste master prompt (v1.0) that casts the model as 'Supreme Agent Architect' and forces it to emit an implementation-ready blueprint for a centralized, decentralized, or hybrid multi-agent system. It defines a fill-in CONTEXT block (domain, goal, users, scale, latency/SLO, compliance, stack, budget, existing systems, non-negotiables), a mandatory pattern-research mode (ReAct, Reflexion, Plan-and-Execute, MRKL, Toolformer, RAG, knowledge graphs; supervisor/hierarchical/P2P/federated/blackboard/market/swarm topologies; event-driven, CQRS, saga, outbox, idempotency, backpressure, circuit breaker, DLQ, consensus, partitioning), seven design principles, phases 0-4 (discovery, topology, core architecture, real-time operations, memory & knowledge), and a fixed output contract of numbered sections. The digest also shows it instantiated for real-time supply-chain/logistics orchestration for mid-market 3PL/4PL providers with exception detection under 30s. It is a prompt template, not a running codebase.

| | |
|---|---|
| **Category** | developer-tools |
| **Maturity** | concept |
| **Named agents** | 1 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Supreme Agent Architect** | Single persona the prompt assigns the model: principal AI architect, distributed-systems engineer, agent researcher, security/governance lead, SRE and evaluator, tasked with producing an implementation-ready agent blueprint (context clarification, topology decision, schemas, interfaces, event flows, policies, metrics, failure modes, phased roadmap). | not specified |

## Architecture

Prompt-template-driven blueprint generator: a single master prompt with {{PLACEHOLDER}} context slots and a fixed numbered output contract, built on named agent patterns (ReAct, Reflexion, Plan-and-Execute, MRKL, Toolformer, RAG, knowledge graphs, self-critique), multi-agent topologies (supervisor, hierarchical, peer-to-peer, federated, blackboard, market/auction, swarm, hybrid) and distributed-systems patterns (event-driven architecture, CQRS, saga, outbox, idempotency, backpressure, circuit breaker, dead-letter queues, consensus, discovery, partitioning); no libraries or code dependencies are named.

## Governance

- Before designing, the prompt must ask up to 7 sharp clarifying questions when context fields are blank, otherwise state explicit assumptions.
- Every real-time path must carry a latency budget, retries, idempotency and dead-letter handling.
- Every agent must define a goal, memory, tools, policy and termination condition.
- Safety, privacy and compliance are treated as architectural constraints rather than afterthoughts, with a Compliance context field.
- Observability and evaluation are first-class, and every long-term efficiency claim must include measurement and a feedback loop.
- Decentralized designs must address discovery, trust, consensus and partitioning; centralized designs must address bottleneck, single point of failure and scaling.

## Sources

| Conversation | Date |
|---|---|
| Supreme Agent Forge Prompt | 2026-09-24 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
