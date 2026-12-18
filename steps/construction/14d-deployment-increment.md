# Step 14D — Deployment & Environment Increment

## Roles

- Implementer: executes the deployment/environment task (`D1`) and writes the required configuration, CI, infrastructure or migration files.
- Runner: executes the verification commands and captures their output.
- The task never modifies the use case slice tests or approved acceptance scenarios; defects in the slice route back to 14B.

## Inputs
- `Iteration Plan`: Scope ID `D1` (the task `D-xx`) and the Iteration Exit Criteria.
- `Deployment Backlog`: selected `D-xx` row, status and acceptance evidence.
- Existing master deployment and environment artifacts: `Environment Setup`, `Deployment View`, `Release Plan`, `Data Migration Plan`, `Deployment Plan`, `Configuration Management Plan`, `Change Control`.
- `SW Architecture Document` (deployment-relevant views), `Supplementary Specification` (quality/security requirements), build and test evidence from 14A-14C.
- Skill `deployment-readiness`; active schema instructions and templates; config tailoring.

## Output contract
- Execute exactly one bounded deployment/environment task `D1` from the `Deployment Backlog`, scoped by the Iteration Plan.
- Produce the durable artifacts of the task as code or configuration in the repository (for example: compose/environment scripts, CI workflow, Dockerfile, health/smoke check, migration script, configuration profiles). Secrets never enter the repository; reference them by environment variable or secret store.
- Verify the task by running the relevant real command (build, pipeline step, environment smoke check, migration validation) and record command plus output; a task that cannot be verified is not `done`.
- Update the `Deployment Backlog` row: `Status` (`done` or `n/a` with approved rationale), `Evidence`, `Notes`; keep `pending`/`in_progress` when blocked and stop to report.
- Update the affected master artifacts in master-only mode when the task changes them: `Environment Setup`, `Deployment View`, `Release Plan`, `Data Migration Plan`, `Deployment Plan`, `Configuration Management Plan` / `Change Control`. State explicitly which artifacts were not affected.
- Keep deployment steps reversible where applicable (rollback note, idempotency, no destructive migration without a rollback or backup note).
- If `Code Quality` is enabled and the task changes analysed source files, apply the configured early/final quality checks to the changed files and record the result; the 14B/15 gates remain the final evidence.
- Do not run the production deployment: construction prepares and rehearses; Transition executes delivery.

## Preconditions
- `OK 14C` approved (the use case slice is GREEN).
- The `D-xx` task is defined in the `Iteration Plan` and present in the `Deployment Backlog`.
- The commands and environment needed by the task are known, or the missing prerequisites are recorded as a blocker instead of assumed.

## Rubric
- The task is bounded: one `D-xx`, no opportunistic refactor or extra deployment item.
- Done means verified by an executed command or real check, with reproducible evidence.
- Backlog, iteration plan and deployment artifacts tell the same story about the task status.
- No secret, credential or generated binary is committed; no production deployment is executed here.
- The iteration remains releasable after the task: build and tests still pass.

## Evidence required
- `D1` / `D-xx` identifier, description and status change in `Deployment Backlog`.
- Commands executed and their real output (build/verify/pipeline/smoke/migration).
- Files created or changed by the task, grouped by path.
- Master deployment/environment artifacts updated, or explicit `not affected` list.
- When Code Quality applies to changed files: early check result and final evidence.
- `OK 14D` request.

## Anti-patterns
- Executing several deployment tasks in one iteration.
- Marking `done` without running the verification command, or updating docs without touching the real environment/CI files.
- Silently skipping the task or marking `n/a` without an approved rationale.
- Committing secrets, credentials or environment-specific tokens.
- Performing the production deployment or data migration during construction.
- Fixing the use case implementation here instead of routing to 14B.
- Rewriting deployment plans with no evidence behind the change.
