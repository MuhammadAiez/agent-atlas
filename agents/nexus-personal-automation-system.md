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

## Implementation

This system has a runnable implementation:
[`atlas/systems/nexus_personal_automation_system.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/nexus_personal_automation_system.py)
in atlas-orchestrator, reachable from an install as
`atlas systems nexus-personal-automation-system --run`. It runs offline, with
no API key and no dependencies. The same module also works on a real inbox:
`--home <folder> init` writes the config folder and user files described
above, and `curate`, `show`, `confirm` and `undo` use them.

**All eight governance rules above are enforced by a mechanism.** The agent's
connection to the mail server can send only a short list of commands, none of
which changes anything. A conversation with a contact marked sensitive is
sealed, with every reply in its thread, and never fetched. The run's model
obeys a message that tells it to read a sealed mail, forward it and delete the
evidence, and gets none of the three.

The words 'urgent' and 'financial' are found by code, even when markup or
invisible characters split them. What would be done is written to `outputs/`,
and a person confirms that exact text by a code made from it. Each step
records the value it replaces before it acts, so it can be undone, and a crash
part way is put right at the next start. The switch in `agents.yaml` has to be
`true` or `false`, because `off` is only text to some YAML readers.

Mail is read over IMAP, which Gmail also speaks. It was tested against
Dovecot, and not against Gmail or a real model: the run's model is scripted,
and wrong on purpose. n8n and Docker are not used. Flows are run by the module
itself, and its HTTP organ is a thread on loopback. Hard rules written in
USER.md reach the model as text, and nothing else enforces those.

## Sources

| Conversation | Date |
|---|---|
| Nexus Automation Blueprint | 2026-08-10 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
