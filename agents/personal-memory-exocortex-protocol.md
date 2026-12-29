# Personal Memory Exocortex Protocol

> A design for using an LLM as the processor over personal memory, reframing memory as a state vector (probability distribution) rather than a history database, plus a follow-on 5-agent swarm that runs the same model against real-time real estate data. Memory logs are chunked into week-sized slices, embedded, and folded into a weighted 'state vector' with 0.95-per-week time decay; the LLM is then used for anomaly detection against stated principles, synthetic counterfactual generation, bias calibration, trajectory prediction, error correction, and compression. The swarm variant pipes feeds through Ingestor, State Encoder, Anomaly, Simulation, and Executor agents on a T+0 to T+16 minute cadence.

| | |
|---|---|
| **Category** | personal |
| **Maturity** | concept |
| **Named agents** | 5 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Ingestor** | Data acquisition and normalization agent; deduplicates, timestamps, and flags data quality with confidence scores, with no interpretation. | Zillow API, county record changes, Google Maps traffic, local news RSS, Reddit neighborhood threads, interest rate futures (10+ real-time feeds; stated as inputs) |
| **State Encoder** | Updates the memory state vector (MSV) and logs a surprise score per event. | not specified |
| **Anomaly agents** | Scan the MSV to produce filtered opportunity candidates and detect deviations from stated principles. | not specified |
| **Simulation agents** | Run 10k trajectories on the top 3 candidates / generate synthetic counterfactuals and trajectory divergences. | not specified |
| **Executor** | Checks whether an opportunity exceeds the confidence threshold (85%) and risk budget, then sends the prioritized alert with a pre-filled action package. | not specified |

## Architecture

Exocortex Protocol: LLM-as-processor over a Memory State Vector (MSV); embedding-based weekly chunking with time-decay weighting; described multi-agent ingestion-to-execution pipeline (Ingestor -> State Encoder -> Anomaly agents -> Simulation agents -> Executor). No named libraries or actual code/config in the file.

## Governance

- The Executor only acts on opportunities that exceed an 85% confidence threshold.
- The Executor also checks opportunities against a risk budget before alerting.
- A human reviews the pipeline output once daily, with auto-execute only if the user explicitly enables it.
- Alerts are sent as a prioritized message with a pre-filled action package rather than executed silently.
- Raw memory text is discarded after 90 days unless tagged #permanent, a data-retention rule.
- Ingestor output carries data-quality flags and confidence scores so downstream agents can filter.

## Implementation

This system has a runnable implementation:
[`atlas/systems/personal_memory_exocortex_protocol.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/personal_memory_exocortex_protocol.py)
in atlas-orchestrator, reachable from an install as
`atlas systems personal-memory-exocortex-protocol --run`. It runs offline, with
no API key and no dependencies.

**All six governance rules above are enforced by a mechanism.**

The personal half of the page is a program of its own, `recollect`, with
[a guide](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/docs/recollect.md).
It reads the files in which ChatGPT, Claude and DeepSeek give people their own
chats, keeps them on that person's computer, and finds things in them: for the
person, and for the AI apps that they use now.

The five agents of the swarm run on a made-up property market. They fold each
week into a state in which every week that goes by takes a twentieth from what
was there, and say how far each event lies from it. Ten thousand paths of a
price say how likely it is to rise, and are too sure of themselves: what they
put above 85% came true 84% of the time in markets that they had not seen,
though they said 94% on average. So the confidence that has to exceed 85% is
what earlier odds of that size were worth, and then it was right 94% of the
time.

No language model is asked. None reads the memory for its owner's biases: the
state says what is new and what is gone, and what that means is left to the
person. No feed and no order is real.

## Sources

| Conversation | Date |
|---|---|
| Personal Memory Usage Model With Llm | 2026-06-01 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
