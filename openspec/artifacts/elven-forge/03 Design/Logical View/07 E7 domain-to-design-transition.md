# Domain-to-Design Transition - E7

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Package diagram](./elvenforge.packageDiagram.plantuml)

## Scenario Queue

| # | Use Case | Scenario | SSD Ref | OC Ref |
|---|---|---|---|---|
| 1 | E7-S1 Flujo de feedback temprano de calidad | S1 MICROCICLO LIMPIO | SSD E7-S1 S1 | E7-S1-S1-P1..P3 |
| 2 | E7-S1 Flujo de feedback temprano de calidad | S2 HALLAZGO NUEVO BLOQUEA EL MICROCICLO | SSD E7-S1 S2 | E7-S1-S2-P1..P3 |
| 3 | E7-S2 Puente MCP Connected Mode | S1 ANALISIS LOCAL DISPONIBLE | SSD E7-S2 S1 | E7-S2-S1-P1..P3 |
| 4 | E7-S2 Puente MCP Connected Mode | S2 PUENTE NO DISPONIBLE | SSD E7-S2 S2 | E7-S2-S2-P1..P3 |
| 5 | E7-S3 Politica estricta de calidad | S1 HALLAZGO NUEVO BLOQUEA | SSD E7-S3 S1 | E7-S3-S1-P1..P3 |
| 6 | E7-S3 Politica estricta de calidad | S2 ALLOWLIST EXACTA NO BLOQUEA | SSD E7-S3 S2 | E7-S3-S2-P1..P3 |
| 7 | E7-S4 Verificacion del host | S1 VERIFICACION END-TO-END DISPONIBLE | SSD E7-S4 S1 | E7-S4-S1-P1..P3 |

## 1. Domain-to-Software Transformation Map

E7 maps the quality feedback and policy concepts to a new `QualityGateEngine` class in the existing
`elvenforge.execution.validation` package; no new package is introduced. The engine delegates
local analysis to the official MCP/IDE bridge, evaluates policy over `QualityFinding` and
`QualityAllowlistEntry`, and verifies host integration read-only.

| Domain Concept | Software Class/Interface | Divergence | Rationale |
|---|---|---|---|
| QualityFinding | `QualityGateEngine` + `CheckEngine` | split | Early and final findings are classified and aggregated by `QualityGateEngine`; existing `CheckEngine` supplies shared finding/check semantics (I50). |
| QualityPolicy | `QualityGateEngine` + `ContractDocument` | split | Policy mode, blocking types and changed-line scope are read from the contract policy and evaluated in the engine (I49, I50). |
| QualityGate | `QualityGateEngine` | renamed/derived | `evaluateQualityPolicy` returns a derived verdict; no persisted gate duplicate (AD-027). |
| QualityAllowlistEntry | `QualityGateEngine` + `DomainPaths` | split | Exact `rule#component:line` entries are read from the domain allowlist through resolved paths; matching is read-only (I50). |
| Check | `CheckEngine` | embedded | Existing declarative check model reused for finding classification and quality validation (I18, I19). |
| Contract | `ContractDocument` + `FlowManifest` | split | Quality contract and step definitions remain declarative in existing method packages. |
| Evidence | `QualityGateEngine` + journal evidence | split | Integration and gate evidence is returned as structured result and recorded by the orchestrator; no new storage package. |

## 2. Responsibility Assignment Matrix

