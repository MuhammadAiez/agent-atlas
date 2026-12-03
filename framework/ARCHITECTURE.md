# Architecture

The recurring shape across 40 agent systems. These are observations from the
corpus, not a prescription  -  but the repetition is strong enough to be worth
naming.

---

## 1. Three shapes, not one

The corpus splits into three architectures rather than converging on one:

| Shape | Systems | Example |
|---|---:|---|
| Explicit layers (L0/L1/L2 or supervisors) | 16 | Digital Housing: orchestrator over domain supervisors over workers |
| Orchestrator-centred (one brain, many tools) | 23 | Omni Agent Harness: a single staged pipeline |
| Mesh or swarm (no fixed authority) | 6 | Ultra Agents: leaders elected by performance |

Where layering does appear, it converges on four levels:

| Level | Role | Typical name |
|---|---|---|
| L0 | Global authority: routing, state, priority, approval | Orchestrator, Governor, SystemOrchestrator |
| L1 | Domain supervisors that own a capability area | DesignSupervisor, FinanceSupervisor |
| L2 | Workers that actually do the work | 3DDesigner, StressAnalyzer, BookParser |
| L3 | Side-cars that watch for failure | Self-HealingAgents, ErrorMonitor |

The hierarchy is not decoration. In the Digital Housing system the L0 orchestrator
is the only component allowed to approve critical changes, and L3 monitors exist
specifically to reassign work from stalled L2 workers.

The mesh is the interesting outlier: the Ultra Agents trading system elects local
leaders by performance instead of assigning authority top-down, which trades
predictability for adaptation.

## 2. Work travels over a bus, not a call stack

**11 of 40** systems route messages rather than calling
each other directly. Redis pub/sub is the most common (in **14**
pages), with NATS appearing where durability matters (**5**).

The recurring contract is a single message envelope  -  `AgentMessage`  -  carrying a
type, payload, and correlation id, with each agent subscribing to its own inbox
channel. That one decision is what makes the worker count changeable.

## 3. Some agents carry a mind

The **SPIM** pattern (Self-Programming Intelligence Module) appears in
4 of 40 pages. The idea: rather than adding capabilities to
the system, each agent embeds a shared cognitive core exposing abilities -
self-consultancy, self-improvement, governance, error rectification - that the
agent invokes the same way regardless of its domain.

It is an interesting bet: put reflection inside every agent instead of in a
central service. It also concentrates risk, since a self-modifying worker with
deploy rights is a different threat model from a stateless one.

## 4. A gate sits between intent and action

**7 of 40** systems put something in the path of
action. The strongest example in the corpus is the Omni Agent Harness, where every
tool call passes a governor that classifies risk, decides approval, and writes an
audit row before execution is allowed.

The weakest is the pattern worth naming as a failure: one conversation enforced
"safe pandas code" purely by asking the model to behave  -  a prompt, not a sandbox.

## 5. Memory is tiered

**16 of 40** pages define a memory model. The tiering recurs:

| Tier | Holds | Lifetime |
|---|---|---|
| working | current task state | one turn |
| episodic | what happened | run / day |
| semantic | facts and beliefs | durable |
| procedural | how to do things (lessons) | durable, versioned |

SQLite is the default substrate; belief graphs and vector stores appear where the
system reasons over its own state.

## 6. Failure is handled in three places

1. **Retry** at the worker level (bounded, with backoff).
2. **Verification** after the fact  -  regex postconditions, an LLM judge, or a
   re-scan that proves the fix landed.
3. **Self-healing monitors** watching the whole tree.

Two systems name self-healing explicitly; the rest leave it implicit. The Verification Agent that
re-scans after a patch in the Digital Housing system is the cleanest example: the
loop is not closed until something measures it.

## 7. Tools are the system boundary

**6 of 40** pages mention MCP as the way capabilities are
attached. A tool is the only place where an agent touches the world outside its
own state  -  which is exactly why governance belongs at the tool boundary and not
in the prompt.

---

## A canonical skeleton

Distilled from the corpus, the shape most of these systems converge on:

```
             +-------------------------------+
             |  L0 Orchestrator / Governor    |
             |  routing, state, approval      |
             +---------------+---------------+
                             |
        +--------------------+--------------------+
        |                    |                    |
+-------v------+     +-------v------+     +-------v------+
| L1 Supervisor|     | L1 Supervisor|     | L1 Supervisor|
+-------+------+     +-------+------+     +-------+------+
        |                    |                    |
   +----v----+          +----v----+          +----v----+
   | L2 Work |          | L2 Work |          | L2 Work |
   +---------+          +---------+          +---------+
        |                    |                    |
        +--------------------+--------------------+
                             |
                   [ message bus ]
                             |
             +---------------v---------------+
             |  L3 monitors + audit sink      |
             +-------------------------------+
```

Four properties do most of the work:

1. A **single envelope** for every message.
2. **One approval point** for anything irreversible.
3. **Tiered memory** with procedural lessons separate from facts.
4. **A verifier** that measures the outcome instead of trusting the report.

---

_See [governance/POLICY.md](../governance/POLICY.md) for what these systems do to
control themselves, and [registry/CATALOG.csv](../registry/CATALOG.csv) for the data._
