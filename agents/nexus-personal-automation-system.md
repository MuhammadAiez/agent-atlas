# Nexus Personal Automation System

> Nexus is a blueprint for a 'sovereign intelligence system' that acts as a supervised personal automation team rather than a passive trigger tool or chatbot. It is organized as a six-layer biological stack (cells, tissues, organs, organ systems, business processes, intelligence) under a declarative config directory (system.yaml, agents.yaml, flows.yaml, triggers.yaml, engine.yaml) plus per-user profile files (USER.md, VOICE.md, CONTACTS.md, SCHEDULING.md). Only one concrete agent is defined, an email_curator that reads the inbox, summarizes important mail and files newsletters, with explicit handoff rules to a human.

| | |
|---|---|
| **Category** | personal |
| **Maturity** | partial |
| **Named agents** | 1 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **email_curator** | Email butler that scans the inbox, identifies important non-newsletter email, generates a one-line summary per important message, and files newsletters into a 'to-read' queue with a weekly digest. | gmail_read, summarizer |

## Architecture

Six-layer cell/tissue/organ/organ-system/business-process/intelligence architecture with declarative YAML agent and flow configuration, Python cell modules (file_cell.py, json_cell.py, http_cell.py, webhook_cell.py, transform_cell.py, validate_cell.py, email_cell.py, push_cell.py), Dockerized HTTP organs with openapi.yaml, n8n workflow organs, and a templated system-prompt generator loaded from per-user markdown profiles.

## Governance

- The email_curator hands off to a human when confidence drops below 0.7 or a message contains both 'urgent' and 'financial'.
- The agent is hard-restricted from sending email, deleting email, or accessing sensitive conversations.
- All outputs are written first to a staging /outputs/ area and executed only after human confirmation.
- Every task is classified into explicit states (dispatch, prep, yours, skip), including a 'Needs approval' state before execution.
- Operations touching sensitive categories must be handed to a human when confidence falls below a configured threshold.
- Every step is designed to be traceable and rollback-able for observability.
- Agents can be individually enabled or disabled via the enabled switch in config/agents.yaml.
- Per-user hard rules and forbidden actions are declared in users/[name]/USER.md and injected into the system prompt.

## Sources

| Conversation | Date |
|---|---|
| Nexus Automation Blueprint | 2026-08-10 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
