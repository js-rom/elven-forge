# Domain-to-Design Transition - E4

- [Iteration Plan](../../08%20Project%20Management/04%20E4%20Plan.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Package diagram](./elvenforge.packageDiagram.plantuml)

## Scenario Queue

| # | Use Case | Scenario | SSD Ref | OC Ref |
|---|---|---|---|---|
| 1 | UC12 Extender el flujo | S1 ALTA DE PASO CON CONTRATO | SSD UC12 S1 | UC12-S1-P1..P4 |
| 2 | UC12 Extender el flujo | S2 ALTA DE SKILL O RUBRICA | SSD UC12 S2 | UC12-S2-P1..P3 |
| 3 | UC12 Extender el flujo | S3 MAPA Y MANIFIESTO DESALINEADOS | SSD UC12 S3 | UC12-S3-P1..P3 |
| 4 | UC12 Extender el flujo | S4 CONTRATO DE PASO INCOMPLETO | SSD UC12 S4 | UC12-S4-P1..P3 |
| 5 | UC14 Verificar la paridad del método | S1 PARIDAD VERDE | SSD UC14 S1 | UC14-S1-P1..P3 |
| 6 | UC14 Verificar la paridad del método | S2 PARIDAD FALLIDA POR AUSENCIA O CONTENIDO | SSD UC14 S2 | UC14-S2-P1..P3 |
| 7 | UC14 Verificar la paridad del método | S3 PARIDAD CON AVISOS DE FORMATO | SSD UC14 S3 | UC14-S3-P1..P3 |
| 8 | UC15 Instalar y actualizar el framework | S1 INSTALACION DEL METODO | SSD UC15 S1 | UC15-S1-P1..P3 |
| 9 | UC15 Instalar y actualizar el framework | S2 ACTUALIZACION DEL METODO | SSD UC15 S2 | UC15-S2-P1..P3 |
| 10 | UC15 Instalar y actualizar el framework | S3 INSTALACION CONSISTENTE | SSD UC15 S3 | UC15-S3-P1..P2 |
| 11 | UC15 Instalar y actualizar el framework | S4 DISCREPANCIA INSTALADO DECLARADO | SSD UC15 S4 | UC15-S4-P1..P2 |

## 1. Domain-to-Software Transformation Map

| Domain Concept | Software Class/Interface | Divergence | Rationale |
|---|---|---|---|
| Phase | `FlowManifest` (`PhaseManifest`) + `FlowMap` | split | A phase is documented by a readable FlowMap and configured by FlowManifest; both stay aligned on step ids and gates (I36, AD-017). |
| FlowMap | `FlowMap` (NEW in E4 class in `method.flows`) | none | Direct mapping of the readable map with phase and stepIds; parity compares it with FlowManifest (AD-017). |
| FlowManifest | `FlowManifest` | none | Existing machine manifest class gains validation and map comparison operations (AD-017, I36). |
| Step | `FlowManifest` (`StepRoute`) + `StepContractDocument` + `StateDocument` | split | Routing metadata, step contract validation and working-memory step lists remain separated as in E3 (I6, I37). |
| Gate | `FlowManifest` (`GateToken`) + `ApprovalRegistry` | split | Gate grammar remains manifest data; approval registry is unchanged by extension until execution (I1, I36). |
| Check | `FlowManifest` (`CheckSpec`) + `CheckEngine` | split | Declarative checks remain data plus engine; flow extension validates contract sections and schema ids before checks run (I37). |
| Rubric | `RubricDocument` | none | New rubrics keep identity and weight; extension validates them under the rubrics area (I20). |
| Contract | `ContractDocument` + `StepContractDocument` | split | Cross-cutting agreements vs step contracts with six required sections (I37). |
| Skill | `SkillManifest` | renamed | Skill identity (name, description, version) is validated on skill extension (I24). |
| ArtifactDefinition | `SchemaCatalog` (`ArtifactSpec`) | renamed | Schema-level artifact definitions are consulted to verify produced artifact ids on extension (I22). |
| Schema | `SchemaCatalog` | renamed | Active schema remains the authority for artifact ids and templates (I15, I22). |
| SeedMirror | `DomainPaths.seedMirrorPath` + `ParityChecker` | split | DomainPaths resolves the seed mirror path; ParityChecker compares it against the project copy (AD-018, I38). |
| ParityCheck | `ParityChecker` (NEW in E4 class in `execution.parity`) | renamed | New class holds read-only parity entry point and comparisons for schema mirror and flow parity (AD-018, I38, I39). |
| ParityFinding | `ParityChecker` (`findings` result item) | embedded | Findings have no behavior yet; path and kind travel in the parity result instead of an anemic class (I38, I39). |
| MethodRevision | `Installation` (`installedRevision`/`declaredRevision`) + `SchemaCatalog` | split | Installation stores the pinned revision and declared revision; the method files stay in the installed submodule/schema catalog (AD-019, I40, I41). |
| Installation | `Installation` (NEW in E4 class in `execution.paths`) | none | Direct mapping of the project's pinned submodule installation with path, installed/declared revision and status (AD-019). |
| Domain | `DomainPaths` + `DomainConfig` + `StateDocument` | split | Existing domain concepts remain; installation does not rewrite domain artifacts (I40). |
| Artifact | `ArtifactRecord` + `DomainPaths` | split | Lifecycle record remains unchanged by extension, parity and install/update postconditions (I12, I40). |
| Approval | `ApprovalRecord` | renamed | Approval records remain unchanged by extension/parity/install read-only paths (I5, I39). |
| JournalEntry | `JournalRecord` + `JournalIndex` | split | Journal evidence remains unchanged by E4 operations except no journal writes are required in the scenarios (I13, I14). |
| Ledger | `LedgerDocument` | renamed | Ledger remains unchanged by install/update and extension checks (I8, I40). |
| Evidence | embedded attribute (`JournalRecord.raw`, result findings) | attribute-to-field | Evidence stays embedded; parity findings and error results carry their own path/kind data (I38, I39). |

