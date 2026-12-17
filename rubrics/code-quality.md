# Rubric - Code Quality (steps 14A/14B/14C/14D)

Use with `.opencode/agents/up-reviewer.md` when the Iteration Plan enables
`Code Quality`. The reviewer judges the **triage, the early feedback closure and
the evidence**, not the absolute score. A baseline with legacy debt is not a
failure; a hidden blocking finding is.

## Criteria

| Criterion | Weight | Evidence required |
|---|---|---|
| Reproducibility | 15 | Command, project key, Sonar version, binding and runtime are recorded and reproduce the gate |
| Scope | 15 | Analysis covers the iteration's changed/new lines of test and production code; untouched legacy debt is reported only |
| Gate | 20 | Server gate status and conditions are copied from the API; final gate is authoritative |
| Strict findings | 20 | Under blocking, zero new non-allowlisted BUG, VULNERABILITY, SECURITY_HOTSPOT or CODE_SMELL at any severity; every finding has rule type, owner and measure |
| Early feedback loop | 10 | Per-microcycle local `analyze_file_list` evidence on changed files; changed lines filtered; blocking findings fixed or exact-allowlisted before advancing; bridge unavailable is skipped/warning, never PASS |
| Coverage | 10 | New-code coverage >= 80% or an explicit approved floor |
| Allowlist | 5 | Each entry states rationale, approver and date for exact `rule#component:line`; no rule-wide or moved-line waiver |
| Trend | 5 | Coverage, duplication and debt are compared against the baseline |

## Verdict

- `YES`: server gate OK, zero new non-allowlisted findings of the four strict
  types under blocking, complete early loop evidence, coverage at/above floor,
  complete triage and every measure has an owner.
- `CONDITIONAL`: complete triage with recorded debt (Scope ID or debt ID) and
  no new blocking finding. Allowed only under `advisory`.
- `NO`: any new non-allowlisted BUG/VULNERABILITY/SECURITY_HOTSPOT/CODE_SMELL
  under blocking, unclassified issue, missing gate or command, baseline treated
  as a pass, `bridgeUnavailable` recorded as PASS, or allowlist without evidence
  or outside exact `rule#component:line`.

## Routing

- `BUG` / `VULNERABILITY` / `SECURITY_HOTSPOT` / `CODE_SMELL` -> 14B implementer
  (hotspot may need orchestrator evidence review; the agent never marks safe by itself).
- `CODE_SMELL` -> 14B implementer/refactor.
- `COVERAGE_GAP` -> 14B/14C test-author.
- `ARCHITECTURE` -> 8 or 11.
- `DEPENDENCY_RISK` -> 14B implementer (upgrade).
- `FALSE_POSITIVE` -> exact allowlist, orchestrator.
- Out-of-scope legacy debt -> Iteration Plan with a Scope ID or debt ID.

## Output

```json
{
  "verdict": "YES | CONDITIONAL | NO",
  "score": 0,
  "blocking": [
    { "criterion": "string", "evidence": "issue, gate or command output", "fix": "string" }
  ],
  "confidence": "high | medium | low"
}
```
