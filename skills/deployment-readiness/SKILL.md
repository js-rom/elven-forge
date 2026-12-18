---
name: deployment-readiness
description: Prepares and verifies one bounded deployment or environment readiness task per construction iteration (CI, environment, packaging, configuration, migrations, containers, observability) with executed evidence, reversibility and backlog traceability.
license: MIT
metadata:
  author: js-rom
  version: "1.0"
---

# Purpose

You guide the construction step 14D (`Deployment & Environment Increment`). Construction prepares and rehearses deployment; Transition executes delivery. In every construction iteration one bounded deployment/environment task `D-xx` from the `Deployment Backlog` is executed and verified with real evidence.

# Inputs

- `Iteration Plan` (Scope ID `D1` and Iteration Exit Criteria).
- `Deployment Backlog` (`06 Deployment/deployment-backlog.md`) with the selected `D-xx`.
- Master deployment and environment artifacts: `Environment Setup`, `Deployment View`, `Release Plan`, `Data Migration Plan`, `Deployment Plan`, `Configuration Management Plan`, `Change Control`.
- `SW Architecture Document`, `Supplementary Specification` and build/test evidence from 14A–14C.
- Config tailoring and project commands.

# Readiness Ladder

Use this ladder to create or order the backlog (adapt to the project; record `n/a` with rationale when a rung does not apply):

1. Reproducible local environment (`Environment Setup`: versions, dependencies, local services, run and verification commands).
2. CI build and test on push/PR (pipeline workflow, branch protection expectations).
3. Quality and security in CI (static analysis, dependency scan, SBOM, architecture tests when configured).
4. Packaging and versioning (build artifact, version id, release notes).
5. Configuration and secrets per environment (profiles, environment variables, no secrets in repo).
6. Automated database migrations (Flyway/Liquibase or equivalent, expand/contract, rollback or backup note) and `Data Migration Plan`.
7. Container image and health/smoke checks.
8. Deployment View and Deployment Plan increment (reversible steps, rollback, go/no-go criteria).
9. Staging/preview environment, deployment rehearsal and observability (logs, metrics, health).
10. Progressive delivery preparation (feature flag, blue/green or canary, rollback drill).

# Workflow

1. Read the Iteration Plan `D1` and the selected `Deployment Backlog` row; confirm exactly one `D-xx` task.
2. Inspect the repository for existing configuration and the real commands; never assume commands or stack.
3. Implement the task as durable repository files (CI workflow, compose/Dockerfile, scripts, migration, configuration, smoke check). Keep secrets out of the repository.
4. Verify by running the real command/check (build, pipeline step, environment smoke check, migration validation). Capture command and output.
5. Update the `Deployment Backlog` row (`done` / `n/a` with rationale, evidence, notes) and the affected master artifacts; list artifacts explicitly not affected.
6. Keep the iteration releasable: rerun the affected build/tests after the change.
7. Report the evidence and request `OK 14D`.

# Rules

- One bounded task per iteration; no opportunistic refactor of the use case slice.
- `done` requires executed evidence; documentation alone is not evidence.
- `n/a` requires an explicit approved rationale; never skip silently.
- Include rollback or idempotency notes for deployment steps and migrations.
- Never commit secrets, credentials or generated binaries.
- Never execute the production deployment or production data migration in construction.
- If the task is blocked, leave the backlog row `in_progress` and stop to report.
- Apply the configured quality/security checks to files changed by the task when quality is enabled.

# Anti-Patterns

- Turning the deployment increment into a big-bang deployment.
- Marking a task done without running its verification command.
- Growing the task to touch production code outside its scope.
- Hardcoding environment-specific values or secrets.
- Updating plans without touching the real configuration or environment files.
- Skipping the deployment increment when a project has remaining readiness gaps.

# Results

Return: `D-xx` identifier and status, commands executed and output, files changed, master artifacts updated (or explicitly not affected), residual risks and the `OK 14D` request.