## 2. Responsibility Assignment Matrix

| Software Class | Knowing Responsibilities | Doing Responsibilities | Driven By |
|---|---|---|---|
| `PhaseDriver` | Current phase, flow extension rules, collaborator references (`FlowManifest`, `FlowMap`, `SchemaCatalog`, `ParityChecker`) | Validate and apply declarative flow extensions; delegate extension contract validation and parity; reject mismatches/incomplete contracts without partial state | UC12-S1-P1..P4, UC12-S2-P1..P3, UC12-S3-P1..P3, UC12-S4-P1..P3; I6, I20, I22, I24, I36, I37; AD-017 |
| `FlowManifest` | Phase routing, step routes, gates, check specs, manifest version | Validate extension against phase manifest and compare manifest with FlowMap; return validated extension or mismatch findings | UC12-S1-P1, UC12-S1-P3, UC12-S2-P2, UC12-S3-P1..P2, UC12-S4-P2; I36, I37 |
| `FlowMap` | Phase and stepIds of the readable flow map | Keep readable map aligned with FlowManifest; unchanged on rejected extensions | UC12-S1-P1, UC12-S1-P4, UC12-S2-P2, UC12-S3-P2, UC12-S4-P2; I36 |
| `SchemaCatalog` | Active schema artifact ids, templates, instructions | Provide `templateFor`/artifact-id lookup used to validate produced artifacts; supply method files for installation; unchanged by parity | UC12-S1-P2, UC12-S4-P1, UC14-S1-P2..P3, UC14-S2-P3, UC14-S3-P3, UC15-S1-P2, UC15-S3-P2, UC15-S4-P2; I15, I22, I37 |
| `ParityChecker` | Parity scopes, schema/flow copies, findings model | Run read-only parity check; compare schema mirror and flow parity; report findings by path/kind; return green, failed or warnings result | UC12-S1-P3, UC12-S2-P2, UC14-S1-P1..P3, UC14-S2-P1..P3, UC14-S3-P1..P3; I21, I22, I36, I38, I39; AD-018 |
| `DomainPaths` | Router, config, schema candidates and seed mirror path | Resolve seed mirror path for parity and installation; keep path resolution unchanged | UC14-S1-P1, UC15-S1-P2; I9, I21, I38 |
| `Installation` | Project installation path, installed revision, declared revision, status | Install framework at revision, update revision preserving artifacts, verify installed versus declared revision; report mismatch | UC15-S1-P1..P3, UC15-S2-P1..P3, UC15-S3-P1..P2, UC15-S4-P1..P2; I40, I41; AD-019 |
| `StepContractDocument` | Step contract sections (inputs, output, preconditions, rubric, evidence, anti-patterns) | Supply contract content validated by PhaseDriver on extension | UC12-S1-P2, UC12-S4-P1; I6, I37 |
| `ContractDocument` | Transversal contract kind, path, rules | Supply cross-cutting rules when an extension contract references them | UC12-S1-P2; I13, I22 |
| `SkillManifest` | Skill identity (name, description, version) and procedure | Register and validate a skill extension | UC12-S2-P1; I24 |
| `RubricDocument` | Rubric criteria, weight, evidence expectations | Register and validate a rubric extension | UC12-S2-P1; I20 |
| `ArtifactRecord` | Artifact id, path, status and lifecycle fields | Remain unchanged by extension rejection, parity and installation/update | UC12-S1-P4, UC12-S2-P3, UC12-S3-P3, UC12-S4-P3, UC14-S1-P3, UC14-S2-P3, UC14-S3-P3, UC15-S1-P2..P3, UC15-S2-P2, UC15-S3-P2, UC15-S4-P2; I12, I40 |
| `ApprovalRecord` | Phase, step, canonical token, token, hashes and date | Remain unchanged by E4 checks/install/update | UC12-S1-P4, UC12-S2-P3, UC12-S3-P3, UC12-S4-P3, UC14-S1-P3, UC14-S2-P3, UC15-S1-P3, UC15-S2-P3, UC15-S3-P2, UC15-S4-P2; I4, I5 |
| `JournalRecord` | Note type, step, date, chars, raw evidence, file | Remain unchanged by E4 operations (no journal writes in scenarios) | UC12-S3-P3, UC12-S4-P3, UC15-S1-P3, UC15-S2-P3; I13, I14 |
| `LedgerDocument` | Iteration records and calibration metadata | Remain unchanged by install/update | UC15-S2-P3; I8 |

