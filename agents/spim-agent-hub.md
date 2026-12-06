# SPIM Agent Hub

> A production-oriented multi-agent hub for cyber companies delivering edge AI, built around a SPIM (Strategic Productive Intelligence Mind) architecture. A central Orchestrator decomposes goals into tasks and assigns them to stateless worker/specialist agents over a Redis Pub/Sub message bus with a priority task queue, registry, and heartbeats. Specialist agents cover debugging, error rectification, self-improvement, dreaming, governance, and competitiveness, with Docker packaging, Pydantic models, and asyncio-based orchestration code.

| | |
|---|---|
| **Category** | orchestration |
| **Maturity** | specified |
| **Named agents** | 23 |
| **Confidence** | high |

*Documented across four conversations (July 2026) as the design iterated - hub system, codebase, single agent, and edge deployment. Agents from all four are merged here.*

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Orchestrator** | Central brain; decomposes high-level goals into tasks, assigns them to capable agents, monitors progress, and handles failures. | not specified |
| **Team Leaders** | Optional middle tier of the hierarchy between orchestrator and workers; explicitly noted as not implemented in this base, which uses a flat pool. | not specified |
| **Worker Agents** | Stateless agents each holding a specific set of skills/abilities; subscribe to task channels, pick work, and publish results back. | not specified |
| **Debugger** | Specialized agent with PROFESSIONAL and DEBUGGER skills and ERROR_RECTIFICATION, SELF_IMPROVEMENT abilities (profile debugger_01, priority 5). | not specified |
| **ErrorRectifier** | Listens for failed tasks and automatically retries them with adjusted parameters. | not specified |
| **SelfImprover** | Analyses agents' performance metrics logs and suggests or applies configuration tweaks (profile improver_01). | not specified |
| **Dreamer** | Specialized agent with SUSTAINABLE and LEVERAGE skills and DREAMER, SELF_CONSULTANCY abilities (profile dreamer_01, priority 3). | not specified |
| **Governess** | Enforces policies, validates outputs, and ensures sustainability (profile governess_01, priority 4). | not specified |
| **Competitive** | Specialized agent with LEVERAGE and SOVEREIGN skills and COMPETITIVE, EFFECTIVE abilities (profile competitive_01, priority 4). | not specified |
| **Self-Improver** | Self-optimisation and parameter tuning (self_improver.py). | not specified |
| **Self-Consultant** | Reflective analysis of its own decisions (self_consultant.py). | not specified |
| **Error-Rectifier** | Error correction and rollback (error_rectifier.py). | not specified |
| **Productivity** | Workflow optimisation and resource leverage (productivity.py). | not specified |
| **Competitor** | Benchmarking and competitive intelligence (competitor.py). | not specified |
| **SPIMAgent** | Core agent that loads configuration, initializes brain, memory, metrics, capabilities and skills, and runs the main dream-plan-execute-debug-govern loop. | not specified |
| **SelfImprovement** | Capability that applies feedback loops, learning rate and skill upgrades to improve the agent over time. | not specified |
| **Consultant** | Self-consultancy capability that turns stored visions into plans and strategy at a set expertise level. | not specified |
| **Dreamer Agent** | SPIM dreamer ability: generative, forward-looking ideation agent (dreamer_agent.py, dreamer_config.yaml) | not specified |
| **Consultant Agent** | SPIM self-consultancy ability: advises and consults on its own reasoning (consultant_agent.py, consultant_config.yaml) | not specified |
| **Self-Improvement Agent** | SPIM self-improvement ability: reflects on and upgrades its own performance (self_improvement_agent.py) | not specified |
| **Governess Agent** | SPIM governess ability: governs and regulates, emitting governance rules and compliance status (governess_agent.py, governess_config.yaml) | not specified |
| **Competitive Agent** | SPIM competitive ability: competitive analysis and positioning (competitive_agent.py) | not specified |
| **Productive Agent** | SPIM professional-productive ability: productive task execution (productive_agent.py) | not specified |

## Architecture

Hierarchical multi-agent hub: central Orchestrator plus stateless worker agents communicating over a centralized message bus. Uses Redis Pub/Sub for messaging, a custom Redis sorted-set priority task queue with retries (Redis Streams/RQ style), an in-memory agent registry persisted to Redis with heartbeats, asyncio event-driven execution, Pydantic models for Task/Agent/Skill/Ability, YAML config (orchestrator.yaml, agent_profiles.yaml, logging.yaml), Dockerfiles and docker-compose packaging, and an optional WebSocket dashboard.

## Governance

