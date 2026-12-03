# Sovereign Kernel Skills Agent

> A single self-evolving autonomous agent (sovereign.py) built around a batch of ~100 structured kernel-development skills (KRN-001..KRN-100) covering bootloaders, memory management, cross-compilation, DMA, cgroups and OOM handling. Each skill follows a fixed eight-field frame (context, task, execution, reversing, structure layout, efficiency, failure modes). The agent is organized as a hierarchical yet decentralized architecture with layers for SKILLS, TOOLS, PROMPTS, RESOURCES and MEMORY, and runs a PERCEIVE -> INTERPRET -> DECIDE -> ACT -> REFLECT loop in which named roles (Governess, memory/graph choice, Tools + Professional, Debugger + Competitive) act at each stage. It is intended to generate real-time problem-solving kernels for industries and enterprises without human intervention.

| | |
|---|---|
| **Category** | developer-tools |
| **Maturity** | partial |
| **Named agents** | 6 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Sovereign** | The single self-evolving autonomous agent that owns the perceive-decide-act loop, skills, tools and memory, and operates without human intervention. | not specified |
| **Dreamer** | One of the agent's enumerated abilities/personas for generative, exploratory ideation. | not specified |
| **Governess** | Acts at the INTERPRET stage and as an internal governor/self-consultancy role that constrains and validates the agent's behavior. | not specified |
| **Debugger** | Acts at the REFLECT stage, inspecting and diagnosing the agent's own execution. | not specified |
| **Professional** | Acts at the ACT stage alongside the tools layer to carry out work to a professional standard. | not specified |
| **Competitive** | Acts at the REFLECT stage with the Debugger, competing/serving as an adversarial check on the agent's own output. | not specified |

## Architecture

Hierarchical (centralized and decentralized variants) architecture with an explicit PERCEIVE -> INTERPRET -> DECIDE -> ACT -> REFLECT agent loop, a five-layer stack of SKILLS / TOOLS / PROMPTS / RESOURCES / MEMORY, a declarative skill frame (SKILL_ID, CONTEXT, TASK, EXECUTION, REVERSING, STRUCTURE_LAYOUT, EFFICIENCY, FAILURE_MODES), a 4-tier memory (episodic, semantic triple-store, procedural, working), and a tool registry implemented as a Python @tool decorator with dataclasses (Budget, Memory, ToolResult) in sovereign.py.

## Governance

- A Budget dataclass caps time_ms, tokens and risk level, charging spent time/tokens per call and refusing work once limits are exceeded.
- Every tool call returns a ReversalHandle field so actions can be undone.
- The agent is required to satisfy falsification (t2.falsify) by searching for counterexamples before a claim is accepted.
- The Governess role governs interpretation and self-consultancy before decisions are acted on.

## Sources

| Conversation | Date |
|---|---|
| Sovereign K | 2026-09-20 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