## 3. Postcondition Traceability Matrix

| OC Ref | Postcondition | Satisfied By | Status |
|---|---|---|---|
| UC12-S1-P1 | El nuevo `Step` quedo asociado a la `Phase` en el `FlowMap` y en el `FlowManifest` con el mismo `stepId` y los mismos `Gate` declarados (I36). | `PhaseDriver.extendFlow` -> `FlowManifest.validateExtension`; `FlowMap` | Assigned |
| UC12-S1-P2 | El contrato del `Step` contiene las seis secciones obligatorias y todos los `ArtifactDefinition` que declara como producidos existen en el `Schema` activo (I22, I37). | `PhaseDriver.validateStepContract`; `SchemaCatalog.templateFor` | Assigned |
| UC12-S1-P3 | `checkFlowParity(phase)` devolvio paridad verde y la operacion devolvio `flowExtended(phase, parityStatus)`; la `Phase` quedo ejecutable (I36). | `ParityChecker.checkFlowParity`; `PhaseDriver.extendFlow` result | Assigned |
| UC12-S1-P4 | No se modifico ningun `Artifact` ya persistido ni ningun `Step` ajeno a la extension. | `PhaseDriver`; `FlowMap`, `FlowManifest`, `ArtifactRecord` unchanged outside extension | Assigned |
| UC12-S2-P1 | La `Skill` o `Rubric` quedo registrada en el flujo activo con su identidad declarada y asociada al `Step` o `Phase` correspondiente (I20, I24). | `PhaseDriver.extendFlow` -> `validateSkillOrRubric`; `SkillManifest`, `RubricDocument` | Assigned |
| UC12-S2-P2 | `FlowMap` y `FlowManifest` siguen declarando los mismos step ids y gates, y `checkFlowParity(phase)` devolvio paridad verde (I36). | `FlowManifest.validateExtension`; `ParityChecker.checkFlowParity` | Assigned |
| UC12-S2-P3 | La operacion devolvio `flowExtended(phase, parityStatus)`; ningun `Artifact` de dominio ni `Approval` cambio de estado. | `PhaseDriver.extendFlow` result; `ArtifactRecord`, `ApprovalRecord` unchanged | Assigned |
| UC12-S3-P1 | La operacion se rechazo con `flowParityMismatch(findings)` enumerando los step ids o gates divergentes (I36). | `PhaseDriver.extendFlow` -> `FlowManifest.compareMapAndManifest` | Assigned |
| UC12-S3-P2 | `FlowMap` y `FlowManifest` conservaron su contenido previo; no se creo ningun `Step` ni contrato nuevo (I6, I36). | `FlowManifest`, `FlowMap` unchanged; `PhaseDriver` | Assigned |
| UC12-S3-P3 | No se modifico ningun `Artifact`, `Gate`, `Approval` ni `JournalEntry`; la `Phase` no quedo ejecutable a medias. | `PhaseDriver`; `ArtifactRecord`, `Gate`, `ApprovalRecord`, `JournalRecord` unchanged | Assigned |
| UC12-S4-P1 | La operacion se rechazo con `invalidStepContract(step, findings)` indicando las secciones ausentes o los artifact ids desconocidos (I37). | `PhaseDriver.validateStepContract`; `SchemaCatalog.templateFor` | Assigned |
| UC12-S4-P2 | El `Step` no quedo asociado a la `Phase`; `FlowMap`, `FlowManifest`, gates y contrato previo permanecieron sin cambios (I6, I36). | `FlowManifest`, `FlowMap` unchanged; `PhaseDriver` | Assigned |
| UC12-S4-P3 | No se creo ni modifico ningun `Artifact`, `Approval` ni `JournalEntry`. | `PhaseDriver`; `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged | Assigned |
| UC14-S1-P1 | `compareSchemaMirror()` comparo host y `SeedMirror` sin encontrar ficheros ausentes ni diferencias de contenido; como maximo registro avisos de formato EOL/BOM (I21, I38). | `ParityChecker.compareSchemaMirror`; `DomainPaths.seedMirrorPath` | Assigned |
| UC14-S1-P2 | `compareFlowParity()` confirmo que step ids, gates, contratos y artifact ids producidos estan alineados entre `FlowMap`, `FlowManifest`, `Schema` y contratos (I22, I36, I37). | `ParityChecker.compareFlowParity`; `FlowManifest`, `FlowMap`, `SchemaCatalog` | Assigned |
| UC14-S1-P3 | La operacion devolvio `parityResult(ok=true, errors=[], warnings=[])`; ningun `Artifact`, `Approval`, `Schema` ni `SeedMirror` fue modificado (I39). | `ParityChecker.checkParity`; `ArtifactRecord`, `ApprovalRecord`, `SchemaCatalog` unchanged | Assigned |
| UC14-S2-P1 | `compareSchemaMirror()` y/o `compareFlowParity()` reportaron `ParityFinding` por cada ruta afectada, separando `missing`/`content` de `format` (I38, I39). | `ParityChecker.compareSchemaMirror` / `compareFlowParity` | Assigned |
| UC14-S2-P2 | La operacion devolvio `parityFailed(errors)`; la paridad no es verde y el cambio del metodo no se considera terminado (I39). | `ParityChecker.checkParity` | Assigned |
| UC14-S2-P3 | No se modifico `Schema`, `SeedMirror`, `FlowMap`, `FlowManifest`, `Artifact` ni `Approval` durante la comprobacion. | `ParityChecker` read-only; `SchemaCatalog`, `FlowMap`, `FlowManifest`, `ArtifactRecord`, `ApprovalRecord` unchanged | Assigned |
| UC14-S3-P1 | `compareSchemaMirror()` reporto solo `ParityFinding` de tipo `format`; no hay findings `missing` ni `content` (I21, I38). | `ParityChecker.compareSchemaMirror` | Assigned |
| UC14-S3-P2 | La operacion devolvio `parityPassedWithWarnings(warnings)`; la paridad se considera verde con avisos no bloqueantes (I38, I39). | `ParityChecker.checkParity` | Assigned |
| UC14-S3-P3 | No se modifico `Schema`, `SeedMirror` ni ningun `Artifact`; los avisos no bloquean el cambio como terminado. | `ParityChecker` read-only; `SchemaCatalog`, `ArtifactRecord` unchanged | Assigned |
| UC15-S1-P1 | Se creo una `Installation` del proyecto consumidor fijada a la `MethodRevision` indicada; `Installation.installedRevision` coincide con `MethodRevision.id` (I40, I41). | `Installation.installFramework` | Assigned |
| UC15-S1-P2 | La `Installation` incluye metodo y ejecucion de la misma revision; el `SeedMirror` y el esquema activo quedan disponibles sin reescribir los `Artifact` de dominio existentes (I21, I40). | `Installation.installFramework`; `DomainPaths.seedMirrorPath`, `SchemaCatalog`; `ArtifactRecord` unchanged | Assigned |
| UC15-S1-P3 | La operacion devolvio `frameworkInstalled(revision, method, execution)`; no se creo ni modifico ningun `Artifact`, `Approval` ni `JournalEntry` del dominio. | `Installation.installFramework` result; `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged | Assigned |
| UC15-S2-P1 | La `Installation` existente paso a fijar la nueva `MethodRevision`; `installedRevision` se actualizo a `revision` (I40). | `Installation.updateFramework` | Assigned |
| UC15-S2-P2 | El metodo y la ejecucion se actualizaron en la misma revision; los `Artifact` de dominio existentes conservaron su contenido y estado sin reescritura (I40). | `Installation.updateFramework`; `ArtifactRecord` unchanged | Assigned |
| UC15-S2-P3 | La operacion devolvio `frameworkUpdated(revision)`; no se modifico `Approval`, `JournalEntry` ni `Ledger` del dominio. | `Installation.updateFramework` result; `ApprovalRecord`, `JournalRecord`, `LedgerDocument` unchanged | Assigned |
| UC15-S3-P1 | `compareInstalledAndDeclaredRevision()` comparo la revision instalada con la declarada y encontro coincidencia (I41). | `Installation.verifyInstallation` | Assigned |
| UC15-S3-P2 | La operacion devolvio `installationConsistent(revision)`; ningun `Artifact`, `Approval`, `Schema` ni `Installation` fue modificado. | `Installation.verifyInstallation`; `ArtifactRecord`, `ApprovalRecord`, `SchemaCatalog`, `Installation` unchanged | Assigned |
| UC15-S4-P1 | La operacion devolvio `installationMismatch(installedRevision, declaredRevision)` con ambas revisiones (I41). | `Installation.verifyInstallation` | Assigned |
| UC15-S4-P2 | No se modifico `Installation`, `MethodRevision`, `Artifact`, `Approval` ni `Schema`; la discrepancia no se resolvio en silencio a otra revision (I41). | `Installation.verifyInstallation`; `Installation`, `ArtifactRecord`, `ApprovalRecord`, `SchemaCatalog` unchanged | Assigned |

