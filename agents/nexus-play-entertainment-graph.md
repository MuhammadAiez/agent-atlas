# Nexus Play Entertainment Graph

> Blueprint for a single entertainment app in which puzzles, mini-games, virtual rooms and live agents are chained end-to-end through a shared Node/Edge activity graph. The differentiator is a developer-facing Agent Runtime (WASM agents plugged in via OpenClaw) with revenue share, leverage tokens and trademark co-branding, backed by a Rust realtime gateway, Go orchestrator, ClickHouse event stream and nightly ML reweighting of the graph.

| | |
|---|---|
| **Category** | content |
| **Maturity** | partial |
| **Named agents** | 4 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Orchestrator** | Bridges the session graph: matches users to activities, walks the Node/Edge graph, validates signed client results, advances edges, and picks the lowest-carbon region per session. | electricityMap API |
| **Agent Runtime** | Rust service that hosts third-party agent modules as sandboxed WASM (Wasmtime/WASI) with fuel-metered execution and returns signed WASM to clients. | Wasmtime/WASI runtime |
| **OpenClaw Agent** | Developer-supplied WASM agent hosted inside a virtual room that observes room events via the event bus and triggers reward edges that unlock new puzzles. | agent scopes: read_graph, emit_reward, unlock_node, send_room_message, trigger_agent |
| **ML Service** | Python FastAPI + PyTorch service that retrains the ranking model from ClickHouse event data and reweights the activity graph nightly. | FastAPI, PyTorch, ClickHouse |

## Architecture

Node/Edge activity-graph orchestration with a WASM-sandboxed agent runtime; TypeScript (React Native, SvelteKit) clients, Rust Tokio/Axum realtime gateway, Go orchestrator, NestJS core API, Wasmtime/WASI agents, WebRTC mesh/SFU rooms, NATS/Kafka event bus, ClickHouse analytics, Python FastAPI/PyTorch ML, Pulumi + Helm infrastructure.

## Governance

- Agents run only as sandboxed WASM modules in Wasmtime with fuel-metered execution, so they cannot spin idle VMs.
- Each AgentNode declares explicit scopes (read_graph, emit_reward, unlock_node, send_room_message, trigger_agent) enforced as least privilege.
- The orchestrator validates client-emitted signed results before advancing the graph and hands clients signed WASM plus room tokens.
- JWT authentication and rate limiting sit at the edge/API gateway, and the realtime gateway issues room tokens for session access.
- All activity events are routed to ClickHouse, forming an auditable event log used for nightly retraining and graph reweighting.
- Agent-triggered purchases are split 70/30 for developers and tracked on-chain or in a ledger.
- Scheduling policy selects the lowest-carbon region per session via the electricityMap API.
- A Certified Agent collective mark program gates developer co-branding under the 'Nexus Play Certified: <AgentName>' sub-mark.

## Implementation

This system has a runnable implementation:
[`atlas/systems/nexus_play_entertainment_graph.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/nexus_play_entertainment_graph.py)
in atlas-orchestrator, reachable from an install as
`atlas systems nexus-play-entertainment-graph --run`. It runs offline, with
no API key and no dependencies.

**All eight governance rules above are enforced by a mechanism.** Players
are clients over loopback HTTP. They authenticate with HS256 JWTs and are
rate limited at the edge. They walk a graph of puzzles, mini-games and a
room by reporting signed results, and the orchestrator checks each result
before the graph moves. A forged result, a replayed nonce or a result for
another node leaves the session where it was.

Developers' agents are real WebAssembly modules, written byte by byte and
run in the standard-library sandbox `atlas.wasm`. Node.js's engine runs the
same modules in the tests. An agent is offered only the host functions of
the scopes it declares, and is refused if it imports anything else, WASI
included, or declares a scope it never uses. It runs only inside one room
event, on that event's fuel. An agent that never returns is stopped at its
fuel, and the room carries on. When the third puzzle is solved, the
certified `hint_bot` opens the locked vault through its reward edge.

Every activity goes into a hash-chained event log that stands in for
ClickHouse, and the nightly job retrains from that log alone. It refuses a
tampered log. A purchase counts only if the log holds the agent's offer, and
it is split 70/30 to the cent in a double-entry ledger. Each session goes to
the region with the cleanest grid, read from a loopback server that speaks
electricityMap's API. Only certified agents may use the "Nexus Play
Certified: <AgentName>" mark, each only as its own, and only while it runs
the module that was certified.

HMAC stands in for public-key signatures, which the standard library lacks.
The clients, the WebRTC mesh, the infrastructure, leverage tokens, on-chain
settlement and the trademark filing are not built, and nothing calls the
real electricityMap API.

## Sources

| Conversation | Date |
|---|---|
| Entertainment App Blueprint | 2026-09-19 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
