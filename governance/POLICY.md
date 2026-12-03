# Governance

What these systems do to control themselves, counted from 40 pages.

Governance is the part most design conversations skip. Where it appears here, it
tends to cluster into a small number of mechanisms.

---

## What actually appears

| Mechanism | Systems | What it looks like in the corpus |
|---|---:|---|
| Audit logging | 20 | Every tool call persisted with risk, decision and reason; PostgreSQL audit tables; `AgentRun` rows |
| Approval gate | 13 | Human confirmation before executing staged output; orchestrator approval before a patch applies |
| Policy gate | 7 | A Governor in front of the tool layer: risk classification, allow/deny, fallback |
| Budgets and limits | 14 | 30 s shell cap, 20 000 char output cap, 12 steps, `max_retries: 3`, 30 s timeouts, per-agent capital budgets |
| Sandboxing and isolation | 9 | Containerised agents, path containment to a workspace, no-network modes, wasm targets |
| Verification | 2 | Re-scan after patching, regex postconditions, optional LLM judge, seam/monitor checks |
| Capability switches | 6 | Independent toggles for write, shell and network; capability grants such as inspect/train/deploy |

The strongest single implementation in the archive is the **Omni Agent Harness**
Governor: every tool call is classified, gated, and audited before it runs, with
path containment, a shell denylist, capability switches, and hard budgets.

## The baseline this corpus implies

If you take the recurring mechanisms and remove the domain specifics, you get this
policy. It is not quoted from any one system  -  it is the intersection of what the
stronger ones actually did.

1. **Deny by default.** A tool call is refused unless a policy explicitly allows
   it. Absence of a rule is not permission.
2. **Gate the irreversible.** Anything that deploys, deletes, pays, publishes, or
   mutates a shared system requires an approval step. Reversible actions may be
   automatic; irreversible ones may not.
3. **Audit every action.** Persist what was attempted, the decision, the reason,
   and the arguments. An action you cannot reconstruct later did not govern.
4. **Bound the blast radius.** Path containment, scoped credentials, a network
   allowlist, and independent capability switches for write, shell and network.
5. **Bound the resources.** Hard caps on runtime, output size, step count, and
   spend, enforced by the runtime rather than requested in a prompt.
6. **Verify, do not trust.** Measure the outcome  -  re-scan, re-run the check,
   compare postconditions. The Digital Housing loop is only closed when the
   Verifier re-scans and finds the gap fixed.
7. **Keep a kill switch.** One path that halts everything, and a circuit breaker
   for repeated failures. Only one page in the corpus names this explicitly, which
   is the most common gap.

## The anti-pattern worth naming

One conversation constrained generated code by instructing the model, in the
prompt, to produce "safe pandas code" that only used pandas and numpy and printed
nothing else. That is not a sandbox. It is a request, and a prompt-injected or
merely confused model is free to ignore it.

The test: **if the model stopped cooperating, would the control still hold?** A
denylist enforced by the runtime passes. A sentence in a system prompt does not.

## Where governance was absent

40 system pages were reviewed, and **3 of them describe no control
mechanism at all**. Those pages say
_"No control mechanisms were described in the source."_ rather than inventing a
plausible policy for them. That absence is itself a finding: the ideas were often
complete while the safety story was not.

---

_Counted from the 40 system pages in this library. Numbers are the number of
pages that mention each mechanism, not the number of occurrences._
