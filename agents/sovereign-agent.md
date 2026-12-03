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

## Sources

| Conversation | Date |
|---|---|
| Implant | 2026-10-03 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
