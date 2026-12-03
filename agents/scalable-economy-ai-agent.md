# Scalable Economy AI Agent

> A multi-tool Python AI agent that packages economy-scale business skills (hyper-personalized narrative translation, conversational data forensics over tabular data, and related Micro/Meso/Macro/Mega automations) behind OpenAI tool-calling, then exposes the same skills as MCP tools via a FastMCP server so a stdio MCP client agent can discover and route natural-language requests to them. Ships as runnable prototypes: scalable_ai_agent.py, mcp_server.py, and mcp_client.py, with ambitions toward a multi-tenant SaaS product and a GitHub-ready open-source release.

| | |
|---|---|
| **Category** | developer-tools |
| **Maturity** | specified |
| **Named agents** | 4 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **MCPAgent** | Orchestrator client that connects to the MCP server over stdio, loads its tool schemas, converts them into OpenAI function definitions, and routes a user prompt to the correct tool. | OpenAI chat completions API, MCP ClientSession, MCP stdio_client, MCP tool inputSchema-to-function-schema conversion, asyncio |
| **DataForensicsEngine** | Conversational data-forensics engine holding a dataframe; it asks the model to write safe pandas code that answers a natural-language question and stores the result in an `answer` variable. | pandas, numpy, OpenAI chat completions (gpt-4o-mini) |
| **Master copywriter** | Persona used by skill_narrative_translation to rewrite text for a target audience in a requested tone while preserving all factual numbers and dates. | OpenAI chat completions (gpt-4o-mini) |
| **Pandas expert** | Persona that generates the pandas/numpy code answering a question about the dataframe's columns and aggregation rules. | pandas, numpy, OpenAI chat completions |

## Architecture

OpenAI function/tool-calling agent loop with skill functions registered as tools; Model Context Protocol (FastMCP) server exposing the same skills as MCP tools, consumed by an async stdio MCP ClientSession; Python stack using openai, pandas, numpy, scipy (cdist), scikit-learn (IsolationForest), and python-dotenv for configuration.

## Governance

- Generated data-forensics code is constrained by prompt to use only pandas/numpy, store the result in an `answer` variable, and print nothing else.
- Narrative translation is required to preserve all factual numbers and dates in the source text.
- The OpenAI API key is loaded from the environment/.env rather than embedded in code, and setup sets OPENAI_API_KEY as an env var.
- MCP tools are declared with explicit JSON input schemas via FastMCP, so the client only sees and calls advertised tool definitions.

## Sources

| Conversation | Date |
|---|---|
| Ai Skills For Every Economy Scale | 2026-07-25 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
