# Real-Time Agent Source Allocation Pipeline

> A GitLab CI to container registry to Kubernetes pipeline that builds, tests and rolling-deploys fleets of autonomous web agents (scrapers, API bots, data processors, inference workers). A custom Allocation Controller backed by a Kubernetes Source CRD hands out time-boxed leases on shared sources (S3 buckets, Redis shards, API rate slots) at agent startup and on renewal, so agents never hardcode endpoints and failed or overloaded sources can be rebalanced in real time; an HPA scales agent pods.

| | |
|---|---|
| **Category** | infrastructure |
| **Maturity** | specified |
| **Named agents** | 5 |
| **Confidence** | high |

## Agents

| Agent | Role | Tools |
|---|---|---|
| **Allocation Controller** | Central service/operator that watches agent requests, selects a source from the shared pool (least-loaded, priority, or round-robin), issues a 60-second lease, stores the assignee and expiry, reclaims or reassigns sources when an agent dies or a source fails, and exposes /allocate, /renew and /resync endpoints. | Go controller (allocate/renew methods, mutex-guarded source store), Kubernetes Source CRD, HTTP endpoints /allocate, /renew, /resync |
| **Web scrapers** | Autonomous agents named as an example workload that consume an allocated source from the controller. | not specified |
| **API bots** | Autonomous agents named as an example workload that call an allocated source endpoint. | not specified |
| **Data processors** | Autonomous agents named as an example workload that process data from an allocated source. | not specified |
| **AI inference workers** | Autonomous agents named as an example workload that draw compute/source allocations from the controller. | not specified |

## Architecture

CI/CD pipeline (GitLab CI stages test/build/deploy/realtime-sync) onto Kubernetes with a custom allocation controller implemented as a Kubernetes custom resource (Source CRD) plus controller reconciliation, lease-based allocation over a shared source pool, and HorizontalPodAutoscaler autoscaling; named libraries/tools: GitLab CI, Docker and docker:dind, bitnami/kubectl, HorizontalPodAutoscaler (autoscaling/v2), Python requests, Go controller with mutex-guarded store.

## Governance

- Sources are handed out as 60-second leases that agents must periodically renew via /renew, so a dead agent's source expires and can be reassigned.
- The controller's renew check rejects any caller that is not the recorded owner ("not owner" error), preventing an agent from taking over another agent's source.
- Allocation is bounded by per-source capacity declared in the Source CRD (e.g. 100 requests per second), and operators can lower capacity to stop new assignments.
- The controller runs health checks on sources and marks failed sources unavailable before assigning them.
- Agents do not hardcode sources or credentials; endpoints and headers are obtained dynamically from the controller at startup.
- Source allocation policies live in Git and are applied by the deploy stage via kubectl apply -f k8s/sources/, giving a versioned, reviewable policy path.
- The CI test stage runs unit tests plus lint and security checks on agent code before build.
- The deploy stage waits on kubectl rollout status for the agents deployment, gating a completed pipeline on a healthy rollout.

## Sources

| Conversation | Date |
|---|---|
| Ci Cd Pipeline For Real Time Source Allocation | 2026-06-09 |

---

_Recovered from the author's DeepSeek chat archive. Fields read "not specified" where the source did not state them; nothing here was invented._
