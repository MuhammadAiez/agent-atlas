# Sovereign Agent

> A chat that produced from-scratch, publication-grade Rust engineering manuals for RNN (with LSTM/GRU extensions), GCN, CNN, FNN and SNN models, then consolidated the knowledge into 'sovereign_agent': a zero-dependency, memory-safe, self-evolving, policy-governed agent crate with polled sources, attention/top-k sampling, a SPIM brain, a confidence-weighted belief graph, softmax policy selection with reward, and skill/hook registries behind capability grants. The user's prompts also ask to 'implant' all accumulated knowledge into the system and to build a reverse-engineering/self-improvement layer that re-engineers the system in real time.

| | |
|---|---|
| **Category** | orchestration |
| **Maturity** | specified |
| **Named agents** | 1 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Sovereign Agent** | Self-evolving, memory-driven, policy-governed agent ('Sovereign-1') that polls multiple sources, samples with attention, recalls from a belief graph, and selects actions through a softmax policy | Sources polled via poll() (dvs, logs, sensor synthetic sources); Samplers (UniformSampler, PrioritySampler; attention and top-k); Skills (Align with 'inspect' capability, TrainRnn/TrainGnn/TrainSnn with 'train', Refactor, Test, Deploy with 'deploy'); Hooks (ConsoleHook, MetricsHook) |

## Architecture

Rust crate 'sovereign_agent' (Cargo edition 2021, lib + 'sovereign' binary, zero external dependencies): sources polled via poll() feeding a Sampler (attention, top-k) into a SPIM brain (encode, recall, forget, consolidate) linked to a belief graph (nodes, edges, confidence) and a softmax policy (selection, reward); skill registry, hook system and capability-granted governance. The neural-net manuals are from-scratch Rust implementations (deterministic LCG RNG, row-major Matrix, manual BPTT/backward passes, gradient checks) with deployment via SafeTensors, ONNX, Burn/Candle and wasm32-unknown-unknown.

## Governance

- Capability grants such as agent.grant("inspect") form an explicit governance boundary, with a dedicated Denied error variant.
- Skills are registered with optional capability scopes (inspect, train, deploy) that gate their use.
- Action selection is mediated by a softmax policy over the belief graph with reward feedback.
- A MetricsHook records per-event counts in a shared map for observability.
- No unsafe code and zero external dependencies make the agent memory-safe and auditable.
- A deterministic, seedable LCG makes runs reproducible for audit.
- Deployment guidance targets wasm32-unknown-unknown/WebAssembly for sandboxed execution.

## Implementation

This system has a runnable implementation:
[`atlas/systems/sovereign_agent.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/sovereign_agent.py)
in atlas-orchestrator, reachable from an install as
`atlas systems sovereign-agent --run`. It runs offline, with no API key and
no dependencies.

**All seven governance rules above are enforced by a mechanism.** Over 48
ticks the agent polls three synthetic sources, keeps the most salient events,
consolidates them into its belief graph, and chooses every action through its
softmax policy. Deploy is denied until the deploy grant arrives, and then
runs. The run replays its journal from the recorded seed to the same digest.

The models train from scratch with their gradients checked against finite
differences: a graph network, an Elman RNN and a spiking reservoir. Deploy
compiles the trained graph network to a real WebAssembly module with no
imports. A sandbox computes the same logits as the Python model, bit for bit,
and Node.js's WebAssembly engine agrees in the tests.

Python replaces Rust, so the compiler's guarantees become an audit. Before
the agent starts, every module it imports is read and checked for raw memory
access, code built from text and third-party imports. Every skill and plugin
is checked the same way before it registers. Agent code may not draw chance
from anywhere but the seeded LCG. The run offers five hostile plugins, and
each is refused for its reason before any of its code runs.

The CNN and FNN manuals, the LSTM and GRU extensions, SafeTensors, ONNX,
Burn, Candle and real-time re-engineering of the agent's own source are not
built. Refactor tunes the policy, and plugins are the only way new code
reaches the agent.

## Sources

| Conversation | Date |
|---|---|
| Implant | 2026-10-03 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
