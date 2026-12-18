# Rubric — Deployment & Environment Increment

Evaluate the deployment/environment task executed at construction step 14D.
Verdict: `YES`, `CONDITIONAL` or `NO`.

| Criterion | What to check |
|---|---|
| Scope | Exactly one `D-xx` task from the Deployment Backlog, matching the Iteration Plan `D1` scope ID. |
| Bounded change | Changes belong to the task (CI, environment, container, migration, configuration, smoke check); no opportunistic refactor of the use case slice. |
| Real evidence | The task was verified by running a real command/check; command and output are recorded. Documentation alone is not `DONE`. |
| Backlog truth | The Deployment Backlog row reflects the real status (`done`, `n/a`, or remains `in_progress` when blocked), with evidence and notes. |
| Artifact sync | Affected master artifacts (`Environment Setup`, `Deployment View`, `Release Plan`, `Data Migration Plan`, `Deployment Plan`, CM) are updated or explicitly listed as not affected. |
| Reversibility | Deployment steps include rollback/idempotency notes; destructive migrations have a backup or rollback note. |
| Safety | No secrets or credentials committed; no production deployment performed in construction. |
| Releasable | After the task, build and tests still pass; the iteration remains releasable. |
| Tailoring | `n/a` entries carry an explicit approved rationale; nothing is silently skipped. |

A `NO` on scope, real evidence, secrets or production deployment blocks `OK 14D`.
A `CONDITIONAL` is allowed only with recorded debt and owner under advisory quality policy.
