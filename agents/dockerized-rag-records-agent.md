# Dockerized RAG Records Agent

> A Docker-packaged records retrieval system that ingests messy public PDFs with a Camelot/pandas Python pipeline, loads the cleaned tables into a local SQLite database, and exposes an autonomous RAG chatbot agent through a Flask API. The agent follows the agentic-RAG 'LLM as function caller' pattern, exposing a single sql_query tool (llama_index FunctionAgent/FunctionTool) so user questions are mapped to SQL over the records database, with the article claiming retrieval time drops from 10-15 minutes to under a minute.

| | |
|---|---|
| **Category** | research |
| **Maturity** | specified |
| **Named agents** | 2 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **RAG chatbot agent** | Autonomous agent that turns natural-language user questions into SQL queries against the SQLite records database and returns results through the /query endpoint. | sql_query (llama_index FunctionTool wrapping query_database); LLM API |
| **enterprise records query assistant** | System-prompt persona that instructs the LLM to convert user questions into SQL queries over the record tables. | sql_query (llama_index FunctionTool wrapping query_database) |

## Architecture

Agentic RAG with LLM-as-function-caller: llama_index FunctionAgent + FunctionTool over a Flask REST API and SQLite, Python PDF ingestion via camelot-py and pandas, packaged with Docker/docker-compose.

## Governance

- Read-only SQL enforcement: only SELECT statements are allowed, and INSERT/UPDATE/DELETE/DROP/ALTER/CREATE/TRUNCATE/REPLACE/ATTACH/DETACH keywords are rejected at the code layer rather than left to the LLM's judgment.
- Row cap of 500 (max_rows) on returned rows to prevent memory blowup from generated queries.
- SQL execution happens in the Python layer, so the LLM never generates directly executable SQL.
- SQL syntax validation and result sanity checks are added inside the query_database tool to catch hallucinated SQL.
- Deterministic code-layer routing of tool invocation, judging intent at the code layer and forcing the matching tool instead of relying on the LLM to decide.

## Sources

| Conversation | Date |
|---|---|
| Pdf To Rag Docker | 2026-09-22 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