**TBD rationale:** none; all 32 postconditions are assigned (0 TBD). UC15 is a slice and has no DSD/UCR, but its operations are mapped to `Installation` in section 2 and section 7.

## 4. Pattern Candidate List

| Hotspot | Domain Evidence | Candidate Pattern | Intent Fit | Participant Mapping |
|---|---|---|---|---|
| Parity compares two scopes (schema mirror and flow documents) and returns one result | UC14 S1-S3, VP-007, I38-I39, AD-018; parity check has distinct schema-mirror and flow-parity comparisons | Strategy | Encapsulates each comparison scope behind the same `checkParity` entry point, keeping read-only checks interchangeable and testable | Context: `ParityChecker`; Strategies: `compareSchemaMirror`, `compareFlowParity`; Result: findings/status; Client: Contribuidor |
| Installation pins a method snapshot revision and compares installed vs declared | UC15 S1-S4, I40-I41, AD-019; MethodRevision captures method state and Installation keeps the pin | Memento | Keeps a revision snapshot outside domain artifacts and allows verification without rewriting state | Originator: method repository / `SchemaCatalog`; Memento: `MethodRevision` (stored revision); Caretaker: `Installation`; Client: proyecto consumidor |
| Flow extension must reject mismatches or incomplete contracts without partial state | UC12 S3/S4, I36-I37, AD-017; validation combines contract sections, artifact ids and map/manifest parity | Chain of Responsibility | Runs ordered validation checks (`validateFlowExtension`, `validateStepContract`, parity) and stops at the first rejection before persistence | Handler chain: `PhaseDriver.extendFlow`; Steps: `FlowManifest.validateExtension`, `SchemaCatalog.templateFor`, `ParityChecker.checkFlowParity`; Client: Contribuidor |

