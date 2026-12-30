# Phone Orchestra Under Laptop Command

> Design for turning ten 4GB/64GB Oppo phones and a laptop into a coordinated AI compute team for a paralyzed, voice-only user. The laptop acts as command center running a small local LLM (phi3:mini via Ollama/LM Studio) as the orchestrator that decomposes spoken goals into JSON subtasks and dispatches them over Celery/Redis queues to phones registered as workers, controlled through Termux, SSH, and ADB; results are synthesized and spoken back through speech_recognition, pyttsx3, and Whisper. Later prompts escalate the vision to a single 'boss' holding AI, a 59-agent orchestra on one phone, a 'neural network integrated device', and randomness drawn from simulated radioactivity; those later layers remain narrative, while the laptop/phone orchestration layer ships concrete Python and bash.

| | |
|---|---|
| **Category** | orchestration |
| **Maturity** | partial |
| **Named agents** | 3 |
| **Confidence** | medium |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **boss** | Single holding AI the owner deals with entirely by voice: listens for a command, has the LLM decompose it into per-phone JSON tasks, dispatches them, and condenses raw results into a one-sentence spoken answer. | Ollama (phi3:mini), Celery, Redis, speech_recognition, pyttsx3, Whisper tiny |
| **orchestrator** | Laptop-resident 'general intelligence' brain that understands natural-language commands, breaks high-level goals into parallel subtasks, assigns them to phones by load/battery/role, and collects and synthesizes the results. | Ollama or LM Studio (Phi-3-mini, TinyLlama, Qwen-1.8B), llama.cpp, Celery, Redis, adb |
| **phone_1 to phone_10** | Celery worker nodes on the ten phones that execute the assigned action types (scrape, ocr, inference, compute, file_operation) with the parameters the orchestrator passes. | Termux, openssh, adb, llama.cpp |

## Architecture

Laptop-as-command-center / phone-as-worker-node orchestration: a local small LLM orchestrator (Phi-3-mini via Ollama, TinyLlama/Qwen-1.8B via LM Studio, llama.cpp grammar-constrained sampling) plans tasks, a Celery + Redis broker/queue distributes them to Termux phone workers reached over openssh and adb, and voice I/O runs on speech_recognition, pyttsx3, and Whisper tiny.

## Governance

- Every command and code entry point funnels through the single 'boss' holding AI, because the owner has only voice to deal with the orchestra.
- The planner prompt forces strict JSON-only output ('You output only JSON. No extra text.'), and a parse failure triggers a spoken 'Plan parsing failed. Please rephrase.' instead of executing.
- llama.cpp grammar-based sampling is used to reliably constrain the model to valid JSON commands.
- Dispatch is a simple round-robin that is intended to be replaced by a battery-, load-, and role-aware scheduler trained on phone performance logs.
- A supervising intelligence is specified to rectify errors in real time so the orchestra emits better output.

## Sources

| Conversation | Date |
|---|---|
| Digital Team Of Phones Under Laptop Command | 2026-05-03 |

## Implementation

This system has a runnable implementation:
[`atlas/systems/phone_orchestra_under_laptop_command.py`](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/atlas/systems/phone_orchestra_under_laptop_command.py)
in atlas-orchestrator, reachable from an install as
`atlas systems phone-orchestra-under-laptop-command --run`. It runs offline, with
no API key and no dependencies.

**All five governance rules above are enforced by a mechanism.**

The part for everybody is a program of its own, `orchestra`, with
[a guide](https://github.com/MuhammadAiez/atlas-orchestrator/blob/main/docs/orchestra.md).
A phone scans a code and helps from its browser, where the page has Termux, ADB,
Celery and Redis. The phones make photos smaller, run a small program over a
list, and speak a sentence in the room where they are.

The scheduler that the page wants in place of round-robin is there. Four real
browsers of unequal speed made 40 photos smaller in 2.5 seconds with it, and in
6.8 seconds one after the other. In the demonstration ten phones do 240 lines
together, while one lies, one answers nonsense and one goes dark, and each line
is right.

A small language model held to the grammar always answers in the right form, and
often with the wrong plan. So whatever a model made of a sentence is said back
before it is done.

The phones in the demonstration are programs that talk as the page does. No
phone was at hand: what was tried in real life is the page in Chromium. Still
narrative are the radioactive randomness, the 59 agents on one phone and the
"neural network integrated device". One model split over ten phones is left out
because the network between them would make it slower than on one.

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
