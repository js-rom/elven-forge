# Step 18 — Construction History + Flow Audit

## Inputs
- Closed `Iteration Plan`, `Requirements Ranking`, `Use Case Model`, `state.yaml`.
- Existing `Construction Iterations Ledger`, `Construction Iterations History`, `Flow Audit Ledger`, `Flow Audit Report`.
- `Deployment Backlog` and `Iteration Verification` evidence for the closed iteration.
- Git repository metadata.
- Skills `elaboration-history` (scripts parameterized for the construction ledger) and `flow-audit`; schema instructions and templates.

## Output contract
- Verify `OK 17`; if missing, stop and return to 17.
- Capture `end_ref` from current `HEAD`; never use `git log --all` for the calculation.
- Classify every iteration item as `full`, `slice`, `refactor`, `support`, `deployment` or `retired`; mark `counts_for_average` explicitly. Deployment tasks never count for the average of days per use case.
- Compute effective days from unique author dates inside `start_ref..end_ref`; record commits, commit days, ancestry, working-tree cleanliness, reliability and exclusion reasons in `Construction Iterations Ledger`.
- Record for each iteration the deployment task `D-xx` and its final status (`done`, `n/a`, `deferred`) and evidence reference.
- Render `Construction Iterations History` from the ledger with `render-iteration-history.ps1 -LedgerPath <ledger> -OutputPath <history> -Title "Historico de Iteraciones de Construccion" -LedgerName "Construction Iterations Ledger.json"`; do not edit generated tables by hand.
- Persist ledger and history, then run the flow audit automatically against the construction ledger: update sources in `Flow Audit Ledger.json`, run `build-flow-audit.ps1 -Phase construction`, `render-flow-audit.ps1 -Title "Auditoria de Flujo de Construccion"`, `validate-flow-audit.ps1`, persist ledger and report.
- The flow audit is non-blocking and does not request a separate approval.

## Preconditions
- `OK 17` approved.
- Ledger, history and audit artifacts loaded before computing; `Construction Iterations Ledger` template exists (create from template for the first closed iteration).

## Rubric
- Dates and counts are reproducible from git evidence.
- Low-confidence, open, refactor-only, deployment-only or mixed-scope iterations are excluded from the average.
- The audit reports top steps, rework signals, deployment readiness gaps and recommended experiments.
- No historical record is rewritten without an explicit migration note.

## Evidence required
- `Construction Iterations Ledger` record with refs, hashes, day count and deployment task status.
- Rendered `Construction Iterations History` report.
- Flow audit output.
- `OK 18` request before persisting history.

## Anti-patterns
- Reconstructing dates from prose when git evidence exists.
- Counting uncommitted work or deployment-only iterations as effective days per UC.
- Skipping the flow audit or treating it as a new gate.
- Mixing elaboration and construction ledger records in the same file.
