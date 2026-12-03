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

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