| Software Class | Knowing Responsibilities | Doing Responsibilities | Driven By |
|---|---|---|---|
| `QualityGateEngine` | Quality policy, changed-line scope, allowlist entries, local/remote quality findings, integration status | `runEarlyQualityCheck`, `collectChangedLines`, `readQualityPolicy`, `analyzeChangedFiles`, `classifyFindings`; `requestLocalAnalysis`, `resolveIdeBinding`, `analyzeFileList`; `evaluateQualityPolicy`, `loadAllowlist`, `classifyFindingTypes`, `matchExactLocation`; `verifyQualityIntegration`, `readHostBinding`, `probeEarlyBridge`, `probeServerGate` | E7-S1 S1-S2; E7-S2 S1-S2; E7-S3 S1-S2; E7-S4 S1; I49, I50, I51; AD-026, AD-027, AD-028 |
| `CheckEngine` | Declarative check definitions and validation findings | Reuse finding/check classification and validation semantics for quality findings | E7-S1 S1; E7-S3 S1; I18, I19 |
| `ContractDocument` | Quality contract and step policy declarations | Supply blocking policy and early feedback rules to `QualityGateEngine` | E7-S1 S1-S2; E7-S3 S1; I22, I50 |
| `FlowManifest` | Iteration steps, gates and quality policy declaration | Provide active iteration scope and policy block to the engine | E7-S1 S1; E7-S3 S1; I6, I36 |
| `StateDocument` | Working memory, scope context and existing approvals/artifacts | Supply read-only iteration context without mutation during quality checks | E7-S1 S1; E7-S3 S1; I13, I30, I47 |
| `DomainPaths` | Domain and allowlist path resolution | Resolve host/domain paths for allowlist, baseline and config verification | E7-S2 S1; E7-S3 S1-S2; E7-S4 S1; I9, I25, I26 |
| `AdapterSurface` | CLI/IDE integration surface | Expose the local Sonar MCP/IDE bridge context to the agent as an external adapter surface | E7-S2 S1-S2; E7-S4 S1; I23, I44 |
| `PhaseDriver` | Iteration orchestration and step lifecycle | Invoke the early quality check in 14B/14C and gate closure in 14B/14D; no code change in the design model beyond orchestration reuse | E7-S1 S1-S2; I6, I30, I51 |

## 3. Postcondition Traceability Matrix

| OC Ref | Postcondition | Satisfied By | Status |
|---|---|---|---|
| E7-S1-S1-P1 | Postcondicion 1 de E7-S1 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S1-S1-P2 | Postcondicion 2 de E7-S1 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S1-S1-P3 | Postcondicion 3 de E7-S1 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S1-S2-P1 | Postcondicion 1 de E7-S1 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S1-S2-P2 | Postcondicion 2 de E7-S1 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S1-S2-P3 | Postcondicion 3 de E7-S1 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S2-S1-P1 | Postcondicion 1 de E7-S2 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S2-S1-P2 | Postcondicion 2 de E7-S2 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S2-S1-P3 | Postcondicion 3 de E7-S2 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S2-S2-P1 | Postcondicion 1 de E7-S2 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S2-S2-P2 | Postcondicion 2 de E7-S2 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S2-S2-P3 | Postcondicion 3 de E7-S2 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S3-S1-P1 | Postcondicion 1 de E7-S3 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S3-S1-P2 | Postcondicion 2 de E7-S3 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S3-S1-P3 | Postcondicion 3 de E7-S3 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S3-S2-P1 | Postcondicion 1 de E7-S3 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S3-S2-P2 | Postcondicion 2 de E7-S3 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S3-S2-P3 | Postcondicion 3 de E7-S3 S2 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S4-S1-P1 | Postcondicion 1 de E7-S4 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S4-S1-P2 | Postcondicion 2 de E7-S4 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |
| E7-S4-S1-P3 | Postcondicion 3 de E7-S4 S1 | `QualityGateEngine`; `StateDocument`; `DomainPaths`; `FlowManifest`; `ContractDocument` | Assigned |

## 4. Pattern Candidate List

| Hotspot | Domain Evidence | Candidate Pattern | Intent Fit | Participant Mapping |
|---|---|---|---|---|
| Multiple local and final quality evaluations over findings and policy | E7-S1, E7-S2, E7-S3; I49-I51 | Facade | Provides one read-only entry point for early check, bridge access, policy verdict and host verification | Facade: `QualityGateEngine`; subsystem: `CheckEngine`, `ContractDocument`, `FlowManifest`, `StateDocument`, `DomainPaths` |
| Strict blocking policy and exact allowlist matching | E7-S3 S1-S2; I50; policy variation across advisory/blocking modes | Strategy / Policy | Encapsulates policy mode and blocking rule selection behind one evaluation operation | Context: `QualityGateEngine`; policy: `QualityPolicy`; allowlist: `QualityAllowlistEntry` |
| Bridge unavailable vs local findings vs server gate | E7-S2 S2; E7-S4 S1; I51 | Null Object / Result Object | Makes unavailable status explicit and prevents false PASS | Result: `bridgeUnavailable`; subject: `QualityGateEngine` |