## 5. Transformation Rationale

- **FlowMap is a new read-only map class in `method.flows`.** The readable flow map and machine FlowManifest are distinct documents with aligned identifiers, so both map directly and parity validates them; no new package is introduced (AD-017, I36, I37).
- **ParityChecker owns read-only parity in the existing `execution.parity` package.** `check_parity.py` already lives in that package but had no class diagram; E4 adds `ParityChecker` with `checkParity`, `checkFlowParity`, `compareSchemaMirror` and `compareFlowParity`, returning findings/status without writing (AD-018, I38, I39). Trade-off: findings stay embedded in the result until a separate finding type is justified.
- **Installation owns the project-level revision pin in `execution.paths`.** The domain MethodRevision maps to `Installation.installedRevision`/`declaredRevision` plus the installed method files in `SchemaCatalog`/`DomainPaths`; no new package is needed and domain artifacts are never rewritten on update (AD-019, I40, I41).
- **PhaseDriver composes extension validation without partial persistence.** `PhaseDriver.extendFlow` delegates manifest/map checks to FlowManifest, artifact-id checks to SchemaCatalog and parity to ParityChecker; validation failures return explicit findings and leave flows/artifacts untouched (AD-017, I36, I37). Trade-off: PhaseDriver gains extension coordination; EP-010 tracks a future scaffolding helper.
- **SeedMirror is split between path resolution and comparison.** `DomainPaths.seedMirrorPath` resolves the shipped seed location and `ParityChecker` compares the copies; keeping path resolution out of the checker preserves Information Expert and the package boundary (AD-018, I38).
- **Package edges are inward and acyclic.** E4 adds `orchestration.phases -> execution.parity` and `orchestration.phases -> storage.schema` in the package diagram; no new packages or layers are introduced.
- **Pattern candidates are tied to evidence.** Strategy (parity scope), Memento (revision pin) and Chain of Responsibility (ordered extension validation) are candidates; no class explosion is forced in 9B.