- The Governess agent enforces policies and validates agent outputs before they are accepted.
- An optional SQLite store records task status and agent metadata for audit.
- The orchestrator exposes a WebSocket dashboard so humans can oversee real-time activity.
- Tasks carry a 300-second timeout and a bounded maximum of 3 retries to limit runaway work.
- Agents must register on startup and keep sending heartbeats, so the registry tracks live membership.
- The governess cognitive processor enforces governance rules and returns a compliance status per processing run.
- Per-agent retry and timeout bounds are fixed in AgentConfig (max_retries = 3, timeout = 30 seconds).
- Separate development, staging, production and Palantir environments are selected through environment variables.
- The Palantir API key and endpoint are loaded from environment variables (.env.example) rather than hard-coded.
- A dedicated error-rectification service detects and rectifies agent errors before results propagate.
- A Governess capability supervises and oversees results each cycle at a configured 'high' oversight level.
- A system error_threshold of 0.05 is configured to constrain acceptable error rates.
- The Debugger records every error, fix and timestamp in memory, creating an audit trail of corrections.
- MetricsTracker and a dedicated logger monitor efficiency, resource usage and agent state each cycle.
- A dedicated Governess agent role enforces compliance, ethics, and rules across the hub.
- All agent instances are declared centrally in config.py AgentRole/AGENT_COUNT, with one instance per role by default (scalable).
- Every agent logs through a per-agent logger (logging.getLogger(f"Agent.{agent_id}")) at INFO/DEBUG/ERROR for starts, task processing, failures, and shutdowns.
- Tasks carry status and error fields, and exceptions during process_task mark the task FAILED with the error string before it is returned to the hub.
- Shared knowledge is held to a fixed retention bound (KNOWLEDGE_CAPACITY = 10_000) with oldest-entry eviction and an RLock for safe concurrent access.
- Agents are stopped explicitly via an async stop() that clears their running flag, rather than being left to run unbounded.

## Implementation

This system has a runnable implementation:
[`atlas/systems/spim_agent_hub.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/spim_agent_hub.py)
in atlas-orchestrator, reachable from an install as
`atlas systems spim-agent-hub --run`. It runs offline, with no API key and no
dependencies.

**The page above names 23 agents. The implementation registers ten, and the
difference is not a shortfall.** Four conversations described the same system
and this page preserves every naming the sources used, so `SelfImprover`,
`Self-Improver` and `Self-Improvement Agent` are one role under three names;
so are `ErrorRectifier` / `Error-Rectifier`, `Governess` / `Governess Agent`,
`Consultant` / `Consultant Agent` / `Self-Consultant`, `Competitive` /
`Competitor` / `Competitive Agent`, and `Productivity` / `Productive Agent`.
`Worker Agents` and `SPIMAgent` both name the generic worker rather than a
specialist. `Team Leaders` is recorded above as explicitly not implemented in
the base, which uses a flat pool, so nothing is registered for it. Collapsing
those leaves ten distinct roles. Registering 23 would mean inventing nine
agents these conversations never separately described. The run prints the
mapping, so the collapse can be checked rather than taken on trust.

It expresses the architecture above, not the original stack. Four
substitutions trade a stronger mechanism for a weaker one and are named
rather than glossed. Redis Pub/Sub is the orchestrator's in-process
`EventBus`: same addressing and the same at-most-one-recipient delivery, but
no network, no persistence and no consumer groups, so a hub that loses its
process loses its queue where Redis would not. The Redis sorted-set priority
queue with Streams-style retries is a plan with per-worker retry bounds:
priority is honoured by ordering the plan, not by a queue that can be
re-prioritised while work is in flight. The Pydantic Task/Agent/Skill models
are the runtime's `Step` and `StepResult`, which carry the status and error
fields the governance above requires but validate nothing by schema. The
heartbeat TTL is two seconds, a number the design requires but never states.
Docker and docker-compose packaging, the YAML configuration files
(`orchestrator.yaml`, `agent_profiles.yaml`, `logging.yaml`) and the WebSocket
dashboard are not reproduced at all.

One substitution is stricter than the source, and that direction is worth
naming too: the design makes the SQLite audit store optional, and the
implementation makes it the default.

**Eighteen of the twenty governance rules above are enforced by a mechanism;
two are not, and the implementation reports them as unmet rather than
describing them as kept.** Rule 3 asks for a WebSocket dashboard for
real-time human oversight: a live socket has no answer in the standard
library, and printing a log instead would be claiming an oversight channel
that does not exist. Rule 7 asks for per-agent retry *and* timeout bounds,
and only the retry half is real: every worker is registered with it and the
run reads it back off them, but the orchestrator hands every worker the
run's one shared budget, so there is nowhere to hang a wallclock bound that
belongs to the agent rather than to the run. A rule half kept is reported
unmet. `atlas.systems.get("spim-agent-hub").unmet` returns both at runtime.

That second one is worth recording as a method note. The first version of
the run asserted that the two constants held the design's values, which is
two numbers compared with themselves: it would have passed with both of them
passed to nobody, and it did. Writing a test that read the retry bound back
off the ten registered workers is what showed there was nothing to read for
the timeout. The run now measures the absence too - all ten workers hold the
same budget object as the runtime - so "there is no per-agent timeout" is a
measurement rather than an apology.

The task bound and the agent bound are two rules, not one, because the
source states them separately: a 300-second timeout with three retries
bounds the *task*, and `max_retries = 3` bounds the *agent*. The retry bound
is three retries, so a permanently failing task is called four times; the
run asserts four, because asserting three would have made the number agree
with the assertion and disagree with the rule.

## Sources

| Conversation | Date |
|---|---|
| Agent Hub For Edge Ai | 2026-07-19 |
| Agent Hub System Continuation | 2026-07-19 |
| Spim Agent | 2026-07-19 |
| Spim Hub Multi Agent System Codebase | 2026-07-19 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
