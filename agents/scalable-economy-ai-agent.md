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

## Implementation

This system has a runnable implementation:
[`atlas/systems/scalable_economy_ai_agent.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/scalable_economy_ai_agent.py)
in atlas-orchestrator, reachable from an install as
`atlas systems scalable-economy-ai-agent --run`. It runs offline, with no API
key and no dependencies.

**All four governance rules above are enforced by a mechanism.** Two of them
are written as instructions to a model, and a model can ignore an
instruction. So the prompt still states each rule, and code holds the reply to
it. The run uses a stand-in model that is wrong on purpose.

Code the model writes is read before it runs. It is refused if it imports
anything but pandas and numpy, prints, reads a file or never sets `answer`.
The rest runs in a confined process with a time limit, and the model is told
what was wrong. A rewrite is returned only if it holds the same numbers and
dates as the source, by value: "$1.25 million" is `$1,250,000`, and a rounded
figure, a moved date or an invented "3x quicker" is refused. What is said
about a figure is not checked, so "rose 4%" and "fell 4%" count as the same.

The API key comes from the environment or a private `.env` file. The server
does not start without one, or if its own source holds a credential. The
skills are MCP tools with schemas written from the functions' types. The
client sends no call the server did not advertise, and the server refuses one
from a client that does.

The same command serves the two skills over any CSV file, to any MCP client.
MCP, pandas, numpy and python-dotenv are replaced by small standard-library
versions, checked against the originals. OpenAI's own service has not been
called. The other automations the page mentions without naming, and the SaaS
product, are not built.

## Sources

| Conversation | Date |
|---|---|
| Ai Skills For Every Economy Scale | 2026-07-25 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
