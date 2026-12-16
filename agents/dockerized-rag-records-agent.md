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

## Implementation

This system has a runnable implementation:
[`atlas/systems/dockerized_rag_records_agent.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/dockerized_rag_records_agent.py)
in atlas-orchestrator, reachable from an install as
`atlas systems dockerized-rag-records-agent --run`. It runs offline, with
no API key and no dependencies.

**All five governance rules above are enforced by a mechanism.** The run
prints three years of procurement records as PDF tables, with the mess
public PDFs carry, reads them back and loads 1,260 records into SQLite.
Every loaded record is compared with the record its PDF printed, and none
differs.

Camelot and pandas are replaced by a standard-library PDF reader that places
each piece of text by its position, and a cleaning step. llama_index and
Flask are replaced by an agent that speaks the OpenAI tools protocol and a
plain HTTP server keeping the `/query` endpoint. Docker is not built. None
of these is the page's stack, and each is stated as a substitution.

The LLM is a scripted stand-in on localhost, and several of its answers
are wrong on purpose. It invents a column, misspells a department, proposes
a DELETE, ignores the forced tool, and, left to choose, answers a records
question with a figure it made up. Each rule is shown catching the mistake
it exists for.

The page leaves "result sanity checks" undefined, so the implementation
defines them. They flag an empty result, a compared value no record holds
(naming the closest stored value), and a column empty in every returned row.

## Sources

| Conversation | Date |
|---|---|
| Pdf To Rag Docker | 2026-09-22 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
