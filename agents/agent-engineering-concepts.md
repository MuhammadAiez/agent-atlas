# Agent Engineering Concepts

> A reference framework describing modern AI agents as layered cognitive architectures built from seven engineering disciplines: prompt engineering (role scaffolding, CoT/ToT/ReAct), context engineering (RAG with HyDE, multi-query, reranking, contextual compression), harness engineering (structured output parsing, fallbacks, circuit breakers), loop engineering (termination conditions, Reflexion critic loops), graph engineering (DAG/state-machine workflows with conditional edges and shared state), skills (schema-defined callable tools with semantic descriptions and cost/retry metadata), and hooks (pre-LLM and post-LLM interceptor middleware). The chat then derives versioned 'skills vaults' of programming capabilities (v2.0.0 SDLC full stack across Python, Go, Java, C, C++, C#, Rust, JS; v3.0.0-enterprise with compiler/linker/runtime/observability domains and IDs like PG-PL-COM-100) as JSON skill registries with input/output schemas, execution policies, failure modes, and hook interactions.

| | |
|---|---|
| **Category** | developer-tools |
| **Maturity** | partial |
| **Named agents** | 1 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **critic agent** | Evaluates the agent's generated output in a Reflexion double-call loop, injecting its critique back into the context and rerunning until the critic approves. | not specified |

## Architecture

Seven-layer agent architecture (prompt, context, harness, loop, graph, skills, hooks) treating the agent workflow as a directed state machine/DAG with nodes, conditional edges, and persistent shared memory; JSON Schema / Pydantic structured-output validation; RAG with HyDE, multi-query retrieval, and reranking; Tree-sitter AST parsing; LangGraph named as the graph-framework popularizer; Redis result caching; versioned JSON skills registries (vault v2.0.0 SDLC, v3.0.0-enterprise) with skill_id schemas.

## Governance

- Pre-execution hook on the SQL skill rejects any query containing DROP or ALTER and refuses queries whose EXPLAIN row estimate exceeds 100k.
- The SQL skill is restricted to SELECT-only reads of the production warehouse, with mutations explicitly forbidden in its description.
- Every skill call carries an execution timeout (15000 ms) and a bounded ExponentialBackoff retry policy of at most 3 tries.
- Per-call cost is tracked in the skill metadata (cost_per_call_usd) to meter spend.
- Query hashes are logged for audit after each execution, and results are cached in Redis with a 300s TTL.
- Pre-LLM hooks censor input, redact PII, and rewrite ambiguous user queries before they reach the API.
- Post-LLM hooks parse and validate output for safety, sentiment, and policy compliance before release.
- Harnesses use circuit breakers and fallback routing to a smaller model when a primary model fails or times out.
- Termination conditions such as max_iterations and confidence thresholds bound agent loops.
- Graph nodes can be human-in-the-loop approval screens, and the vault includes sandboxed/hypervisor execution and supply-chain policy enforcement domains.

## Sources

| Conversation | Date |
|---|---|
| Agent Engineering Concepts | 2026-08-02 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
