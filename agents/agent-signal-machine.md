# Agent Signal Machine

> A Python/Click CLI and daemon that connects to web-based agents through YAML-configured HTTP connectors and 'defaults' (resets) their actions by sending DEFAULT, STOP, START, RESET or custom signals, including via OS signals such as SIGUSR1/SIGUSR2/SIGHUP mapped to agent actions.

| | |
|---|---|
| **Category** | orchestration |
| **Maturity** | specified |
| **Named agents** | 3 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **weather-bot** | Example configured HTTP agent connector at http://localhost:8000/control that receives signals via a custom 'command' field. | not specified |
| **news-aggregator** | Example configured HTTP agent connector at http://localhost:8080/api/reset that receives signals via POST. | not specified |
| **recommendation-engine** | Example configured HTTP agent connector at http://localhost:9000/signal that receives signals via POST. | not specified |

## Architecture

Custom Python CLI architecture: Click command group (list/send/default/daemon) over an abstract BaseAgent with an HttpAgent implementation, YAML config loading via PyYAML, requests for HTTP calls, and a daemon mode with OS signal mapping; installable package with setup.py.

## Governance

- STOP signal, also bound to SIGUSR2 in the daemon, acts as a kill switch that halts agent actions.
- Only agents explicitly declared in the YAML config can be signaled; unknown agent types raise ValueError and are refused.
- SIGHUP reloads the config and sends RESET, keeping the daemon aligned with the reviewed config file.
- Outbound HTTP calls are bounded by a 5-second timeout and failures are returned as error dicts instead of raised.

## Sources

| Conversation | Date |
|---|---|
| Agent Signal Machine Cli Tool | 2026-05-31 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
