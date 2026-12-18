# Construction Iterations History Instructions

## Purpose

Maintain one project-level history of every Construction iteration and one
machine-readable ledger. The ledger is the source of truth; the Markdown report
is generated from it.

## Artifacts

- `Construction Iterations Ledger`: `08 Project Management/Construction Iterations Ledger.json`
- `Construction Iterations History`: `08 Project Management/Construction Iterations History.md`

## Data Collection Rules

- Capture the iteration `start_ref` after `OK PASO 1`, before the Iteration Plan is committed.
- Capture the iteration `end_ref` after `OK PASO 17`.
- Use `git log <start_ref>..<end_ref>`; never use `git log --all`.
- Use author dates normalized to the project timezone; record committer dates as evidence too.
- Record commit hashes and commit days; never store only an inferred total.
- Do not infer use cases from commit messages. Use the approved Iteration Plan and confirm ambiguous classifications with the user.
- Classify every scope item as `full`, `slice`, `refactor`, `support`, `deployment`, or `retired`.
- Set `counts_for_average` explicitly; only `full` and `slice` use cases may count. Deployment tasks never count for the average of effective days per use case.
- Record `deployment_tasks[]` with the selected `D-xx`, task description, final status (`done`, `n/a`, `deferred`) and evidence reference.
- Record `working_tree_clean_at_close`; never count uncommitted work as an effective day. Exclude `openspec/artifacts/{domain}/state.yaml` from the dirty-tree check.
- Keep the Construction ledger separate from the Elaboration ledger.

## Reliability Levels

| Level | Criteria | Include in average |
| :--- | :--- | :--- |
| `high` | Closed, valid refs and ancestry, clean tree, explicit scope, at least one commit day | Yes |
| `medium` | Closed but dirty tree, fallback refs, ambiguous boundary, or mixed unclassified scope | No |
| `low` | Missing dates, missing scope, no git history, or retrospective reconstruction | No |
| `open` | Iteration not closed | No |

## Average Rule

`average = sum(effective_days of high records) / sum(counts_for_average UCs of high records)`

The report must show included records, total effective days, total computable
use cases, the deployment task table and the final result. Refactors, support
work, deployment tasks and retired use cases never count.

## Markdown Rules

- Generate tables from the ledger.
- Keep generated content inside `<!-- BEGIN GENERATED:iteration-history -->` and `<!-- END GENERATED:iteration-history -->`.
- Do not edit generated tables directly.
- Include methodology, iteration table, planned-vs-actual table, git evidence, deployment task table, average section, exclusions and notes.
- Use Spanish in the generated document.

## Validation

Before requesting `OK PASO 18`, run the skill validation script with the
construction ledger path. It must verify unique iterations, effective-day totals,
git ancestry, average eligibility, use case delivery types and the average
formula.
