# Code Quality Contract

How the UP flow runs, reads and acts on static code quality. The gate is a
measurement over the iteration slice, not a grade for the repository. Early
feedback corrects findings during microcycles; the server gate remains the
closure authority.

## Scope

- Applies to the Elaboration phase, steps 14A, 14B, 14C and 14D.
- Opt-in per iteration through the `Code Quality` block of the Iteration Plan.
- The unit of analysis is the **new code of the slice** (changed lines of test
  and production files), not the whole legacy repository.
- SonarQube is the aggregator; ArchUnit covers architecture and Trivy covers
  dependencies. Mutation (F7) remains the test-strength signal.
- Early feedback is a read-only local loop; the final server quality gate is
  mandatory at 14B closure and read-only confirmation at 14D.

## Roles

| Role | Responsibility |
|---|---|
| `runner` | Runs the Sonar analysis, ArchUnit and Trivy; does not edit. |
| `implementer` | Fixes bugs, vulnerabilities, hotspots and smells in `src/main`. |
| `test-author` | Closes coverage gaps in `src/test` and test glue. |
| `orchestrator` | Owns the gate, the baseline, the allowlist, the local binding and the reading. |
| `reviewer` | Judges the triage and early-feedback closure with `rubrics/code-quality.md`. |

## Where it runs

```text
14A  optional preflight of changed test/glue files (local bridge)
14B  each RED-GREEN-REFACTOR microcycle
       -> local early check of changed test/main files (changed lines)
       -> classify rules; fix blocking findings; repeat
     tests + code GREEN
       -> Sonar server quality gate + ArchUnit + Trivy (new code)
       -> triage -> fixes -> re-run (gate must turn green)
       -> mutation (F7)
       -> OK 14B
14C  acceptance; if code or glue changes, repeat the early changed-file check
14D  Iteration Verification -> Code Quality (read-only final confirmation)
```

No new gate: the early loop closes inside each 14B/14C microcycle and the
quality loop closes in 14B before the final `OK 14B`. If the Sonar server is
down, the step is `SKIPPED` with a warning; an infrastructure outage never
blocks an iteration. If the local IDE/MCP bridge is unavailable, record
`bridgeUnavailable`/`SKIPPED` with a warning and keep the final server gate
mandatory; never record it as `PASS`.

## Early Feedback Mode (SonarQube for IDE + MCP)

When the Iteration Plan enables Code Quality, step 1 declares the local
project key, host (`http://localhost:9000` by default), binding, policy,
allowlist and fallback. The early bridge uses the official SonarQube MCP
Server in stdio mode with `SONARQUBE_READ_ONLY=true` and the `ide,rules`
toolsets. The `analysis` path is `analyze_file_list` over changed files; do not
use deprecated `analyze_code_snippet` as the primary path. Configuration and
tokens stay in local environment or ignored files (`.env.sonar`, `.vscode`,
`opencode.json`); never commit secrets.

### Early scope and blocking policy

- Scope is files and lines changed by the iteration/microcycle (added or
  modified lines in `src/main` and `src/test`); legacy findings on untouched
  lines are reported as debt and never block.
- Under `blocking` policy, any new non-allowlisted `QualityFinding` of type
  `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` or `CODE_SMELL` blocks progression
  **regardless of severity**, including `MINOR` and `INFO`.
- Classify each rule by type before deciding; `get_rule_details` or the Sonar
  rules API supplies the type when the local finding only exposes a rule key.
  An unclassified new finding blocks triage until classified.
- A `SECURITY_HOTSPOT` is fixed, or reviewed and allowlisted by the
  orchestrator with evidence; the agent never marks it safe automatically.
- The early bridge is read-only. Analysis does not mutate source, state,
  approvals, artifacts, journal or the allowlist; the agent applies fixes and
  re-runs tests and the check outside the operation.
- The final server analysis (Maven scanner/SonarScanner + JaCoCo +
  `quality_report.py`) remains authoritative for quality gate, coverage,
  duplication and new-code period at 14B/14D. Local analysis does not compute
  or replace those signals.

## Signals

| Signal | Source | Target | Blocks |
|---|---|---|---|
| New bugs | Sonar issues `type=BUG` / `new_bugs` | 0 under blocking (any severity) | yes |
| New vulnerabilities | Sonar issues `type=VULNERABILITY` / `new_vulnerabilities` | 0 under blocking (any severity) | yes |
| Security hotspots | Sonar issues `type=SECURITY_HOTSPOT` | 0 new non-allowlisted reviewed/fixed | yes |
| New code smells | Sonar issues `type=CODE_SMELL` / `new_code_smells` | 0 under blocking (any severity) | yes |
| New coverage | JaCoCo + Sonar `new_coverage` | >= 80% (or approved floor) | yes under blocking |
| New duplicated lines | Sonar `new_duplicated_lines_density` | <= 3% | no (reported) |
| Architecture violations | ArchUnit | 0 new | yes |
| Dependency CVEs | Trivy | 0 `critical` with a fix | yes |
| New technical debt | Sonar `new_technical_debt` | trend only | no |

Under `advisory`, findings are reported and triaged but do not fail the step;
under `blocking`, `BLOCK` and `REGRESSION` fail the gate. The strict four-type
blocking rule applies in the early loop and the final server gate.

## Taxonomy

Every finding gets exactly one class. `UNCLASSIFIED` blocks the triage.

