# Deployment Backlog Instructions

## Purpose

Maintain the master queue of deployment and environment preparation tasks (`D-xx`) that construction iterations execute one at a time. Construction prepares and rehearses deployment; Transition executes delivery.

## Artifact

- `Deployment Backlog`: `06 Deployment/deployment-backlog.md`

## Rules

- Create the backlog at construction step 1 (Iteration Plan) if it does not exist, and refine it in master-only mode afterwards.
- Every construction iteration selects exactly one `D-xx` task as Scope ID `D1`, or records an approved `N/A` with rationale.
- IDs `D-xx` are stable and never renumbered.
- Status values: `pending`, `in_progress`, `done`, `n/a`.
- `done` requires executed verification evidence (command, output, file path or pipeline run). Never mark a task `done` from documentation alone.
- `n/a` requires an approved rationale; never skip a task silently.
- Typical categories: Environment, CI/CD, Packaging, Configuration, Migration, Container, Deployment, Observability, Release.
- Do not store secrets or credentials in the backlog.
- The task status in this artifact must match the `Iteration Plan`, the step 14D evidence and the `Iteration Verification` Deployability table.

## Validation

Before `OK 14D`, run `validate_step.py --step 14D` in the construction phase. It validates the required headings, backlog columns, allowed statuses and every row.
