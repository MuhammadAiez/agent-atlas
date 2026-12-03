# AgentGate

> AgentGate is a proposed local-first firewall, scanner, and tamper-evident audit log for MCP / AI-agent tool calls. The MVP is a TypeScript/Node CLI with five commands (scan, proxy, policy, report, test): it discovers Claude Desktop, Cursor, and VS Code MCP configs, labels risky tools and reachable secrets, and fronts MCP servers with a stdio JSON-RPC proxy that enforces deterministic YAML allow/deny/redact rules and writes a hash-chained JSONL audit log. It also generates a static HTML audit report and runs golden-fixture policy tests. The plan targets a one-command npx demo under 60 seconds and a launch vetting repository-of-the-day attention without claiming an official tag.

| | |
|---|---|
| **Category** | security |
| **Maturity** | specified |
| **Named agents** | 0 |
| **Confidence** | high |

## Agents

_No individually named agents were defined in the source; this conversation describes a capability rather than a roster._

## Architecture

Local-first Node/TypeScript CLI monorepo (pnpm workspaces) acting as a stdio JSON-RPC MCP proxy in front of child MCP servers, with a deterministic YAML policy engine, zod schema validation, secret redaction layer, hash-chained JSONL audit writer, and static HTML report generator; named libraries: commander, zod, yaml, vitest, tsup, Node 20+.

## Governance

- Default-deny policy with an explicit fail-closed option so unmatched tool calls are blocked rather than allowed.
- Deterministic YAML rules by server/tool/resource with prioritized actions (allow, deny, redact, log) and stated reasons.
- Deterministic policy fixture tests via `agentgate test policy.yaml` so decisions are reproducible golden cases.
- Secret redaction before any disk write, so raw tokens are never logged.
- Tamper-evident audit log using JSONL entries with prev_hash/hash chaining and a verify path.
- Strict JSON-RPC validation with maximum message size and timeouts at the proxy framer.
- No shell interpolation, safe path resolution, and symlink/path traversal checks.
- Supply-chain hardening: dependency pinning, SBOM, npm audit/Dependabot, and signed release checksums.
- Fuzz tests for the parser and policy engine plus cross-platform tests on macOS, Linux, and Windows.
- Local-first with no telemetry and no cloud dependency.

## Sources

| Conversation | Date |
|---|---|
| Agentgate Mvp Plan | 2026-11-08 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