| Class | Recognition | Owner | Measure |
|---|---|---|---|
| `BUG` | Sonar issue `type=BUG` | `implementer` | fix the defect, keep the tests green |
| `VULNERABILITY` | issue `type=VULNERABILITY` | `implementer` | fix or mitigate; allowlist only if false positive |
| `SECURITY_HOTSPOT` | issue `type=SECURITY_HOTSPOT` | `implementer` | fix, or review and mark safe with evidence |
| `CODE_SMELL` | issue `type=CODE_SMELL` | `implementer` | fix/refactor, or exact allowlist with evidence |
| `ARCHITECTURE` | ArchUnit violation | `orchestrator` | route to 8/11 and fix the dependency |
| `COVERAGE_GAP` | new coverage below the floor | `test-author` | add a test for the new lines |
| `DEPENDENCY_RISK` | Trivy CVE | `implementer` | upgrade or mitigate the dependency |
| `FALSE_POSITIVE` | confirmed on the allowlist | `orchestrator` | allowlist with rationale and evidence |

Severity uses Sonar's `severity` (`BLOCKER`, `CRITICAL`, `MAJOR`, `MINOR`,
`INFO`) and the `impacts` model (`softwareQuality`, `severity`). A finding is
critical when it is a `BUG`/`VULNERABILITY` with `BLOCKER`/`CRITICAL`
severity, or a `HIGH` impact on `SECURITY`/`RELIABILITY`; criticality remains
reported, but it is not the threshold for blocking under strict policy: all
four new finding types block.

## Verdicts

| Signal | Verdict | Measure | Closes 14B? |
|---|---|---|---|
| Gate OK, no new non-allowlisted finding of the four types, coverage >= floor | `PASS` | record baseline | yes |
| Any new non-allowlisted BUG/VULNERABILITY/SECURITY_HOTSPOT/CODE_SMELL under blocking | `BLOCK` | fix or exact allowlist before closing | no |
| Coverage below floor under blocking; ArchUnit violation; critical CVE | `BLOCK` | fix or approved exception | no |
| Coverage or duplication worsens beyond baseline tolerance | `REGRESSION` | explain and correct | no |
| All remaining findings are allowlisted | `ACCEPT` | allowlist with evidence | yes |

Under `advisory`, a `BLOCK` is reported but does not fail the step; under
`blocking`, `BLOCK` and `REGRESSION` fail the gate. Absolute scores are never
a gate by themselves.

## Measures and evidence of effect

| Measure | Owner | Evidence of effect |
|---|---|---|
| Fix a bug, vulnerability, hotspot or smell | `implementer` | the finding disappears from the next analysis; tests green |
| Refactor a smell | `implementer` | the finding disappears; complexity/duplication drop |
| Add a coverage test | `test-author` | `new_coverage` rises above the floor |
| Review a hotspot | `implementer` | hotspot fixed or reviewed/allowlisted with evidence |
| Upgrade a dependency | `implementer` | the CVE disappears from Trivy |
| Route an architecture violation | `orchestrator` | the dependency is fixed in 8/11 |
| Allowlist a false positive | `orchestrator` | exact entry approved with rationale and evidence |

## Baseline and new code

- Each iteration publishes `sonar.projectVersion=<Iteration>` (for example
  `E22`). The project uses **new code: previous version**, so the gate sees only
  the iteration's changes.
- The first analysis is a baseline: it records existing debt and is not a pass.
- `journal/{iteration}/quality-baseline.json` stores the gate, measures and
  issue counts. The next iteration compares against it.
- Legacy debt on untouched lines is never blocked; it is reported and paid down
  deliberately.

## Allowlist

Project-scoped, at `openspec/artifacts/{domain}/quality-allowlist.json`.

```json
{
  "version": 1,
  "entries": [
    {
      "id": "QUA-001",
      "rule": "java:S2077",
      "component": "src/main/java/com/example/Legacy.java",
      "line": 84,
      "reason": "False positive: the query is a constant, not user input.",
      "approved_by": "user",
      "date": "2026-12-01"
    }
  ]
}
```

The key is `rule#component:line`. If the line moves, the entry stops matching
and the finding returns to triage. An entry never acts as a rule-wide or
component-wide waiver. Ensure the matching baseline config and early local
check use the same exact key.

## Presentation contract

```text
Quality gate: OK | new code: 0 bugs, 0 vulnerabilities, 0 hotspots, 0 smells, coverage 84%, duplication 1.2%
Early feedback: bridge available | blocking findings: 0 | changed lines: 42
Diagnosis: no new findings; legacy debt reported separately.
Measures: none required.
Expected effect: gate OK.
```

## Anti-patterns

- Blocking the iteration on legacy debt from the whole repository.
- Using a single "quality score" as the gate.
- Treating the first baseline analysis as a pass.
- Ignoring a false positive instead of allowlisting it with evidence.
- Applying a rule-wide or moved-line allowlist entry.
- Letting an early local finding bypass or replace the final server gate.
- Marking a `SECURITY_HOTSPOT` safe automatically without evidence.
- Recording `bridgeUnavailable` or a missing IDE port as `PASS`.
- Parsing the VS Code Problems panel or using deprecated `analyze_code_snippet` as the primary bridge.
- Committing tokens or ignored local host configuration.
- Running Sonar as the only quality gate, without ArchUnit or Trivy.
- Analyzing generated code (`target`, `node_modules`, Vaadin generated frontend).
- Letting a Sonar outage block a step.
- Weakening tests or suppressing rules to make the gate green.
