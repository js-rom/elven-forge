# Rubric — UI Fidelity (steps 5, 14B and 14D)

Use with `.opencode/agents/up-reviewer.md`. The matrix is keyed by the same
`(state, component_states.id)` pairs in the step 5 `Implementation
Non-Negotiables`, the 14B `UI Fidelity` table and the 14D `UI Conformance`
table. Any non-`MATCH` pair blocks the gate.

## Criteria

| Criterion | Weight | Evidence required |
|---|---|---|
| Pair coverage | 30 | Every `component_states.id` of every Visual Spec appears with its `state_id`; no missing or invented pair |
| DOM marker assertions | 25 | Every row names the marker declared in the mapping, and the test asserts it (or an equivalent DOM hook) |
| Region composition | 20 | The test fails when the mock region is absent: master-detail split, cards, row anatomy, detail sections, empty illustration, mobile view switch |
| Visual evidence | 15 | One screenshot or approved capture per state under `05 Test/evidence/{iteration}/ui/`; browserless structure is not visual evidence |
| Deferral discipline | 10 | `deferred` only with `DEBT-E##-UI-##`, owner and route; a deferred pair is not `MATCH` |

## Verdict

- `YES`: all pairs present, `MATCH`, marker asserted and visual evidence per state.
- `CONDITIONAL`: all pairs `MATCH` with recorded debt under advisory and approved deferrals.
- `NO`: a missing/invented pair, a structural-only assertion, a missing marker or a state without visual evidence.

## Routing

- Mapping without `Implementation Non-Negotiables` or without markers -> 5.
- Pair missing from the fidelity table, structural-only test or visual deviation -> 14B.
- Design artifact changed after `OK 5.VAADIN` -> 5 with `ui_guard.py --verify` evidence.

## Output

```json
{
  "verdict": "YES | CONDITIONAL | NO",
  "score": 0,
  "blocking": [{ "criterion": "string", "evidence": "pair or command output", "fix": "string" }],
  "confidence": "high | medium | low"
}
```
