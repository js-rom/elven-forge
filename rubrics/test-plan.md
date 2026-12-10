# Rubric — Test Plan (step 14B)

Use with `.opencode/agents/up-reviewer.md`. The Test Plan is the TDD contract for the iteration slice.

## Criteria

| Criterion | Weight | Evidence required |
|---|---|---|
| Scope traceability | 20 | Every iteration item has a test item; no out-of-scope item |
| Technique coverage | 10 | Factors, equivalence classes, boundaries and reduction documented |
| Contract traceability | 25 | Item -> UC/scenario -> UCR -> SSD -> postcondition |
| Status and evidence | 15 | Every item has `Status` (`implemented`/`deferred`) and non-empty evidence; deferred items justified |
| Test independence | 15 | Tests written before the implementation; RED evidence from the test author; no test changes after `OK 14B` |
| Execution evidence | 5 | RED/GREEN commands and counts per cycle |
| UI fidelity coverage | 10 | One row per `(state, component_states.id)`, DOM marker asserted, no deferral without `DEBT-E##-UI-##` |

## Verdict

- `YES`: no blocking item and score >= 80.
- `CONDITIONAL`: 60-79 with no missing traceability.
- `NO`: an item without traceability, no execution evidence, or a test changed after approval.

## Blocking examples

- A test item that does not map to a scenario or postcondition.
- An out-of-scope item implemented without routing back to step 1.
- A UI fidelity item without state id, transition id **and** mock path.
- A UI fidelity item that asserts only the view exists, a CSS class or a `role`, without the mapped `DOM marker` and the mock region composition.
- A `component_states.id` missing from the `UI Fidelity` table, or deferred without a `DEBT-E##-UI-##` and an owner.

## Output

```json
{
  "verdict": "YES | CONDITIONAL | NO",
  "score": 0,
  "blocking": [{ "criterion": "string", "evidence": "quoted item or command", "fix": "string" }],
  "confidence": "high | medium | low"
}
```
