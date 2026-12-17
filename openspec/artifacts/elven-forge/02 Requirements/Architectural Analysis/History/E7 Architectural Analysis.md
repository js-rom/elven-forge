# E7 Architectural Analysis (Early quality feedback loop and strict Sonar gate)

> One file per iteration, under `History/`. It is created once and never edited by a later
> iteration. The current state lives in `Architectural Analysis.md`; decisions live in
> `Architectural Decisions.md`.

- [Architectural Analysis](../Architectural%20Analysis.md)
- [Architectural Decisions](../Architectural%20Decisions.md)
- [Iteration Index](../Architectural%20Analysis.md#iteration-index)
- Anterior: [E6](E6%20Architectural%20Analysis.md) -> Siguiente: -

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E7 | 2026-12-17 | Iteration block created. | js-rom |

## Scope and Objectives

E7 is a support/tooling iteration for S1-S4: integrate early SonarQube feedback in
14A-14D, configure the official SonarQube MCP Server bridge with SonarQube for IDE
Connected Mode against Community local, enforce a strict new-code blocking policy and
verify the host configuration while preserving the final server quality gate at 14B/14D.
Objectives: give the agent local findings during each microcycle (Drv-25), block all
new findings of the four quality classes regardless of severity (Drv-26), and keep the
final server gate authoritative and host configuration local (Drv-27). Coverage stays
18/18 UCs full; no new use cases are added.

## Inputs

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted (unchanged, 18 UCs) |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E7 |
| Domain Model, Semantics, Invariants | `01 Business Modeling/` | Persisted (E7 delta) |
| SSDs and Operation Contracts E7-S1..S4 | `02 Requirements/SSDs/`, `02 Requirements/Operation Contracts/` | New in E7 (4 SSDs, 4 contracts) |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Updated in E7 |
| Iteration Plan | `08 Project Management/07 E7 Plan.md` | Persisted in E7 |

## FURPS+ Factor Tables

### Functionality

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F-11 Early quality feedback loop | Scenario: `runEarlyQualityCheck(changedPaths)` returns early findings for changed test and production lines via read-only local MCP/IDE bridge; a blocking finding repeats the microcycle until fixed or exact-allowlisted; an unavailable bridge never is PASS. | Varies by changed files and editor binding | Stops defects while changes are small and reduces rework before 14D | High | Medium - IDE port and MCP bridge dependency (AD-026, I49, I51) |

### Reliability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-08 Strict new-code quality policy | Scenario: under blocking policy, any new non-allowlisted BUG, VULNERABILITY, SECURITY_HOTSPOT or CODE_SMELL blocks regardless of severity; untouched legacy lines do not block; exact allowlist requires rationale, approver and date. | Varies by issue type, severity and allowlist | Prevents silent new debt; makes allowlist auditible | High | Medium - stricter policy and exact allowlist tests (AD-027, I50) |

### Supportability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S-07 Local Sonar MCP bridge with authoritative server gate | Scenario: official MCP Server in stdio with `ide,rules`, read-only, user token and `SONARQUBE_IDE_PORT` analyzes changed files via `analyze_file_list`; final server scanner + `quality_report.py` remains the closure gate at 14B/14D; local config contains no secrets in git. | Varies by Windows/Linux and IDE port | Enables same-profile feedback without replacing quality gate | High | Medium - local dependency and tool pinning (AD-028, I51) |

### Usability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U-10 Actionable early quality results | Scenario: `bridgeUnavailable(reason)` and `qualityVerdict(blockedFindings, verdict)` name the cause or blocking findings plainly; exact allowlist entries match `rule#component:line`. | Varies by failure class and result shape | Makes early feedback and gate results directly actionable | High | Low |

## Prioritized Architectural Factors

1. **F-11 and R-08**: early feedback and strict policy turn quality into a microcycle loop without accepting new debt.
2. **S-07**: official local MCP/IDE bridge with authoritative server gate keeps tooling integrated and auditable.
3. **U-10**: explicit unavailable/blocking results keep failures actionable.
4. **EP-013** tracks automatic post-edit hooks and IDE port discovery; EP-001..EP-012 remain open for E8+.

## Over/Under Engineering Check

| Risk | Type | Affected Factor | Mitigation |
| :--- | :--- | :--- | :--- |
| Parsing VS Code Problems panel or building a custom diagnostics exporter | Over-engineering | F-11 | Use official MCP `analyze_file_list` bridge (AD-026) |
| Treating early local findings as final gate or mutating source during analysis | Under-engineering | R-08 / S-07 | Keep final server gate and read-only analysis; unavailable bridge is skipped (AD-028, I51) |
| Blocking legacy findings on untouched lines | Under-engineering | R-08 | Scope to changed lines and report legacy debt only (AD-027, I49) |
| Letting allowlist entries apply as rule-wide waivers | Under-engineering | R-08 | Exact `rule#component:line` matching with rationale and approver (AD-027, I50) |
| Committing tokens or ignored host config | Under-engineering | S-07 | Keep `.env.sonar`, `.vscode`, `opencode.json` untracked and document setup (AD-028) |

## Technical Memo Set for E7

| Memo | Purpose |
| :--- | :--- |
| `Issue - Functionality - Early quality feedback loop.md` | AD-026 / I49 / I51: local microcycle loop and fallback |
| `Issue - Reliability - Strict quality policy and allowlist.md` | AD-027 / I50: all four types block; exact allowlist |
| `Issue - Supportability - Local Sonar MCP bridge and final gate.md` | AD-026 / AD-028 / I51: official MCP stdio bridge, local config and final server gate |

## Unresolved Issues / Watch List

- EP-013 post-edit automation hook and IDE port discovery remain future work.
- EP-001..EP-012 remain open and are retargeted to E8+ step 7.
- EP-005 construction/transition manifests remain open; EP-010/EP-011/EP-012 remain open.
- Metrics baseline for business success criteria remains open from E2 step 18.
- SonarQube Cloud/Vortex are out of scope for the approved Community local target.

## Summary

E7 defines early quality feedback through the official SonarQube MCP Server + SonarQube
for IDE Connected Mode bridge (AD-026), a strict new-code blocking policy covering all
four finding classes with exact allowlists (AD-027), and a read-only local bridge that
preserves the authoritative server gate and safe local host configuration (AD-028).
Coverage stays 18/18 UCs full.
