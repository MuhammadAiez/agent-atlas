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

## Implementation

This system has a runnable implementation:
[`atlas/systems/agentgate.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/agentgate.py)
in atlas-orchestrator, reachable from an install as
`atlas systems agentgate --run`. It runs offline, with no API key and no
dependencies. The same module works on real servers, with the page's five
commands: `scan`, `proxy`, `policy`, `report` and `test`. It adds `wrap`,
`verify` and `release`. For somebody who writes no policies there is
[a guide with pictures](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/docs/agentgate.md):
`agentgate on` puts the gate in front of the servers that Claude Desktop,
Cursor, VS Code and Claude Code start, with a ready-made policy, and
`agentgate off` gives each app its file back.

**All ten governance rules above are enforced by a mechanism.** The proxy
stands where an MCP server would and starts the real one behind it. Each
message is parsed, judged by the policy, written to the log and only then
passed on, as the gate understood it and never as the bytes that came. A
message that two programs could read differently is refused. So is a path that
climbs, follows a link out, or is relative to a folder that the policy does not
name. The official filesystem server takes relative paths from its own first
folder, which is how that last rule was found.

The log shows where a line was changed, moved or taken out. It cannot show by
itself that lines were cut off the end, so `verify` prints a hash to keep
somewhere else. Credentials are taken out of every entry before it is written.
Once the server is running, the gate's own process cannot open a connection or
start a program.

The supply-chain rule is kept for atlas-orchestrator's own releases. Its
publish workflow stops unless every build tool and action is pinned, Dependabot
watches them, and the upload is signed. An SBOM and the checksums go out with
each release.

It is written in Python and not TypeScript, so there is no npm package. It was
run between the official MCP SDK's client and the official filesystem and
everything servers. It was also run inside Claude Code, which called tools
through it at the word of a scripted stand-in for the model, and not inside
Claude Desktop, Cursor or VS Code. Servers reached over HTTP are reported by the scanner and not fronted by the proxy.

## Sources

| Conversation | Date |
|---|---|
| Agentgate Mvp Plan | 2026-11-08 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