## 6. Operation Name Registry

| SSD Operation | Design Operation / Entry Point | Classifier / Owner |
|---|---|---|
| UC12 `extendFlow(phase, extension)` | `PhaseDriver.extendFlow` + `FlowManifest.validateExtension` + `ParityChecker.checkFlowParity` | `PhaseDriver` (NEW in E4) / `FlowManifest`, `ParityChecker` |
| UC14 `checkParity()` | `ParityChecker.checkParity` | `ParityChecker` (NEW in E4 class) |
| UC15 `installFramework(revision)` | `Installation.installFramework` | `Installation` (NEW in E4 class) |
| UC15 `updateFramework(revision)` | `Installation.updateFramework` | `Installation` (NEW in E4 class) |
| UC15 `verifyInstallation()` | `Installation.verifyInstallation` | `Installation` (NEW in E4 class) |

## 7. Design Operations NEW in E4

| Design Operation | Class | Package | Scenario / Registry Use |
| :--- | :--- | :--- | :--- |
| `extendFlow(phase, extension)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC12 S1-S4 |
| `validateStepContract(step, contract)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC12 S1/S4 (self) |
| `validateSkillOrRubric(extension)` | `PhaseDriver` | `elvenforge.orchestration.phases` | UC12 S2 (self) |
| `validateExtension(phase, extension)` | `FlowManifest` | `elvenforge.method.flows` | UC12 S1/S2/S4 |
| `compareMapAndManifest(phase)` | `FlowManifest` | `elvenforge.method.flows` | UC12 S3 |
| `checkParity()` | `ParityChecker` (NEW in E4 class) | `elvenforge.execution.parity` | UC14 S1-S3 |
| `checkFlowParity(phase)` | `ParityChecker` | `elvenforge.execution.parity` | UC12 S1/S2 |
| `compareSchemaMirror()` | `ParityChecker` | `elvenforge.execution.parity` | UC14 S1-S3 (self) |
| `compareFlowParity()` | `ParityChecker` | `elvenforge.execution.parity` | UC14 S1-S3 (self) |
| `seedMirrorPath(schema)` | `DomainPaths` | `elvenforge.execution.paths` | UC14 S1, UC15 S1 |
| `installFramework(revision)` | `Installation` (NEW in E4 class) | `elvenforge.execution.paths` | UC15 S1 |
| `updateFramework(revision)` | `Installation` | `elvenforge.execution.paths` | UC15 S2 |
| `verifyInstallation()` | `Installation` | `elvenforge.execution.paths` | UC15 S3/S4 |

## Validation Checklist

- [x] Every domain concept in scope mapped to a software class/interface
- [x] Every divergence from the domain model explicitly justified
- [x] Every software class has at least one responsibility assigned
- [x] Every Operation Contract postcondition covered in the traceability matrix (32 of 32)
- [x] Unassigned postconditions explicitly marked as TBD with rationale (0 TBD)
- [x] Every pattern candidate has problem evidence from the domain model
- [x] Pattern participants mapped to domain concepts
- [x] Transformation consistent with package boundaries from step 8
- [x] Traceability preserved from design elements back to domain concepts
- [x] Method signatures, algorithms, and implementation details are absent
- [x] New design operations in E4 are marked `NEW in E4` in class diagrams and recorded in section 7