## 5. Transformation Rationale

- **One new class, existing package.** `QualityGateEngine` lives in `elvenforge.execution.validation`, reusing existing validation package and layer edges; no new package or dependency edge is introduced (step 8).
- **Quality policy remains declarative.** The contract and iteration plan supply policy; `QualityGateEngine` evaluates it and never persists duplicate policy or gate state.
- **Local bridge and final gate are distinct.** `runEarlyQualityCheck` and `requestLocalAnalysis` deliver local read-only feedback; `evaluateQualityPolicy` and `verifyQualityIntegration` support the authoritative gate and host smoke without replacing server analysis.
- **No state mutation.** All operations derive findings, verdicts and evidence read-only; mutations to code or allowlist are performed by the agent/orchestrator outside these operations.

## 6. Operation Name Registry

| SSD Operation | Design Operation / Entry Point | Classifier / Owner |
|---|---|---|
| E7-S1 `runEarlyQualityCheck(changedPaths)` | `QualityGateEngine.runEarlyQualityCheck` + `collectChangedLines` + `readQualityPolicy` + `analyzeChangedFiles` + `classifyFindings` | `QualityGateEngine` (NEW in E7) |
| E7-S2 `requestLocalAnalysis(filePaths)` | `QualityGateEngine.requestLocalAnalysis` + `resolveIdeBinding` + `analyzeFileList` | `QualityGateEngine` (NEW in E7) |
| E7-S3 `evaluateQualityPolicy(scope, findings)` | `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation` | `QualityGateEngine` (NEW in E7) |
| E7-S4 `verifyQualityIntegration(host)` | `QualityGateEngine.verifyQualityIntegration` + `readHostBinding` + `probeEarlyBridge` + `probeServerGate` | `QualityGateEngine` (NEW in E7) |

## 7. Design Operations NEW in E7

| Design Operation | Class | Package | Scenario / Registry Use |
| :--- | :--- | :--- | :--- |
| `runEarlyQualityCheck(changedPaths)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S1 S1-S2; registry |
| `collectChangedLines(scope)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S1 S1-S2 (self) |
| `readQualityPolicy(policy)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S1 S1-S2 (self) |
| `analyzeChangedFiles(changedPaths)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S1 S1-S2 (self) |
| `classifyFindings(findings)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S1 S2; E7-S3 S1 (self) |
| `requestLocalAnalysis(filePaths)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S2 S1-S2; registry |
| `resolveIdeBinding(workspace)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S2 S1-S2 (self) |
| `analyzeFileList(filePaths)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S2 S1-S2 (self) |
| `evaluateQualityPolicy(scope, findings)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S3 S1-S2; registry |
| `loadAllowlist(scope)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S3 S1-S2 (self) |
| `classifyFindingTypes(findings)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S3 S1 (self) |
| `matchExactLocation(finding, allowlist)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S3 S2 (self) |
| `verifyQualityIntegration(host)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S4 S1; registry |
| `readHostBinding(host)` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S4 S1 (self) |
| `probeEarlyBridge()` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S4 S1 (self) |
| `probeServerGate()` | `QualityGateEngine` | `elvenforge.execution.validation` | E7-S4 S1 (self) |

## Validation Checklist

- [x] Every domain concept in scope mapped to a software class/interface
- [x] Every divergence from the domain model explicitly justified
- [x] Every software class has at least one responsibility assigned
- [x] Every Operation Contract postcondition covered in the traceability matrix (21 of 21)
- [x] Unassigned postconditions explicitly marked as TBD with rationale (0 TBD)
- [x] Every pattern candidate has problem evidence from the domain model
- [x] Pattern participants mapped to domain concepts
- [x] Transformation consistent with package boundaries from step 8
- [x] Traceability preserved from design elements back to domain concepts
- [x] Method signatures, algorithms, and implementation details are absent
- [x] New design operations in E7 are recorded in section 7 for marking in 9B class diagrams
