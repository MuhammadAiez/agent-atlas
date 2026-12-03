# AI Care Companion

> Privacy-first, hybrid edge-cloud agentic care companion for aging-in-place. An edge hub (Raspberry Pi 5 / Jetson Orin Nano) fuses mmWave radar, mic/speaker and optional BLE wearable for local fall/inactivity detection, wake word and offline alarm, while the cloud layer runs a LangGraph orchestrator of five care agents over NATS/TimescaleDB/Qdrant with consent, audit and alert services. Detection stays on-device; raw audio is discarded after STT unless consented.

| | |
|---|---|
| **Category** | personal |
| **Maturity** | partial |
| **Named agents** | 5 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Companion Agent** | Voice companion that runs proactive check-ins, reminders and long-term-memory conversation with the older adult. | not specified |
| **Risk/Anomaly Agent** | Predictive anomaly detection over fused sensor state; triggers proactive companion check-ins on inactivity and escalates fall/inactivity risk. | not specified |
| **Medication Agent** | Reminds the user to take medication at scheduled times, confirms adherence, and offers to notify a caregiver on side effects or interaction questions while stating it is not a doctor. | not specified |
| **Caregiver Summary Agent** | Answers caregiver dashboard queries with a concise 3-bullet context summary and no raw audio. | not specified |
| **Escalation Agent** | Handles human escalation, routing alerts to caregivers via SMS, push or voice call when risk or fall events occur. | not specified |

## Architecture

Hybrid edge-cloud, event-driven architecture: local edge inference with MQTT store-and-forward into a cloud platform, with a LangGraph agent orchestrator and LLM Gateway; named stack includes NATS/Kafka, TimescaleDB, Qdrant/pgvector, MQTT, ONNX Runtime/TensorFlow Lite/llama.cpp/MLC for local models, and a docker-compose deployment.

## Governance

- Granular, revocable consent is enforced by a dedicated Consent Service and recorded in the audit log.
- Cloud platform actions are written to an audit log.
- Human approval is required for any refill or medication order action.
- Human escalation to a caregiver is a non-negotiable on risk/fall events, with caregiver acknowledgement of alerts.
- The medication agent may only use the approved medication database.
- Raw audio is discarded after speech-to-text unless the user opts in to keep a specific clip.
- Raw radar data is retained only as features, not waveforms, after 72 hours.
- Edge-side encryption and a consent cache protect data at rest, with encrypted summaries in object storage.

## Sources

| Conversation | Date |
|---|---|
| Ai Care Companion Architecture | 2026-10-04 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
