# E7 Architecture Delta (Early quality feedback, strict policy and local Sonar bridge)

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [Process Views](../Process%20Views)
- [E7 Plan](../../../08%20Project%20Management/07%20E7%20Plan.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E7 | 2026-12-17 | Iteration delta created: support scope S1-S4, D29-D31, early quality process view, design and host validation. | js-rom |

## Scope and Architecture Drivers

E7 is a support/tooling iteration after E6 left coverage at 18/18 UCs full. The navigator kept the
phase open to integrate early code-quality feedback from SonarQube Community local:
S1 early-feedback contract and steps 14A-14D; S2 official SonarQube MCP Server stdio bridge with
SonarQube for IDE Connected Mode and `analyze_file_list`; S3 strict new-code blocking policy for
`BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` and `CODE_SMELL` regardless of severity with exact
allowlist; S4 local host configuration and end-to-end verification. The final server gate at 14B/14D
remains authoritative. Drivers added: Drv-25, Drv-26 and Drv-27 (AD-026, AD-027, AD-028); coverage
remains 18/18 UCs full and no new use cases are added.

## Significant Decisions and Rationale

| Decision | Title | AD refs |
| :--- | :--- | :--- |
| D29 | Official MCP stdio bridge with SonarQube for IDE Connected Mode for early local feedback | AD-026 |
| D30 | Strict new-code blocking policy across all four finding classes with exact allowlist | AD-027 |
| D31 | Separate local early feedback from the authoritative server gate and keep host config local | AD-028 |

No supersessions or retired decisions in E7. VP-010 and EP-013 were added; EP-001..EP-012 remain open.

## Architecture Overview

### Processing elements

- `elvenforge.execution.validation.QualityGateEngine` is the new class (existing package, no new package/edge) with 16 NEW in E7 operations: `runEarlyQualityCheck`, `collectChangedLines`, `readQualityPolicy`, `analyzeChangedFiles`, `classifyFindings`, `requestLocalAnalysis`, `resolveIdeBinding`, `analyzeFileList`, `evaluateQualityPolicy`, `loadAllowlist`, `classifyFindingTypes`, `matchExactLocation`, `verifyQualityIntegration`, `readHostBinding`, `probeEarlyBridge`, `probeServerGate`.
- `CheckEngine`, `ContractDocument`, `FlowManifest`, `StateDocument` and `DomainPaths` are reused as collaborators; `PhaseDriver` remains the orchestrator for 14B/14C/14D and invokes the early check/gate.
- `elvenforge.adapters.AdapterSurface` remains the CLI surface; SonarQube MCP Server / SonarQube for IDE is an external local tool adapter, not a new package.

### Data elements

- `QualityFinding` (rule, kind, severity, component, line, source), `QualityPolicy` (scope, blockingTypes, mode), `QualityGate` (gate, verdict, scope) and `QualityAllowlistEntry` (rule, component, line, reason, approvedBy, date) are domain/design concepts.
- Quality allowlist/baseline files continue under domain conventions (`quality-allowlist.json`, `journal/{iteration}/quality-baseline.json`); no new state keys are persisted by E7.
- Local host config (`.env.sonar`, `.vscode`, `opencode.json`) is untracked; no token is written to state, journal or git.

### Connectors

- Agent/CLI -> `QualityGateEngine` -> `CheckEngine`/`ContractDocument`/`FlowManifest`/`StateDocument`/`DomainPaths`; external local connector to official SonarQube MCP Server via stdio + SonarQube for IDE Connected Mode (`analyze_file_list`); external server connector to SonarQube Community via Maven scanner/API + `quality_report.py`.
- Final authoritative quality gate stays Maven scanner + `quality_report.py` at 14B/14D; `bridgeUnavailable` yields skip/warning and never PASS.

## 4+1 Views

### Use Case View

E7 adds 4 support SSDs and 4 support Operation Contracts (7 scenarios, 21 postconditions) for E7-S1..E7-S4; UC SSDs/contracts of E1-E6 remain unchanged. E7 adds 4 support UCRs with 7 scenarios and 21/21 postconditions verified; global UCR set has 18 UC UCRs + 4 E7 support UCRs, 227/227 postconditions (206 UC + 21 support). Coverage stays 18/18 UCs full.

### Logical View

No new packages or edges: 6 package diagrams updated to E7 (21 packages, 48 edges). `elvenforge.execution.validation.classDiagram` adds `QualityGateEngine` with 16 NEW in E7 operations; total 26 classifiers, 11 class diagrams and 65 DSDs (58 E1-E6 + 7 E7 support). `design-consistency.ps1` errors=0 warnings=0 dcds=26 dsds=65. Links: [E7 transition map](../../Logical%20View/07%20E7%20domain-to-design-transition.md), [E7 UCRs](../../Use%20Case%20Realization).

### Development View

Framework support implementation updates `contracts/quality.md`, steps `01`, `14a`-`14d` and `rubrics/code-quality.md`; extends `scripts/quality_report.py` with strict blocking for the four classes (including low severities) and extends `scripts/test_gates.py` with strict/allowlist/legacy cases. Host config is local (ignored) plus `registro-horario/pom.xml` SonarScanner properties/plugin. Verification uses `test_gates.py`, `check_parity.py`, `validate_step`, PlantUML export 82/82 and design consistency.

### Process View

Adds [Early Quality Feedback](../Process%20Views/Early%20Quality%20Feedback.md) process view (19 process views total; each owns one PlantUML diagram). Existing 18 process views remain current; E7 adds one support flow for local early feedback, strict policy and host verification.

### Physical View

No deployment diagram in E7 (Deployment View remains `not_started`). Local-first execution with external local SonarQube Community at `http://localhost:9000`, SonarQube for IDE extension Connected Mode, official SonarQube MCP Server over stdio (Docker/JAR; JAR preferred on Windows), Java 21 and Windows/Linux support. `.agents` submodule git pinned; domain in `.agents/openspec/artifacts/elven-forge/`; `.agents/out/...` has 82 SVGs; host local config stays ignored; EP-013 defers automatic post-edit hooks and IDE port discovery.

## Style and Pattern

E7 keeps layered packages with inward dependencies and declarative manifests. Pattern candidates realized for E7 hotspots: Facade for the read-only quality surface (`QualityGateEngine` over `CheckEngine`, `ContractDocument`, `FlowManifest`, `StateDocument`, `DomainPaths`, AD-026); Strategy/Policy for strict blocking modes and exact allowlist (AD-027); Null Object/Result Object for `bridgeUnavailable` and explicit skip/warning instead of PASS (AD-026, AD-028). Rejected: reading VS Code Problems panel, custom diagnostics exporter, replacing server gate with local analysis, allowing `analyze_code_snippet` as primary path, rule-wide allowlist, or blocking untouched legacy lines.

## MVC and Presentation

No graphical UI; headless method. Model: state, quality findings, policy/allowlist, gate/ledger, journal and records. Controller: `QualityGateEngine`, `PhaseDriver` and `AdapterSurface` for the local MCP/IDE bridge surface. Decisions: D10, D29, D30, D31 (AD-007, AD-026, AD-027, AD-028). No UI or presentation layer is added.

## Package Principles

Layers remain `adapters -> orchestration -> execution -> method -> storage`, dependencies inward and acyclic. E7 adds no package or package edge; the 6 package diagrams keep 21 packages and 48 edges. `QualityGateEngine` stays in `execution.validation` and reuses existing inward dependencies. Forbidden dependencies and cycle-breaking strategy remain those of E6. Local host config and external Sonar services do not alter package boundaries.

## Quality Attributes and Scenarios

| Scenario | Stimulus | Response | Measure |
| :--- | :--- | :--- | :--- |
| Drv-25 early feedback loop | Agent changes test/production files and runs early check | `earlyQualityFindings(findings)` for changed lines via read-only MCP/IDE analysis; blocking finding repeats microcycle; unavailable bridge yields skip/warning | 0 new blocking findings advance; 0 unavailable bridges recorded as PASS |
| Drv-26 strict policy | New finding of any of four classes at any severity | `qualityVerdict(blockedFindings, verdict=BLOCK)` unless exact allowlisted; legacy untouched lines debt only | 0 non-allowlisted new findings pass; 0 legacy lines block |
| Drv-27 local bridge + final gate | Local MCP/IDE bridge or server gate runs during 14B/14D | Local feedback separate from server gate; host config untracked; token never in git/state/journal | 0 tokens committed; 0 local checks replacing final gate |
| E7 support coverage | E7 S1-S4 completed | 4 SSDs, 4 OCs, 7 DSDs, 4 UCRs (21/21) delivered; 18/18 UCs remain full | 21/21 postconditions verified; 18/18 UCs full |

## Risks, Trade-offs and Technical Debt

| Risk | Type | Mitigation |
| :--- | :--- | :--- |
| EP-001..EP-012 remain open | Technical debt | Retargeted to E8+ step 7; no change in E7 |
| EP-013 automatic post-edit hook and IDE port discovery missing | Technical debt | Contract-driven invocation in 14B/14C; manual port refresh documented |
| IDE port may change between VS Code windows | Risk | Record `bridgeUnavailable`/skip and keep final server gate; no false PASS |
| Token/ignored host config leakage | Risk | `.env.sonar`, `.vscode`, `opencode.json` untracked; user token only in local env/user settings |
| Strict policy increases triage volume | Trade-off | Exact allowlist with evidence, legacy untouched lines excluded |
| Docker-to-localhost on Windows | Risk | Standalone JAR preferred with Java 21; Docker documented as alternative |
| First baseline is not a pass | Risk | Server gate and baseline contract preserved; E7 support checks via tests/snapshots |
| Coverage 18/18 without new UCs | Scope | E7 is support/tooling; no new use cases and no change to history average |

## Validation and Evolution Plan

- Step 13 validation via `validate_step --phase elaboration --step 13`: SW Architecture Document headings/patterns/links; Design Decisions headings/columns/registry D01-D31; Process Views folder profile (19 files, 1 PlantUML each); Architecture Delta folder profile (E1-E7, sections, no PlantUML).
- Logical view: `design-consistency.ps1` errors=0 warnings=0 dcds=26 dsds=65; PlantUML check/export 82/82 SVG; 4 E7 UCRs validate_step --step 10 OK; `test_gates.py` and `check_parity.py` green after framework/host changes.
- Evolution: address EP-001..EP-013, activate Code Quality `on` in the next implementation iteration of the host, add automatic post-edit hook/port discovery (EP-013), declare checks for steps 8/9A/9B, create Glossary on demand, produce Deployment View and metrics baseline.

## Traceability

| Requirement / decision | Views | Decisions | Evidence |
| :--- | :--- | :--- | :--- |
| S1 early quality feedback loop | Use Case, Logical, Process | D29, D30 | [SSD E7-S1](../../../02%20Requirements/SSDs/SSD%20E7-S1%20Flujo%20de%20feedback%20temprano%20de%20calidad.md), [UCR E7-S1](../../Use%20Case%20Realization/UCR%20E7-S1%20Flujo%20de%20feedback%20temprano%20de%20calidad.md), [Early Quality Feedback](../Process%20Views/Early%20Quality%20Feedback.md) |
| S2 MCP + IDE bridge | Use Case, Logical, Process | D29, D31 | [SSD E7-S2](../../../02%20Requirements/SSDs/SSD%20E7-S2%20Puente%20MCP%20Connected%20Mode.md), [UCR E7-S2](../../Use%20Case%20Realization/UCR%20E7-S2%20Puente%20MCP%20Connected%20Mode.md), [Early Quality Feedback](../Process%20Views/Early%20Quality%20Feedback.md) |
| S3 strict quality policy | Use Case, Logical, Process | D30 | [SSD E7-S3](../../../02%20Requirements/SSDs/SSD%20E7-S3%20Politica%20estricta%20de%20calidad.md), [UCR E7-S3](../../Use%20Case%20Realization/UCR%20E7-S3%20Politica%20estricta%20de%20calidad.md), quality_report/test_gates |
| S4 host verification | Use Case, Logical, Process | D31 | [SSD E7-S4](../../../02%20Requirements/SSDs/SSD%20E7-S4%20Verificacion%20del%20host.md), [UCR E7-S4](../../Use%20Case%20Realization/UCR%20E7-S4%20Verificacion%20del%20host.md), host smoke evidence |
| Drv-25/26/27 | Logical, Process | D29-D31 | E7 transition map (21/21), 7 DSDs, 4 UCRs, [Early Quality Feedback](../Process%20Views/Early%20Quality%20Feedback.md) |
| E7 postconditions | Logical, Use Case | D29-D31 | [E7 transition map](../../Logical%20View/07%20E7%20domain-to-design-transition.md) (21/21 Assigned), E7 UCRs (21/21) |
