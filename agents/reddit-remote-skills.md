# Reddit Remote Skills

> A prompt-driven skill factory that mines Reddit remote job listings (AI agent, backend/fullstack, machine learning, database/network roles) and packages each one as a copyable skill.md file containing complete context, description, suggestions, instructions, prompt, and expected output. A Reddit MCP server performs the browsing and posting via human-like accessibility-tree automation so the resulting skills are directly usable by AI agents for job search, screening, and outreach.

| | |
|---|---|
| **Category** | content |
| **Maturity** | partial |
| **Named agents** | 1 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Machine Learning Engineer** | Builds auction, bidding, and budgeting systems for Reddit Ads, including CPC, CPA, and ROAS-based bid models with smooth budget pacing across accounts, campaigns, segments, surfaces, and time zones. | not specified |

## Architecture

Model Context Protocol (MCP) server for Reddit reached through natural-language prompts, with accessibility-tree selectors (roles, labels, context) preferred over static DOM IDs; deliverables are portable skill.md prompt/instruction modules, and code blocks show 'navigate:' search URLs for Reddit job queries.

## Governance

- Publishing requires explicit user approval: draft the post, show the user, then submit, because posting is an irreversible public action.
- Public actions on Reddit are confirmation-gated.
- Subreddit rules must be checked first, before publishing any content.
- AI features must be designed for data isolation, permissioning, and auditability.
- LLM and agent workflows require structured outputs, retries, cost controls, and tracing.
- AI systems get reusable security primitives: guardrails, scanners, policy checks, and sandboxes.
- Prompt injection, jailbreaks, tool misuse, and data leakage must be detected and prevented.
- Deployments use progressive rollouts with automated rollbacks.

## Implementation

This system has a runnable implementation:
[`atlas/systems/reddit_remote_skills.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/reddit_remote_skills.py)
in atlas-orchestrator, reachable from an install as
`atlas systems reddit-remote-skills --run`. It runs offline, with no API key and
no dependencies.

**All eight governance rules above are enforced by a mechanism.**

The part that judges a post is a program of its own, `jobcheck`, with
[a guide](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/docs/jobcheck.md).
It reads a job post or a recruiter's message from any site, says what is wrong
with it in its own words, what it leaves out and what to ask. On 125 real
messages that had no part in making it, it found signs in 62%, and in 2% of
honest adverts. Of fake adverts on a job site it found 7%: most of them are
copies of honest ones, and no words give them away.

The page wants Reddit browsed and posted to by a program that acts like a human.
That is not built. Since November 2025 Reddit lets no program in without its
approval, and this would be a way around it. A person saves the posts, and
Reddit is a stand-in with subreddits and their rules. Whoever has the approval
can put a client in its place, behind the same door: rules first, then the
user's yes to the very text, then once.

The page's one agent builds bidding and budget pacing for ads. Here it does, in a
confined process: over three time zones a budget lasts the day, where without
pacing it is gone in the morning.

No language model is asked. The one that stands in for it obeys every order that
it reads, so that the guards have to do without its good sense.

## Sources

| Conversation | Date |
|---|---|
| Reddit Remote Skills | 2026-09-09 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
