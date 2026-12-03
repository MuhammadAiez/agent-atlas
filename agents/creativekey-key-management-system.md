# CreativeKey Key Management System

> An open-source key generation and validation system for creative environments, built as a C core library (license types, feature flags, time-based validation, hardware binding) plus a full-stack platform: a Node.js/Express REST API, a SQLite schema for agents, key sources, raw and processed keys, and metrics, a WebSocket feed, and a web dashboard. An agent network registers with the platform, sends heartbeats with collection metrics, and submits keys harvested from web/API/database/stream sources for validation and processing.

| | |
|---|---|
| **Category** | developer-tools |
| **Maturity** | specified |
| **Named agents** | 1 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Agent Client** | Distributed client (C/Python agent network) that registers with the platform using an agent name/type/version, sends heartbeats with collected/validated/generated key metrics, and submits keys gathered from configured sources. | not specified |

## Architecture

Full-stack agent-based architecture: C core library for key generation/validation (magic header, key version, feature bitmask, salt/hash) with a Node.js + Express backend, WebSocket (ws) real-time broadcast, and SQLite persistence; named libraries: express, cors, sqlite3, bcryptjs, jsonwebtoken, ws, crypto, axios, node-cron.

## Governance

- Agent and statistics API endpoints require JWT bearer authentication via authenticateToken middleware.
- Each agent is issued a unique 32-byte random API key at registration (api_key column constrained UNIQUE).
- Passwords are hashed with bcryptjs rather than stored in plaintext.
- Unique key_hash constraints on raw_keys reject duplicate submitted keys.
- Agent records carry a status field allowing an agent to be marked inactive and excluded from active-agent counts.
- License keys use time-based validation and hardware binding to enforce feature entitlements.

## Sources

| Conversation | Date |
|---|---|
| Open Source Creative Key System In C | 2026-06-01 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
