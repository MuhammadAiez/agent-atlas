# Urdu Learning Multi-Agent Platform

> A hierarchical multi-agent architecture for an AI-driven Urdu language learning and search institute platform, sized at roughly 47-52 autonomous agents: one L0 SystemOrchestrator, 6-8 L1 domain supervisors, and 40-45 L2 worker agents. Every agent embeds a 'general intelligence mind' LLM client (GPT-4, Llama 3, or a local Urdu-tuned model) and a self-error-rectification routine, and all agents are fully interconnected over an asynchronous Redis Pub/Sub message bus with a shared event schema, each running as an asyncio task inside one process or scaled to microservices. The delivered artifact is a Python project (urdu-learning-platform) with BaseAgent and GeneralIntelligenceMind classes, agent registry and hierarchy logic, Docker/docker-compose and optional Kubernetes deployment. Later user turns also cover RAM cost to self-host on Linux, cloud-versus-local LLM differences, and local model options beyond Open- and Gemini-style cloud LLMs. The excerpt is truncated mid-file, so parts of the agent table and code are cut off.

| | |
|---|---|
| **Category** | education |
| **Maturity** | specified |
| **Named agents** | 11 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **SystemOrchestrator** | L0 global coordinator (a00) responsible for global health, load balancing, message routing, and agent lifecycle. | not specified |
| **SearchSupervisor** | L1 domain supervisor (a11) that coordinates Urdu search queries and dispatches them to L2 search agents. | not specified |
| **ResourceSupervisor** | L1 domain supervisor for the resource domain, defined as its own module in the agents directory; the agent table entry is truncated in the excerpt. | not specified |
| **StudyPatternSupervisor** | L1 domain supervisor module for real-time study-pattern generation; specific duties were cut off in the excerpt. | not specified |
| **UrduLanguageSupervisor** | L1 domain supervisor module for Urdu language handling; specific duties were cut off in the excerpt. | not specified |
| **UserInteractionSupervisor** | L1 domain supervisor module for user interaction; specific duties were cut off in the excerpt. | not specified |
| **ErrorMonitor** | Dedicated agent module in the agents directory for error monitoring; specific duties were cut off in the excerpt. | not specified |
| **UrduWebScraper** | L2 worker agent that executes concrete tasks, inheriting BaseAgent and overriding _run_task() and _self_heal(). | not specified |
| **BookParser** | L2 worker agent that executes concrete resource-ingestion tasks, inheriting BaseAgent and overriding _run_task() and _self_heal(). | not specified |
| **CourseApiAgent** | L2 worker agent that executes concrete course-related tasks, inheriting BaseAgent and overriding _run_task() and _self_heal(). | not specified |
| **OpenResourceAgent** | L2 worker agent that executes concrete open-resource tasks, inheriting BaseAgent and overriding _run_task() and _self_heal(). | not specified |

## Architecture

Three-level hierarchical multi-agent architecture (L0 orchestrator -> L1 domain supervisors -> L2 workers) on an asyncio event loop with a Redis Pub/Sub asynchronous message bus and Pydantic-defined AgentMessage schema; shared BaseAgent ABC with _run_task() and _self_heal() overrides, an agent registry and hierarchy module, and a GeneralIntelligenceMind wrapper around OpenAI GPT-4 (openai SDK) or a local Llama 3 served by Ollama at localhost:11434; Python, Pydantic settings, Docker/docker-compose, optional Kubernetes manifests and nginx.

## Governance

- Every agent runs a self-error-rectification loop: runtime exceptions increment a failure count and invoke _self_heal(), which may consult the LLM to retry, fall back, or reconfigure.
- An agent whose _self_heal() fails is logged as critical and stops itself by clearing its running flag.
- The L0 SystemOrchestrator performs global health monitoring, load balancing, and agent lifecycle control across the hierarchy.
- LLM API credentials are supplied through environment variables (OPENAI_API_KEY) loaded via Pydantic settings from a .env.example template rather than hardcoded keys.

## Implementation

This system has a runnable implementation:
[`atlas/systems/urdu_learning.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/urdu_learning.py)
in atlas-orchestrator, reachable from an install as
`atlas systems urdu-learning-multi-agent-platform --run`. It runs offline,
with no API key and no dependencies.

**Eleven agents run, not the designed 47-52.** The source names eleven and
states a total of roughly 47-52, of which 40-45 are L2 workers it never
names. Those are not instantiated. Inventing thirty-six agent names to reach
a headline figure would break this catalogue's one rule, that nothing here
was invented. The consequence is visible in the run: four of the five named
supervisors have no named worker and refuse rather than guess, which is the
honest shape of an incomplete design, so the implementation asserts it
instead of hiding it.

It expresses the architecture above, not the original code. The source
specified Redis Pub/Sub, Pydantic settings, GPT-4 or a local Llama 3 via
Ollama, Docker and optional Kubernetes; the implementation substitutes an
in-process bus, a local stub endpoint and `atlas.secrets` for Pydantic's env
loading, and **does not implement** Docker or docker-compose deployment, the
Kubernetes manifests and nginx, or the unnamed workers.

All four rules in Governance above are enforced as mechanisms. Two are worth
running it for. An agent whose heal fails is driven to the critical state and
**stops itself**, and the run then asserts that the other ten keep serving
and the platform still answers - the rule is worth nothing if the platform
dies with the agent. And the credential rule is enforced by a check rather
than a convention: `atlas.secrets` reads the shipped package's AST looking
for an embedded key, with three probes showing the check is not vacuous - a
prefixed key, an unprefixed one under a sensitive name, and prose that merely
looks key-shaped and must not be flagged.

That credential check is the most reusable thing either Urdu system produced.
Five systems in this catalogue state the same rule in nearly the same words,
which is why it became a library module rather than part of this one.

## Sources

| Conversation | Date |
|---|---|
| Urdu Learning Multi Agent Architecture | 2026-04-30 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
