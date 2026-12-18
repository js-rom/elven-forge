# Domain Model

## Related Artifacts

- [Domain Semantics](./Domain%20Semantics.md) — meaning, lifecycles and business behavior
- [Domain Invariants](./Domain%20Invariants.md) — testable constraints with stable ids

> This file owns **structure only**: conceptual classes, attributes, associations and multiplicities.
> Meaning lives in the Domain Semantics; constraints live in the Domain Invariants. Do not restate
> either of them here.

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-15 | First model of the Elven-Forge domain recovered from the implementation: Process, Memory, Validation and Extension. | js-rom |
| E2 draft | 2026-12-16 | E2 delta scoped to S1-S3: Router and SessionBinding added; Domain gains configPath; trace rows for UC08, UC02 and UC01 updated. | js-rom |
| E3 draft | 2026-12-17 | E3 delta scoped to S1-S3: Domain gains working-memory fields; JournalIndex and ArtifactIndex added; trace rows for UC04, UC07 and UC09 updated. | js-rom |
| E4 draft | 2026-12-17 | E4 delta scoped to S1-S3: FlowMap, FlowManifest, SeedMirror, ParityCheck, ParityFinding, MethodRevision and Installation added; trace rows for UC12, UC14 and UC15 updated. | js-rom |
| E5 draft | 2026-12-17 | E5 delta scoped to S1-S3: Transition, DeliveryStep, DeliveryRecord, Command, Subagent, PortabilityCheck and Publication added; trace rows for UC05, UC13 and UC16 updated. | js-rom |
| E6 draft | 2026-12-17 | E6 delta scoped to S1-S2: ProcessStatus and ApprovalEvidence added for UC17 and UC18; trace rows for UC17 and UC18 added; slice upgrades reuse existing concepts. | js-rom |
| E7 draft | 2026-12-17 | E7 delta scoped to S1-S4: QualityFinding, QualityPolicy, QualityGate and QualityAllowlistEntry added for early quality feedback; support/tooling iteration, no new use cases. | js-rom |
| E8 draft | 2026-12-17 | E8 delta scoped to S1-S4: General Model centered on Proceso with package.name cross-references, per-subdomain cross-references, Trazabilidad subdomain and documentation data metamodel (03 Design/Data Model) with .md artifact instances. | js-rom |
| E8 refinement | 2026-12-18 | Split generic `Trazabilidad` from concrete `TrazabilidadArtefactos`: artifact-type dependency tree, evidence, and ProblemIdea/PlanTask moved to the concrete subdomain; generic TraceNode/TraceLink reused. | opencode + User |
| E8 refinement 2 | 2026-12-18 | Split the artifact dependency graph into four subdomains by discipline (`ArtefactosNegocio`, `ArtefactosDiseno`, `ArtefactosUI`, `ArtefactosPruebas`); cross-domain edges are mirrored with `package.name` aliases. | opencode + User |
| E8 refinement 3 | 2026-12-18 | Artifact subdomain diagrams now keep only outgoing cross-references to other artifact subdomains; incoming cross-reference classes and edges were removed. | opencode + User |
| C1 implementation | 2026-12-18 | Construction phase implemented (manifest, step contracts, gates, Deployment Backlog, Construction history): adds Decision C1-1 and marks E3-3 superseded. | js-rom |

## Modeling Goal

The model describes the Elven-Forge product itself: the UP process it enforces (phases, iterations, steps,
gates, approvals), the memory it keeps (domains, schemas, artifacts, journal, ledger, evidence), how it judges
work (checks, rubrics, contracts) and how it extends (skills, adapters). Concepts come from the schema, the
flow manifests, the state templates, the scripts and the contracts; the decisions that shaped the structure
are listed with their evidence.

| Decision | Structure decision | Evidence |
| :--- | :--- | :--- |
| E1-1 | A domain is located by the router entry: `dirname(config_path)`, defaulting to `openspec/artifacts/{domain}/`. | `scripts/paths.py` `domain_dir`; `openspec-convention.md` |
| E1-2 | `artifacts_root` is relative to the repository root; empty means the domain directory. | `scripts/paths.py` `artifacts_root`; `domain-config.template.yaml` |
| E1-3 | An artifact path is derived from the active schema and its placeholders. | `scripts/validate_step.py` `resolve_path`; `storage/SKILL.md` |
| E1-4 | A gate belongs to a step and normalizes to `OK <STEP>[.<SUBGATE>]`; order is strict. | `flows/gates.json`; `scripts/gate.py` |
| E1-5 | Approving and persisting are separate acts; approvals do not duplicate and record optional hashes. | `scripts/gate.py` `append_or_update_approval`; `state.template.yaml` |
| E1-6 | Persistence is per step or batch; master-only, with no iteration folders and no delta merge. | `up-elaboration/SKILL.md`; `openspec-convention.md` |
| E1-7 | Memory has three levels: minimal state, append-only journal, derived index. | `openspec-convention.md` Memory Layout; `build_index.py` |
| E1-8 | Validity is decided by declarative checks per step or artifact plus optional rubrics. | `flows/step-checks.json`, `shared.checks.json`, `*.checks.json`; `validate_step.py` |
| E1-9 | Each step has one step contract and manifests keep parity with the schema. | `scripts/check_parity.py`; `steps/*` |
| E1-10 | Schema seed and host copies are byte-identical except EOL or BOM. | `scripts/check_parity.py` `check_schema_mirror` |
| E1-11 | The ledger records each iteration; a closed iteration is never reopened. | `templates/elaboration-iterations-ledger.json`; `elaboration-history/SKILL.md` |
| E1-12 | The active schema is the authority for paths and disciplines. | `openspec/schemas/default/schema.yaml`; `storage/SKILL.md` |
| E1-13 | Portability lives in adapters; a step contract does not depend on the CLI. | `adapters/opencode.md`; `agent.md` |
| E1-14 | Skills are portable units with declared identity (name, description, version) in front matter. | `skills/*/SKILL.md`; `skill-registry/SKILL.md` |
| E2-1 | Domain management is explicit: Router entries register each Domain with its config path, and a SessionBinding may pin one active domain per session. | `scripts/paths.py`; `scripts/session_domain.py`; `.atl/sessions/` |
| E2-2 | Inception closes only after every approved artifact of its batch is verified persisted; an incomplete batch blocks the handover. | `skills/up-inception/SKILL.md`; `contracts/handoff-inception-elaboration.md`; `scripts/validate_step.py` |
| E2-3 | Starting a project registers the domain in the router and initializes its state before the first step is offered. | `scripts/paths.py`; `scripts/session_domain.py`; `templates/state.template.yaml` |
| E3-1 | Current step resolution: `current_step` while still pending, otherwise the first pending step; only the active step's contract is loaded. | `skills/up-elaboration/SKILL.md`; `skills/up-inception/SKILL.md`; `scripts/gate.py` |
| E3-2 | Recovery resolves the active domain, reads its working memory and latest journal entries, treats indexes as derived and stays read-only over state, approvals, artifacts and journal. | `docs/03-how-it-runs.md`; `skills/storage/SKILL.md`; `skills/storage/openspec-convention.md`; `scripts/build_index.py` |
| E3-3 | Superseded by C1-1: construction was declared as a phase without manifest or step contracts in v1; its flow stayed TBD until the construction phase was implemented (EP-005). | `docs/flow/construction.md`; `flows/construction.checks.json`; `02 Requirements/Architectural Analysis/Architectural Decisions.md` |
| E4-1 | Flow extension is declarative: a new step, skill or rubric updates its contract, the readable FlowMap and the machine FlowManifest/Gates while keeping identifiers aligned with the active Schema. | `flows/elaboration.flow.yaml`; `flows/elaboration.checks.json`; `scripts/check_parity.py` `check_phase`; `docs/flow/steps-elaboration.md` |
| E4-2 | Parity compares the host schema and flow data with the seed mirror shipped in the submodule: missing/content differences are errors, EOL/BOM differences are format warnings, and findings are reported per path and kind. | `scripts/check_parity.py` `check_schema_mirror`; `docs/03-how-it-runs.md` |
| E4-3 | Installation and update use a pinned git submodule revision; moving to a method revision changes method and execution without rewriting domain artifacts, and the installed revision can be checked against the declared one. | `docs/git-submodules.md`; `README.md`; `docs/03-how-it-runs.md` |
| E5-1 | Transition is declared as a phase but v1 defines no transition manifest or step contracts; deployment, migration, training and stabilization remain delivery steps with approval and evidence per step, and the flow stays TBD (EP-005). | `docs/flow/transition.md`; `02 Requirements/use-cases/UC05 Ejecutar la transición.md`; `docs/03-how-it-runs.md` |
| E5-2 | Porting the method to another CLI maps commands, skills and subagents to an Adapter and a PortabilityCheck verifies that steps execute with the same Contract as the reference adapter; step contracts do not change per CLI. | `adapters/opencode.md`; `skills/up-elaboration/SKILL.md`; `docs/03-how-it-runs.md` |
| E5-3 | Publication declares a coherent, reproducible MethodRevision for third parties: parity must be green and the iteration closed with its ledger/history evidence, leaving one tagged revision that consumers can use. | `docs/git-submodules.md`; `scripts/check_parity.py`; `skills/elaboration-history/SKILL.md`; `02 Requirements/use-cases/UC16 Publicar una versión del framework.md` |
| E6-1 | Process status is a derived read-only view of the active domain: phase, iteration, active and pending steps and pending artifacts; with several active domains the active one is named and the others are listed without changing the selection or mutating state. | `skills/storage/SKILL.md`; `templates/state.template.yaml`; `scripts/paths.py`; `02 Requirements/use-cases/UC17 Consultar el estado del proceso.md` |
| E6-2 | Approval evidence is a consultable read-only record that combines Approval entries (phase, step, canonical token, date) with related journal decisions; it is derived on read from approvals and journal indexes, never reconstructed from memory or mutated. | `templates/state.template.yaml`; `scripts/build_index.py`; `02 Requirements/use-cases/UC18 Consultar la evidencia de aprobaciones.md` |
| E7-1 | Early quality feedback is scoped to the iteration's changed lines of test and production code; legacy findings on untouched lines are reported as debt but do not block. | `contracts/quality.md`; `steps/elaboration/14b-tdd.md`; `scripts/quality_report.py` |
| E7-2 | Under blocking quality policy, any new non-allowlisted finding of type BUG, VULNERABILITY, SECURITY_HOTSPOT or CODE_SMELL blocks progression regardless of severity; allowlist entries are exact-location false-positive or reviewed-safe evidence records. | `contracts/quality.md`; `scripts/quality_report.py`; `scripts/test_gates.py` |
| E7-3 | Early quality feedback is read-only local analysis through SonarQube MCP Server official + SonarQube for IDE Connected Mode (`analyze_file_list`); it never replaces the final server quality gate at 14B/14D and an unavailable bridge is never recorded as a pass. | `contracts/quality.md`; `steps/elaboration/14b-tdd.md`; `steps/elaboration/14d-conformance.md` |
| E8-1 | The General Model is centered on the `Proceso` module; references to other subdomains are cross-references with `package.name` aliases (`Memoria.Domain`, `Validacion.Contract`, `Extension.Publication`, `Trazabilidad.TraceLink`, etc.) and do not duplicate external attributes. | `01 Business Modeling/Domain Model.md`; `skills/packages-logical-view` |
| E8-2 | Every subdomain diagram shows its complete own classes and the cross-references it declares to other subdomains using `package.name` aliases; concrete artifact subdomains show only outgoing cross-references (E8-6). | `01 Business Modeling/Domain Model.md`; `01 Business Modeling/Domain Semantics.md` |
| E8-3 | `Trazabilidad` is the generic traceability subdomain: `TraceNode`, `TraceLink`, `DocumentArtifact` and `DocumentationMetamodel` define the vocabulary for nodes, directed links, documentation instances and metamodel self-description; concrete artifact types do not live here. | `01 Business Modeling/Domain Model.md`; `01 Business Modeling/Domain Semantics.md`; `01 Business Modeling/Domain Invariants.md` |
| E8-4 | `03 Design/Data Model` is modeled as the self-describing documentation data-layer metamodel: `DocumentationMetamodel` and `DocumentArtifact` distinguish metamodel and instance levels; `.md` artifacts are traceable instances and the Data Model includes itself as self-referential instance, not as the product database schema. | `01 Business Modeling/Domain Model.md`; `01 Business Modeling/Domain Invariants.md` |
| E8-5 | `TrazabilidadArtefactos` is the concrete traceability implementation: `ArtifactType`, `ArtifactDependency` and `DependencyEvidence` model the directed artifact-type dependency graph; `ProblemIdea` and `PlanTask` move here from generic `Trazabilidad`; concrete nodes and edges project to generic `TraceNode` and `TraceLink`. | `01 Business Modeling/Domain Model.md`; `01 Business Modeling/Domain Semantics.md`; `01 Business Modeling/Domain Invariants.md`; E23 artifact dependency survey |
| E8-6 | The artifact dependency graph is split into four artifact subdomains by discipline (`ArtefactosNegocio`, `ArtefactosDiseno`, `ArtefactosUI`, `ArtefactosPruebas`); each diagram contains its local dependencies plus outgoing cross-references to other artifact subdomains using `package.name` aliases; incoming cross-references are not duplicated in the target diagram. | `01 Business Modeling/Domain Model.md`; `01 Business Modeling/Domain Semantics.md` |
| C1-1 | Construction declares its own FlowMap, FlowManifest, step contracts and gates: each iteration designs and verifies one fully dressed use case (`S1`) plus one deployment/environment task (`D1`) as a delta over the architecture baseline, with deployability checked before iteration close. | `flows/construction.flow.yaml`; `flows/construction.checks.json`; `steps/construction/`; `skills/up-construction/SKILL.md`; `skills/deployment-readiness/SKILL.md`; `docs/flow/construction.md` |

## General Model

```plantuml
@startuml
hide empty methods
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<crossref>> #F7F7F7
}

package "Proceso" {
  class Phase {
    + id: PhaseId
    + name
  }
  class Iteration {
    + id: IterationId
    + status
  }
  class Step {
    + id: StepId
    + title
    + contractPath
  }
  class FlowMap {
    + phase
    + stepIds
  }
  class FlowManifest {
    + phase
    + version
  }
  class Gate {
    + canonical
    + subgates
  }
  class Approval {
    + phase
    + step
    + canonical
    + token
    + draftHash
    + persistedHash
    + at: DateTime
  }
  class Budget {
    + tokens
    + toolCalls
    + wallClockMinutes
  }
  class Transition {
    + id
    + status
  }
  class DeliveryStep {
    + kind
    + status
  }
  class ProcessStatus {
    + activeDomain
    + phase
    + iteration
    + activeStep
    + pendingSteps
    + pendingArtifacts
  }
}

' Cross-references externas: alias paquete.nombre
class "Memoria.Domain" as Memoria_Domain <<crossref>>
class "Memoria.ArtifactDefinition" as Memoria_ArtifactDefinition <<crossref>>
class "Memoria.Artifact" as Memoria_Artifact <<crossref>>
class "Memoria.JournalEntry" as Memoria_JournalEntry <<crossref>>
class "Memoria.Ledger" as Memoria_Ledger <<crossref>>
class "Memoria.JournalIndex" as Memoria_JournalIndex <<crossref>>
class "Validacion.Check" as Validacion_Check <<crossref>>
class "Validacion.Rubric" as Validacion_Rubric <<crossref>>
class "Validacion.Contract" as Validacion_Contract <<crossref>>
class "Validacion.ParityCheck" as Validacion_ParityCheck <<crossref>>
class "Extension.Publication" as Extension_Publication <<crossref>>
class "TrazabilidadArtefactos.PlanTask" as TrazabilidadArtefactos_PlanTask <<crossref>>
class "Trazabilidad.TraceNode" as Trazabilidad_TraceNode <<crossref>>

' Asociaciones internas de Proceso
Phase "1" *-- "1..*" Iteration
Phase "1" *-- "1..*" Step : ordena
Iteration "1" -- "1" Phase
Iteration "1" *-- "0..1" Budget
Step "0..1" -- "0..1" Budget : override
Phase "1" -- "0..1" FlowMap : se documenta en
Phase "1" -- "0..1" FlowManifest : se configura en
FlowMap "1" -- "1" FlowManifest : refleja
Step "1" *-- "0..*" Gate : declara
Gate "1" *-- "0..*" Approval : se registra como
Approval "*" --> "1" Step : aprueba
Phase "1" -- "0..1" Transition : se ejecuta en
Transition "1" *-- "1..*" DeliveryStep : conduce
DeliveryStep "1" -- "0..*" Approval : requiere
ProcessStatus "*" --> "0..1" Step : paso en curso

' Salidas de Proceso hacia otros subdominios (cross-references salientes)
Step "1" *-- "0..*" Validacion_Check : declara
Step "1" -- "0..1" Validacion_Rubric : evalua con
Step "1" *-- "0..*" Memoria_ArtifactDefinition : produce
Step "1" -- "0..1" Validacion_Contract : se rige por
ProcessStatus "*" --> "1" Memoria_Domain : describe
ProcessStatus "1" -- "0..*" Memoria_Artifact : pendientes
Iteration "1" *-- "0..1" Memoria_JournalIndex : resume
FlowManifest "0..1" -- "0..*" Validacion_ParityCheck : se valida con
Iteration "1" *-- "0..*" TrazabilidadArtefactos_PlanTask : planifica

' Entradas a Proceso desde otros subdominios (cross-references entrantes)
Memoria_Domain "1" *-- "0..1" Transition : ejecuta
Memoria_JournalEntry "*" --> "0..1" Iteration : pertenece a
Memoria_Ledger "1" o-- "0..*" Iteration : registra
Extension_Publication "*" --> "1" Iteration : certifica cierre de
Trazabilidad_TraceNode "*" --> "0..1" Step : representa
@enduml
```

## Workflow Trace

1. Conceptual classes identified from the schema (`schema.yaml`, `state.template.yaml`), the flow manifests
   (`gates.json`, `step-checks.json`, `shared.checks.json`), the scripts (`paths.py`, `gate.py`, `validate_step.py`,
   `check_parity.py`, `build_index.py`), the contracts and the skill front matter.
2. UML classes drawn with attributes only; no software classes, no methods.
3. Associations and attributes added with multiplicities and a label on every cross-concept relation.
4. E8 keeps the General Model centered on the `Proceso` module and renders references to other subdomains as `package.name` cross-reference aliases; each subdomain diagram mirrors the cross-references it owns, and concrete artifact subdomains show only outgoing cross-references. `Trazabilidad` keeps generic nodes, links and documentation metamodel concepts, `TrazabilidadArtefactos` owns `ProblemIdea`, `PlanTask` and the artifact-type projection, and the real artifact dependency graph is split across `ArtefactosNegocio`, `ArtefactosDiseno`, `ArtefactosUI` and `ArtefactosPruebas` with outgoing cross-domain aliases.

## Sub-domain Diagrams

### Sub-domain Proceso

```plantuml
@startuml
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<crossref>> #F7F7F7
}
package "Proceso" {
  class Phase {
    + id
    + name
  }
  class Iteration {
    + id
    + status
  }
  class Step {
    + id
    + title
    + contractPath
  }
  class FlowMap {
    + phase
    + stepIds
  }
  class FlowManifest {
    + phase
    + version
  }
  class Gate {
    + canonical
    + subgates
  }
  class Approval {
    + phase
    + step
    + canonical
    + token
    + draftHash
    + persistedHash
    + at
  }
  class Budget {
    + tokens
    + toolCalls
    + wallClockMinutes
  }
  class Transition {
    + id
    + status
  }
  class DeliveryStep {
    + kind
    + status
  }
  class ProcessStatus {
    + activeDomain
    + phase
    + iteration
    + activeStep
    + pendingSteps
    + pendingArtifacts
  }
}

class "Memoria.Domain" as Memoria_Domain <<crossref>>
class "Memoria.ArtifactDefinition" as Memoria_ArtifactDefinition <<crossref>>
class "Memoria.Artifact" as Memoria_Artifact <<crossref>>
class "Memoria.JournalEntry" as Memoria_JournalEntry <<crossref>>
class "Memoria.Ledger" as Memoria_Ledger <<crossref>>
class "Memoria.JournalIndex" as Memoria_JournalIndex <<crossref>>
class "Validacion.Check" as Validacion_Check <<crossref>>
class "Validacion.Rubric" as Validacion_Rubric <<crossref>>
class "Validacion.Contract" as Validacion_Contract <<crossref>>
class "Validacion.ParityCheck" as Validacion_ParityCheck <<crossref>>
class "Extension.Publication" as Extension_Publication <<crossref>>
class "TrazabilidadArtefactos.PlanTask" as TrazabilidadArtefactos_PlanTask <<crossref>>
class "Trazabilidad.TraceNode" as Trazabilidad_TraceNode <<crossref>>

Phase "1" *-- "1..*" Iteration
Phase "1" *-- "1..*" Step : ordena
Iteration "1" -- "1" Phase
Iteration "1" *-- "0..1" Budget
Step "0..1" -- "0..1" Budget : override
Phase "1" -- "0..1" FlowMap : se documenta en
Phase "1" -- "0..1" FlowManifest : se configura en
FlowMap "1" -- "1" FlowManifest : refleja
Phase "1" -- "0..1" Transition : se ejecuta en
Transition "1" *-- "1..*" DeliveryStep : conduce
DeliveryStep "1" -- "0..*" Approval : requiere
ProcessStatus "*" --> "0..1" Step : paso en curso
Step "1" *-- "0..*" Gate : declara
Gate "1" *-- "0..*" Approval : se registra como
Approval "*" --> "1" Step : aprueba

' Cross-references salientes de Proceso
Step "1" *-- "0..*" Validacion_Check : declara
Step "1" -- "0..1" Validacion_Rubric : evalua con
Step "1" *-- "0..*" Memoria_ArtifactDefinition : produce
Step "1" -- "0..1" Validacion_Contract : se rige por
ProcessStatus "*" --> "1" Memoria_Domain : describe
ProcessStatus "1" -- "0..*" Memoria_Artifact : pendientes
Iteration "1" *-- "0..1" Memoria_JournalIndex : resume
FlowManifest "0..1" -- "0..*" Validacion_ParityCheck : se valida con
Iteration "1" *-- "0..*" TrazabilidadArtefactos_PlanTask : planifica

' Cross-references entrantes a Proceso
Memoria_Domain "1" *-- "0..1" Transition : ejecuta
Memoria_JournalEntry "*" --> "0..1" Iteration : pertenece a
Memoria_Ledger "1" o-- "0..*" Iteration : registra
Extension_Publication "*" --> "1" Iteration : certifica cierre de
Trazabilidad_TraceNode "*" --> "0..1" Step : representa
@enduml
```

### Sub-domain Memoria

```plantuml
@startuml
skinparam classAttributeIconSize 0
package "Memoria" {
  class Domain {
    + name
    + configPath
    + phase
    + iteration
    + status
    + artifactsRoot
    + currentStep
    + lastApprovedStep
    + approvedSteps
    + pendingSteps
    + summary
  }
  class Router {
    + path
  }
  class SessionBinding {
    + sessionId
    + boundAt
  }
  class Schema {
    + name
    + version
  }
  class SeedMirror {
    + path
  }
  class Discipline {
    + name
  }
  class ArtifactDefinition {
    + id
    + pathTemplate
    + template
    + instruction
    + requires
  }
  class Artifact {
    + id
    + path
    + status
    + created_at_step
  }
  class JournalEntry {
    + type
    + step
    + date
    + chars
    + raw
  }
  class Ledger {
    + last_updated
    + method
  }
  class Evidence {
    + reference
  }
  class JournalIndex {
    + iteration
    + entries
  }
  class ArtifactIndex {
    + entries
  }
  class DeliveryRecord {
    + summary
    + recordedAt
  }
  class ApprovalEvidence {
    + phase
    + step
    + token
    + approvedAt
    + journalEntries
  }
}

class "Proceso.Step" as Proceso_Step <<crossref>>
class "Proceso.Iteration" as Proceso_Iteration <<crossref>>
class "Proceso.ProcessStatus" as Proceso_ProcessStatus <<crossref>>
class "Validacion.Check" as Validacion_Check <<crossref>>
class "Validacion.Contract" as Validacion_Contract <<crossref>>
class "Validacion.ParityCheck" as Validacion_ParityCheck <<crossref>>
class "Extension.MethodRevision" as Extension_MethodRevision <<crossref>>
class "Extension.Installation" as Extension_Installation <<crossref>>
class "Extension.Publication" as Extension_Publication <<crossref>>
class "Trazabilidad.DocumentArtifact" as Trazabilidad_DocumentArtifact <<crossref>>
class "Trazabilidad.TraceNode" as Trazabilidad_TraceNode <<crossref>>

Domain "1" --> "1" Schema : usa
Domain "1" *-- "0..*" DeliveryRecord : conserva
ApprovalEvidence "*" --> "1" Domain : pertenece a
ApprovalEvidence "*" o-- "0..*" JournalEntry : decisiones
Schema "1" -- "0..1" SeedMirror : se distribuye como
Domain "1" *-- "0..*" Artifact : registra
Domain "1" *-- "0..*" JournalEntry : registra
Domain "1" *-- "0..1" Ledger
Domain "1" *-- "0..1" ArtifactIndex : deriva
Router "1" o-- "0..*" Domain : enruta
SessionBinding "*" --> "1" Domain : fija
Schema "1" *-- "1..*" Discipline
Schema "1" *-- "1..*" ArtifactDefinition
Discipline "1" o-- "0..*" ArtifactDefinition : agrupa
Artifact "*" --> "1" ArtifactDefinition : instancia
JournalEntry "*" o-- "0..*" Evidence : contiene
JournalIndex "1" o-- "0..*" JournalEntry : indiza
ArtifactIndex "1" o-- "0..*" Artifact : inventaria
ArtifactIndex "1" o-- "0..*" JournalEntry : enlaza
' Cross-references entrantes a Memoria
Proceso_Step "1" *-- "0..*" ArtifactDefinition : produce
Proceso_ProcessStatus "*" --> "1" Domain : describe
Proceso_ProcessStatus "1" -- "0..*" Artifact : pendientes
Proceso_Iteration "1" *-- "0..1" JournalIndex : resume
Validacion_Check "*" --> "0..1" ArtifactDefinition : valida
Extension_MethodRevision "1" o-- "0..*" SeedMirror : incluye
Extension_Installation "1" -- "0..*" Domain : sirve
Extension_Publication "*" o-- "1..*" Evidence : respalda
Trazabilidad_DocumentArtifact "*" --> "1" Artifact : materializa
Trazabilidad_TraceNode "*" --> "0..1" Artifact : referencia
Trazabilidad_TraceNode "*" --> "0..1" ArtifactDefinition : tipo de
Trazabilidad_TraceNode "*" --> "0..1" JournalEntry : evidencia

' Cross-references salientes de Memoria
Domain "1" *-- "0..1" Proceso_Transition : ejecuta
JournalEntry "*" --> "0..1" Proceso_Iteration : pertenece a
Ledger "1" o-- "0..*" Proceso_Iteration : registra
Domain "1" -- "0..*" Validacion_Contract : se rige por
Schema "1" -- "0..*" Validacion_ParityCheck : se verifica con
@enduml
```

### Sub-domain Validacion

```plantuml
@startuml
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<crossref>> #F7F7F7
}
package "Validacion" {
  class Check {
    + kind
    + spec
  }
  class Rubric {
    + criteria
    + weight
  }
  class Contract {
    + kind
    + rules
  }
  class ParityCheck {
    + scope
    + status
    + contentDifferences
    + formatDifferences
  }
  class ParityFinding {
    + path
    + kind
  }
  class QualityFinding {
    + rule
    + kind
    + severity
    + component
    + line
    + source
  }
  class QualityPolicy {
    + scope
    + blockingTypes
    + mode
  }
  class QualityGate {
    + gate
    + verdict
    + scope
  }
  class QualityAllowlistEntry {
    + rule
    + component
    + line
    + reason
    + approvedBy
    + date
  }
}

class "Proceso.Step" as Proceso_Step <<crossref>>
class "Proceso.FlowManifest" as Proceso_FlowManifest <<crossref>>
class "Memoria.ArtifactDefinition" as Memoria_ArtifactDefinition <<crossref>>
class "Memoria.Artifact" as Memoria_Artifact <<crossref>>
class "Memoria.Schema" as Memoria_Schema <<crossref>>
class "Memoria.SeedMirror" as Memoria_SeedMirror <<crossref>>
class "Extension.Skill" as Extension_Skill <<crossref>>
class "Extension.PortabilityCheck" as Extension_PortabilityCheck <<crossref>>
class "Extension.Publication" as Extension_Publication <<crossref>>
class "Trazabilidad.TraceNode" as Trazabilidad_TraceNode <<crossref>>

' Asociaciones internas de Validacion
ParityCheck "1" *-- "0..*" ParityFinding : reporta
QualityGate "1" *-- "0..*" QualityFinding : agrega
QualityPolicy "1" --> "0..*" QualityGate : evalua
QualityAllowlistEntry "*" o-- "0..1" QualityFinding : justifica

' Cross-references entrantes a Validacion
Proceso_Step "1" *-- "0..*" Check : declara
Proceso_Step "1" -- "0..1" Rubric : evalua con
Proceso_Step "1" -- "0..1" Contract : se rige por
Proceso_FlowManifest "0..1" -- "0..*" ParityCheck : se valida con
Memoria_Schema "1" -- "0..*" ParityCheck : se verifica con
Memoria_SeedMirror "1" -- "0..*" ParityCheck : se compara en
Extension_Skill "0..*" -- "0..*" Contract : aplica
Extension_PortabilityCheck "*" --> "1..*" Contract : compara
Extension_Publication "*" --> "1..*" ParityCheck : exige
Trazabilidad_TraceNode "*" --> "0..1" Contract : referencia

' Cross-references salientes de Validacion
Check "*" --> "0..1" Memoria_ArtifactDefinition : valida
@enduml
```

### Sub-domain Extension

```plantuml
@startuml
skinparam classAttributeIconSize 0
package "Extension" {
  class Skill {
    + name
    + version
  }
  class Adapter {
    + cli
  }
  class MethodRevision {
    + id: RevisionId
    + version
  }
  class Installation {
    + path
    + installedRevision
    + status
  }
  class Command {
    + name
    + purpose
  }
  class Subagent {
    + name
    + role
  }
  class PortabilityCheck {
    + status
    + referenceAdapter
  }
  class Publication {
    + tag
    + status
    + publishedAt
  }
}

class "Proceso.Iteration" as Proceso_Iteration <<crossref>>
class "Memoria.SeedMirror" as Memoria_SeedMirror <<crossref>>
class "Memoria.Evidence" as Memoria_Evidence <<crossref>>
class "Memoria.Domain" as Memoria_Domain <<crossref>>
class "Validacion.Contract" as Validacion_Contract <<crossref>>
class "Validacion.ParityCheck" as Validacion_ParityCheck <<crossref>>
class "Trazabilidad.TraceNode" as Trazabilidad_TraceNode <<crossref>>

Skill "0..*" -- "0..*" Contract : aplica
Adapter "1" -- "0..*" Skill : expone
Adapter "1" *-- "0..*" Command : expone
Adapter "1" *-- "0..*" Subagent : expone
Adapter "1" -- "0..*" PortabilityCheck : se verifica con
MethodRevision "1" o-- "0..*" Skill : incluye
MethodRevision "1" -- "0..*" Publication : se publica como
Installation "1" --> "1" MethodRevision : fija
' Cross-references entrantes a Extension
Trazabilidad_TraceNode "*" --> "0..1" Publication : referencia

' Cross-references salientes de Extension
Skill "0..*" -- "0..*" Validacion_Contract : aplica
PortabilityCheck "*" --> "1..*" Validacion_Contract : compara
MethodRevision "1" o-- "0..*" Memoria_SeedMirror : incluye
Publication "*" --> "1" Proceso_Iteration : certifica cierre de
Publication "*" --> "1..*" Validacion_ParityCheck : exige
Publication "*" o-- "1..*" Memoria_Evidence : respalda
Installation "1" -- "0..*" Memoria_Domain : sirve
@enduml
```

### Sub-domain Trazabilidad

```plantuml
@startuml
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<crossref>> #F7F7F7
}
package "Trazabilidad" {
  class TraceNode {
    + id
    + kind
    + phase
    + artifactPath
    + format
    + status
  }
  class TraceLink {
    + id
    + relation
    + rationale
  }
  class DocumentArtifact {
    + path
    + format
    + discipline
    + phase
  }
  class DocumentationMetamodel {
    + name
    + version
    + scope
    + selfDescribing
  }
}

class "Proceso.Step" as Proceso_Step <<crossref>>
class "Memoria.Artifact" as Memoria_Artifact <<crossref>>
class "Memoria.ArtifactDefinition" as Memoria_ArtifactDefinition <<crossref>>
class "Memoria.JournalEntry" as Memoria_JournalEntry <<crossref>>
class "Memoria.Discipline" as Memoria_Discipline <<crossref>>
class "Memoria.Schema" as Memoria_Schema <<crossref>>
class "Validacion.Contract" as Validacion_Contract <<crossref>>
class "Extension.Publication" as Extension_Publication <<crossref>>
class "TrazabilidadArtefactos.ProblemIdea" as TrazabilidadArtefactos_ProblemIdea <<crossref>>
class "TrazabilidadArtefactos.PlanTask" as TrazabilidadArtefactos_PlanTask <<crossref>>
class "TrazabilidadArtefactos.ArtifactType" as TrazabilidadArtefactos_ArtifactType <<crossref>>
class "TrazabilidadArtefactos.ArtifactDependency" as TrazabilidadArtefactos_ArtifactDependency <<crossref>>

' Asociaciones internas de Trazabilidad
TraceLink "*" --> "1" TraceNode : origen
TraceLink "*" --> "1" TraceNode : destino
DocumentArtifact "*" --> "1" DocumentationMetamodel : instancia de
DocumentationMetamodel "1" --> "1" DocumentationMetamodel : se describe a si mismo
DocumentArtifact "0..1" -- "1" TraceNode : se traza como

' Cross-references entrantes a Trazabilidad
TrazabilidadArtefactos_ProblemIdea "1" -- "0..*" TraceNode : origina
TrazabilidadArtefactos_PlanTask "1" -- "0..*" TraceNode : se traza en
TrazabilidadArtefactos_ArtifactType "1" -- "1" TraceNode : se representa como
TrazabilidadArtefactos_ArtifactDependency "1" -- "1" TraceLink : se representa como

' Cross-references salientes de Trazabilidad
TraceNode "*" --> "0..1" Proceso_Step : representa
DocumentArtifact "*" --> "1" Memoria_Artifact : materializa
TraceNode "*" --> "0..1" Memoria_Artifact : referencia
TraceNode "*" --> "0..1" Memoria_ArtifactDefinition : tipo de
TraceNode "*" --> "0..1" Memoria_JournalEntry : evidencia
DocumentationMetamodel "*" --> "1" Memoria_Schema : describe
DocumentationMetamodel "*" --> "0..*" Memoria_Discipline : organiza
TraceNode "*" --> "0..1" Validacion_Contract : referencia
TraceNode "*" --> "0..1" Extension_Publication : referencia
@enduml
```

### Sub-domain TrazabilidadArtefactos

#### Artifact Dependency Metamodel

The concrete artifact dependency graph is split across the four artifact subdomains below (`ArtefactosNegocio`, `ArtefactosDiseno`, `ArtefactosUI`, `ArtefactosPruebas`). Every cross-domain edge is rendered only as an outgoing cross-reference from the consumer subdomain using a `package.name` alias; the target diagram does not duplicate it.

```plantuml
@startuml
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<crossref>> #F7F7F7
}
package "TrazabilidadArtefactos" {
  class ArtifactType {
    + id
    + name
    + discipline
    + phase
  }
  class ArtifactDependency {
    + id
    + relation
    + targetCardinality
    + rationale
  }
  class DependencyEvidence {
    + reference
    + locator
    + evidenceKind
  }
  class ProblemIdea {
    + id
    + statement
    + source
  }
  class PlanTask {
    + id
    + scopeId
    + estimateHours
    + status
  }
}

class "Trazabilidad.TraceNode" as Trazabilidad_TraceNode <<crossref>>
class "Trazabilidad.TraceLink" as Trazabilidad_TraceLink <<crossref>>
class "Trazabilidad.DocumentArtifact" as Trazabilidad_DocumentArtifact <<crossref>>
class "Proceso.Iteration" as Proceso_Iteration <<crossref>>

' Asociaciones internas de TrazabilidadArtefactos
ArtifactDependency "*" --> "1" ArtifactType : origen
ArtifactDependency "*" --> "1" ArtifactType : destino
ArtifactDependency "1" *-- "1..*" DependencyEvidence : justificada por

' Cross-references salientes de TrazabilidadArtefactos
ArtifactType "1" -- "1" Trazabilidad_TraceNode : se representa como
ArtifactDependency "1" -- "1" Trazabilidad_TraceLink : se representa como
DependencyEvidence "*" --> "0..1" Trazabilidad_DocumentArtifact : evidencia en
ProblemIdea "1" -- "0..*" Trazabilidad_TraceNode : origina
PlanTask "1" -- "0..*" Trazabilidad_TraceNode : se traza en

' Cross-references entrantes a TrazabilidadArtefactos
Proceso_Iteration "1" *-- "0..*" PlanTask : planifica
@enduml
```

#### Artifact Dependency Evidence


Each row is a directed dependency `source ArtifactType -> target ArtifactType`; all targets have cardinality `MANY` unless another value is explicit. Evidence names the observed citations, links, mappings or executable references; families are listed without turning each identifier into a model class.

| Source artifact type | Depends on (target artifact types) | Card. | Evidence |
| :--- | :--- | :--- | :--- |
| `Vision` | - (root) | - | vision statement |
| `DomainRules` | - (root) | - | legal and regulatory rules |
| `RequirementsRanking` | `UseCaseModel`, `UseCase`, `DomainInvariants`, `DomainRules`, `AcceptancePlan` | MANY | UC, I, RULE and A references |
| `Glossary` | `UseCase`, `DomainInvariants`, `DomainRules` | MANY | UC, I and RULE references; link to Domain Invariants |
| `SupplementarySpecification` | `UseCase`, `DomainInvariants`, `DomainRules` | MANY | UC, I and RULE references |
| `UseCaseModel` | `UseCase`, `SSD`, `OperationContract` | MANY | 45 direct links to use cases, SSDs and operation contracts |
| `UseCase` | `UseCase`, `DomainInvariants`, `DomainRules` | MANY | cross-UC references, I and RULE references |
| `IterationPlan` | `RequirementsRanking`, `UseCaseModel`, `UseCase`, `DomainInvariants`, `DomainRules` | MANY | plan scope, UC, I and RULE references |
| `DomainModel` | `IterationPlan`, `UseCase`, `DomainInvariants`, `DomainSemantics` | MANY | UC and I citations; links to iteration plan, domain semantics and invariants |
| `DomainSemantics` | `DomainSemantics`, `UseCase`, `DomainInvariants`, `DomainModel`, `Glossary` | MANY | self-reference, UC and I citations; links to domain model, invariants and glossary |
| `DomainInvariants` | `UseCase`, `DomainRules` | MANY | `Scope` column (UC) and `Source` column (RULE) |
| `SSD` | `UseCase`, `DomainModel`, `DomainInvariants`, `DomainRules`, `SupplementarySpecification`, `IterationPlan`, `SSD` | MANY | scenario and UC/I/RULE citations; links to use case, domain model, supplementary spec and iteration plan |
| `OperationContract` | `UseCase`, `SSD`, `DomainInvariants`, `DomainRules`, `SupplementarySpecification`, `IterationPlan`, `OperationContract` | MANY | PC, UC, I and RULE references; links to use case, SSD, supplementary spec and iteration plan |
| `ArchitecturalAnalysis` | `Vision`, `UseCase`, `SupplementarySpecification`, `DomainModel`, `DomainSemantics`, `DomainInvariants`, `ArchitecturalDecisions`, `TechnicalMemo` | MANY | source table and driver/UC/I/AD references |
| `ArchitecturalDecisions` | `ArchitecturalAnalysis`, `UseCase`, `DomainInvariants`, `DomainRules`, `ArchitecturalDecisions` | MANY | AD, UC, I and RULE references; link to architectural analysis |
| `TechnicalMemo` | `ArchitecturalAnalysis`, `ArchitecturalDecisions`, `DomainModel`, `DomainSemantics`, `DomainInvariants`, `DomainRules`, `UseCase`, `OperationContract`, `SupplementarySpecification`, `TechnicalMemo`, `UITechnologyMapping` | MANY | memo links, UC/I/RULE/AD/DD references |
| `DomainToDesignTransition` | `IterationPlan`, `DomainModel`, `DomainInvariants`, `UseCase`, `SSD`, `OperationContract`, `ArchitecturalAnalysis`, `ArchitecturalDecisions`, `DesignDecisions`, `LogicalPackages` | MANY | scenario queue, PC, UC/I/AD/DD references and links |
| `UseCaseRealization` | `UseCase`, `UseCaseModel`, `DomainModel`, `DomainInvariants`, `Glossary`, `SSD`, `OperationContract`, `SupplementarySpecification`, `ArchitecturalDecisions`, `DomainToDesignTransition`, `LogicalPackages`, `DesignSequenceDiagram`, `ClassDiagram`, `PackageDiagram`, `IterationPlan`, `UseCaseRealization` | MANY | input links, traceability matrices and design links |
| `DesignSequenceDiagram` | `SSD`, `OperationContract`, `UseCase`, `DomainModel`, `DomainInvariants`, `ClassDiagram` | MANY | scenario and PC references; design class participants |
| `ClassDiagram` | `DomainModel`, `ArchitecturalDecisions`, `DesignDecisions` | MANY | domain classes and design decisions |
| `PackageDiagram` | `LogicalPackages`, `DesignDecisions`, `ArchitectureDelta` | MANY | package catalog and design decisions |
| `LogicalPackages` | `DomainModel`, `UseCase`, `SSD`, `OperationContract`, `ArchitecturalAnalysis`, `ArchitecturalDecisions`, `DesignDecisions`, `UseCaseRealization`, `ClassDiagram`, `PackageDiagram` | MANY | source list and UC/I/AD/DD references |
| `DataModel` | `DomainModel`, `UseCase`, `UseCaseRealization`, `OperationContract`, `DomainInvariants`, `DomainRules`, `DesignDecisions` | MANY | UC/I/RULE references and domain/design inputs |
| `JPAMapping` | `DataModel`, `DomainModel`, `UseCase`, `UseCaseRealization`, `OperationContract`, `DomainInvariants`, `DomainRules`, `ArchitecturalDecisions`, `DesignDecisions`, `SupplementarySpecification` | MANY | data-model links, UC/I/RULE/AD/DD references and source inputs |
| `SWArchitectureDocument` | `ArchitecturalAnalysis`, `ArchitecturalDecisions`, `DomainModel`, `DomainSemantics`, `DomainInvariants`, `UseCase`, `UseCaseRealization`, `DataModel`, `JPAMapping`, `DesignDecisions`, `ProcessView`, `ArchitectureDelta`, `LogicalPackages`, `PackageDiagram`, `TechnicalMemo` | MANY | source table, view links and UC/I/AD/DD references |
| `DesignDecisions` | `ArchitecturalAnalysis`, `ArchitecturalDecisions`, `SWArchitectureDocument`, `UseCase`, `DomainInvariants`, `DomainRules` | MANY | AD refs, UC/I/RULE references and source links |
| `ArchitectureDelta` | `SWArchitectureDocument`, `DesignDecisions`, `ProcessView`, `LogicalPackages`, `ArchitecturalAnalysis`, `ArchitecturalDecisions`, `DomainModel`, `DomainInvariants`, `UseCase`, `SSD` | MANY | delta context, links and UC/I/AD/DD references |
| `ProcessView` | `SWArchitectureDocument`, `DesignDecisions`, `UseCaseRealization`, `UseCase`, `DomainModel`, `DomainInvariants`, `OperationContract`, `ProcessView` | MANY | view links, flow references and UC/I references |
| `DesignSystem` | `Vision`, `SupplementarySpecification` | MANY | design-system scope and requirements |
| `VisualSpec` | `DesignSystem`, `UseCaseModel`, `UseCase`, `SSD` | MANY | state bundles, UC and SSD references |
| `InteractionSpec` | `VisualSpec`, `DesignSystem`, `SSD`, `OperationContract` | MANY | interaction state and contract references |
| `UITechnologyMapping` | `DesignSystem`, `VisualSpec`, `InteractionSpec`, `UseCase`, `SSD`, `OperationContract` | MANY | design and analysis input lists |
| `ImplementationCode` | `DomainInvariants`, `DomainRules`, `UseCase`, `ClassDiagram`, `PackageDiagram`, `DataModel`, `JPAMapping`, `DesignDecisions`, `UseCaseRealization` | MANY | code comments/annotations, package imports and persistence/design bindings |
| `TestPlan` | `IterationPlan`, `UseCaseRealization`, `DomainModel`, `DomainSemantics`, `DomainInvariants`, `DomainRules`, `UseCase`, `SSD`, `OperationContract`, `ArchitecturalDecisions`, `DesignDecisions`, `AcceptancePlan`, `DataModel`, `JPAMapping`, `SWArchitectureDocument`, `DesignSystem`, `InteractionSpec`, `UITechnologyMapping`, `TestPlan` | MANY | input baseline, T/A/PC/UC/I/RULE/AD/DD refs and links |
| `AcceptancePlan` | `IterationPlan`, `UseCase`, `SSD`, `OperationContract`, `DomainModel`, `DomainInvariants`, `DomainRules`, `ArchitecturalAnalysis`, `ArchitecturalDecisions`, `DesignDecisions`, `UseCaseRealization`, `DomainToDesignTransition`, `DataModel`, `JPAMapping`, `SWArchitectureDocument`, `ArchitectureDelta`, `DesignSystem`, `InteractionSpec`, `UITechnologyMapping`, `AcceptancePlan` | MANY | source-artifact list, A/PC/UC/I/RULE/AD/DD references and matrices |
| `UnitTest` | `DomainInvariants`, `TestPlan`, `ImplementationCode` | MANY | invariant mappings, T-IDs and production imports |
| `IntegrationTest` | `DomainInvariants`, `TestPlan`, `AcceptancePlan`, `DataModel`, `JPAMapping`, `ImplementationCode` | MANY | invariant mappings, T/A refs, persistence schema and production imports |
| `AcceptanceTest` | `DomainInvariants`, `AcceptancePlan`, `UseCase`, `ImplementationCode` | MANY | feature tags, A/UC refs and glue imports |
| `TestEvidence` | `TestPlan`, `AcceptancePlan`, `UseCase`, `ArchitecturalDecisions` | MANY | evidence rows and test/acceptance references |
| `IterationVerification` | `IterationPlan`, `TestPlan`, `AcceptancePlan`, `DomainModel`, `DomainInvariants`, `UseCase`, `ArchitecturalDecisions`, `DesignDecisions`, `SWArchitectureDocument`, `ArchitectureDelta`, `UseCaseRealization`, `DataModel`, `JPAMapping`, `DesignSystem`, `InteractionSpec`, `UITechnologyMapping`, `TestEvidence`, `ImplementationCode` | MANY | scope/input list, conformance rows and test quality evidence |

### Sub-domain ArtefactosNegocio

```plantuml
@startuml
hide circle
hide empty members
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<ArtifactType>> #F7F7F7
  BackgroundColor<<crossref>> #F7F7F7
}
package "ArtefactosNegocio" {
  class "Vision" as Vision <<ArtifactType>>
  class "DomainRules" as DomainRules <<ArtifactType>>
  class "RequirementsRanking" as RequirementsRanking <<ArtifactType>>
  class "Glossary" as Glossary <<ArtifactType>>
  class "SupplementarySpecification" as SupplementarySpecification <<ArtifactType>>
  class "UseCaseModel" as UseCaseModel <<ArtifactType>>
  class "UseCase" as UseCase <<ArtifactType>>
  class "IterationPlan" as IterationPlan <<ArtifactType>>
  class "DomainModel" as DomainModel <<ArtifactType>>
  class "DomainSemantics" as DomainSemantics <<ArtifactType>>
  class "DomainInvariants" as DomainInvariants <<ArtifactType>>
  class "SSD" as SSD <<ArtifactType>>
  class "OperationContract" as OperationContract <<ArtifactType>>
  class "ArchitecturalAnalysis" as ArchitecturalAnalysis <<ArtifactType>>
  class "ArchitecturalDecisions" as ArchitecturalDecisions <<ArtifactType>>
  class "TechnicalMemo" as TechnicalMemo <<ArtifactType>>
}

' Outgoing cross-references to other subdomains: package.name aliases
class "ArtefactosUI.UITechnologyMapping" as ArtefactosUI_UITechnologyMapping <<crossref>>

' Local artifact dependencies: A --> B means A depends on B
DomainModel --> DomainSemantics
DomainModel --> DomainInvariants
DomainModel --> IterationPlan
DomainModel --> UseCase
DomainSemantics --> DomainSemantics
DomainSemantics --> UseCase
DomainSemantics --> DomainInvariants
DomainSemantics --> DomainModel
DomainSemantics --> Glossary
DomainInvariants --> UseCase
DomainInvariants --> DomainRules
UseCase --> UseCase
UseCase --> DomainInvariants
UseCase --> DomainRules
UseCaseModel --> UseCase
UseCaseModel --> SSD
UseCaseModel --> OperationContract
SSD --> UseCase
SSD --> DomainModel
SSD --> DomainInvariants
SSD --> DomainRules
SSD --> SupplementarySpecification
SSD --> IterationPlan
SSD --> SSD
OperationContract --> UseCase
OperationContract --> SSD
OperationContract --> DomainInvariants
OperationContract --> DomainRules
OperationContract --> SupplementarySpecification
OperationContract --> IterationPlan
OperationContract --> OperationContract
Glossary --> DomainInvariants
Glossary --> DomainRules
Glossary --> UseCase
SupplementarySpecification --> UseCase
SupplementarySpecification --> DomainInvariants
SupplementarySpecification --> DomainRules
IterationPlan --> RequirementsRanking
IterationPlan --> UseCaseModel
IterationPlan --> UseCase
IterationPlan --> DomainInvariants
IterationPlan --> DomainRules
ArchitecturalAnalysis --> Vision
ArchitecturalAnalysis --> UseCase
ArchitecturalAnalysis --> SupplementarySpecification
ArchitecturalAnalysis --> DomainModel
ArchitecturalAnalysis --> DomainSemantics
ArchitecturalAnalysis --> DomainInvariants
ArchitecturalAnalysis --> ArchitecturalDecisions
ArchitecturalAnalysis --> TechnicalMemo
ArchitecturalDecisions --> ArchitecturalAnalysis
ArchitecturalDecisions --> UseCase
ArchitecturalDecisions --> DomainInvariants
ArchitecturalDecisions --> DomainRules
ArchitecturalDecisions --> ArchitecturalDecisions
TechnicalMemo --> ArchitecturalAnalysis
TechnicalMemo --> ArchitecturalDecisions
TechnicalMemo --> DomainModel
TechnicalMemo --> DomainSemantics
TechnicalMemo --> DomainInvariants
TechnicalMemo --> DomainRules
TechnicalMemo --> UseCase
TechnicalMemo --> OperationContract
TechnicalMemo --> SupplementarySpecification
TechnicalMemo --> TechnicalMemo
' Outgoing cross-references
TechnicalMemo --> ArtefactosUI_UITechnologyMapping
legend bottom
A --> B : A depends on B
Outgoing cross-references use package.name aliases.
end legend
@enduml
```

### Sub-domain ArtefactosDiseno

```plantuml
@startuml
hide circle
hide empty members
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<ArtifactType>> #F7F7F7
  BackgroundColor<<crossref>> #F7F7F7
}
package "ArtefactosDiseno" {
  class "DomainToDesignTransition" as DomainToDesignTransition <<ArtifactType>>
  class "UseCaseRealization" as UseCaseRealization <<ArtifactType>>
  class "DesignSequenceDiagram (DSD)" as DSD <<ArtifactType>>
  class "ClassDiagram" as ClassDiagram <<ArtifactType>>
  class "PackageDiagram" as PackageDiagram <<ArtifactType>>
  class "LogicalPackages" as LogicalPackages <<ArtifactType>>
  class "DataModel" as DataModel <<ArtifactType>>
  class "JPAMapping" as JPAMapping <<ArtifactType>>
  class "SWArchitectureDocument" as SWArchitectureDocument <<ArtifactType>>
  class "DesignDecisions" as DesignDecisions <<ArtifactType>>
  class "ArchitectureDelta" as ArchitectureDelta <<ArtifactType>>
  class "ProcessView" as ProcessView <<ArtifactType>>
}

' Outgoing cross-references to other subdomains: package.name aliases
class "ArtefactosNegocio.ArchitecturalAnalysis" as ArtefactosNegocio_ArchitecturalAnalysis <<crossref>>
class "ArtefactosNegocio.ArchitecturalDecisions" as ArtefactosNegocio_ArchitecturalDecisions <<crossref>>
class "ArtefactosNegocio.DomainInvariants" as ArtefactosNegocio_DomainInvariants <<crossref>>
class "ArtefactosNegocio.DomainModel" as ArtefactosNegocio_DomainModel <<crossref>>
class "ArtefactosNegocio.DomainRules" as ArtefactosNegocio_DomainRules <<crossref>>
class "ArtefactosNegocio.DomainSemantics" as ArtefactosNegocio_DomainSemantics <<crossref>>
class "ArtefactosNegocio.Glossary" as ArtefactosNegocio_Glossary <<crossref>>
class "ArtefactosNegocio.IterationPlan" as ArtefactosNegocio_IterationPlan <<crossref>>
class "ArtefactosNegocio.OperationContract" as ArtefactosNegocio_OperationContract <<crossref>>
class "ArtefactosNegocio.SSD" as ArtefactosNegocio_SSD <<crossref>>
class "ArtefactosNegocio.SupplementarySpecification" as ArtefactosNegocio_SupplementarySpecification <<crossref>>
class "ArtefactosNegocio.TechnicalMemo" as ArtefactosNegocio_TechnicalMemo <<crossref>>
class "ArtefactosNegocio.UseCase" as ArtefactosNegocio_UseCase <<crossref>>
class "ArtefactosNegocio.UseCaseModel" as ArtefactosNegocio_UseCaseModel <<crossref>>

' Local artifact dependencies: A --> B means A depends on B
DomainToDesignTransition --> DesignDecisions
DomainToDesignTransition --> LogicalPackages
UseCaseRealization --> DomainToDesignTransition
UseCaseRealization --> LogicalPackages
UseCaseRealization --> DSD
UseCaseRealization --> ClassDiagram
UseCaseRealization --> PackageDiagram
UseCaseRealization --> UseCaseRealization
DSD --> ClassDiagram
ClassDiagram --> DesignDecisions
PackageDiagram --> LogicalPackages
PackageDiagram --> DesignDecisions
PackageDiagram --> ArchitectureDelta
LogicalPackages --> DesignDecisions
LogicalPackages --> UseCaseRealization
LogicalPackages --> ClassDiagram
LogicalPackages --> PackageDiagram
DataModel --> UseCaseRealization
DataModel --> DesignDecisions
JPAMapping --> DataModel
JPAMapping --> UseCaseRealization
JPAMapping --> DesignDecisions
SWArchitectureDocument --> UseCaseRealization
SWArchitectureDocument --> DataModel
SWArchitectureDocument --> JPAMapping
SWArchitectureDocument --> DesignDecisions
SWArchitectureDocument --> ProcessView
SWArchitectureDocument --> ArchitectureDelta
SWArchitectureDocument --> LogicalPackages
SWArchitectureDocument --> PackageDiagram
DesignDecisions --> SWArchitectureDocument
ArchitectureDelta --> SWArchitectureDocument
ArchitectureDelta --> DesignDecisions
ArchitectureDelta --> ProcessView
ArchitectureDelta --> LogicalPackages
ProcessView --> SWArchitectureDocument
ProcessView --> DesignDecisions
ProcessView --> UseCaseRealization
ProcessView --> ProcessView
' Outgoing cross-references
DomainToDesignTransition --> ArtefactosNegocio_IterationPlan
DomainToDesignTransition --> ArtefactosNegocio_DomainModel
DomainToDesignTransition --> ArtefactosNegocio_DomainInvariants
DomainToDesignTransition --> ArtefactosNegocio_UseCase
DomainToDesignTransition --> ArtefactosNegocio_SSD
DomainToDesignTransition --> ArtefactosNegocio_OperationContract
DomainToDesignTransition --> ArtefactosNegocio_ArchitecturalAnalysis
DomainToDesignTransition --> ArtefactosNegocio_ArchitecturalDecisions
UseCaseRealization --> ArtefactosNegocio_UseCase
UseCaseRealization --> ArtefactosNegocio_UseCaseModel
UseCaseRealization --> ArtefactosNegocio_DomainModel
UseCaseRealization --> ArtefactosNegocio_DomainInvariants
UseCaseRealization --> ArtefactosNegocio_Glossary
UseCaseRealization --> ArtefactosNegocio_SSD
UseCaseRealization --> ArtefactosNegocio_OperationContract
UseCaseRealization --> ArtefactosNegocio_SupplementarySpecification
UseCaseRealization --> ArtefactosNegocio_ArchitecturalDecisions
UseCaseRealization --> ArtefactosNegocio_IterationPlan
DSD --> ArtefactosNegocio_SSD
DSD --> ArtefactosNegocio_OperationContract
DSD --> ArtefactosNegocio_UseCase
DSD --> ArtefactosNegocio_DomainModel
DSD --> ArtefactosNegocio_DomainInvariants
ClassDiagram --> ArtefactosNegocio_DomainModel
ClassDiagram --> ArtefactosNegocio_ArchitecturalDecisions
LogicalPackages --> ArtefactosNegocio_DomainModel
LogicalPackages --> ArtefactosNegocio_UseCase
LogicalPackages --> ArtefactosNegocio_SSD
LogicalPackages --> ArtefactosNegocio_OperationContract
LogicalPackages --> ArtefactosNegocio_ArchitecturalAnalysis
LogicalPackages --> ArtefactosNegocio_ArchitecturalDecisions
DataModel --> ArtefactosNegocio_DomainModel
DataModel --> ArtefactosNegocio_UseCase
DataModel --> ArtefactosNegocio_OperationContract
DataModel --> ArtefactosNegocio_DomainInvariants
DataModel --> ArtefactosNegocio_DomainRules
JPAMapping --> ArtefactosNegocio_DomainModel
JPAMapping --> ArtefactosNegocio_UseCase
JPAMapping --> ArtefactosNegocio_OperationContract
JPAMapping --> ArtefactosNegocio_DomainInvariants
JPAMapping --> ArtefactosNegocio_DomainRules
JPAMapping --> ArtefactosNegocio_ArchitecturalDecisions
JPAMapping --> ArtefactosNegocio_SupplementarySpecification
SWArchitectureDocument --> ArtefactosNegocio_ArchitecturalAnalysis
SWArchitectureDocument --> ArtefactosNegocio_ArchitecturalDecisions
SWArchitectureDocument --> ArtefactosNegocio_DomainModel
SWArchitectureDocument --> ArtefactosNegocio_DomainSemantics
SWArchitectureDocument --> ArtefactosNegocio_DomainInvariants
SWArchitectureDocument --> ArtefactosNegocio_UseCase
SWArchitectureDocument --> ArtefactosNegocio_TechnicalMemo
DesignDecisions --> ArtefactosNegocio_ArchitecturalAnalysis
DesignDecisions --> ArtefactosNegocio_ArchitecturalDecisions
DesignDecisions --> ArtefactosNegocio_UseCase
DesignDecisions --> ArtefactosNegocio_DomainInvariants
DesignDecisions --> ArtefactosNegocio_DomainRules
ArchitectureDelta --> ArtefactosNegocio_ArchitecturalAnalysis
ArchitectureDelta --> ArtefactosNegocio_ArchitecturalDecisions
ArchitectureDelta --> ArtefactosNegocio_DomainModel
ArchitectureDelta --> ArtefactosNegocio_DomainInvariants
ArchitectureDelta --> ArtefactosNegocio_UseCase
ArchitectureDelta --> ArtefactosNegocio_SSD
ProcessView --> ArtefactosNegocio_UseCase
ProcessView --> ArtefactosNegocio_DomainModel
ProcessView --> ArtefactosNegocio_DomainInvariants
ProcessView --> ArtefactosNegocio_OperationContract
legend bottom
A --> B : A depends on B
Outgoing cross-references use package.name aliases.
end legend
@enduml
```

### Sub-domain ArtefactosUI

```plantuml
@startuml
hide circle
hide empty members
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<ArtifactType>> #F7F7F7
  BackgroundColor<<crossref>> #F7F7F7
}
package "ArtefactosUI" {
  class "DesignSystem" as DesignSystem <<ArtifactType>>
  class "VisualSpec" as VisualSpec <<ArtifactType>>
  class "InteractionSpec" as InteractionSpec <<ArtifactType>>
  class "UITechnologyMapping" as UITechnologyMapping <<ArtifactType>>
}

' Outgoing cross-references to other subdomains: package.name aliases
class "ArtefactosNegocio.OperationContract" as ArtefactosNegocio_OperationContract <<crossref>>
class "ArtefactosNegocio.SSD" as ArtefactosNegocio_SSD <<crossref>>
class "ArtefactosNegocio.SupplementarySpecification" as ArtefactosNegocio_SupplementarySpecification <<crossref>>
class "ArtefactosNegocio.UseCase" as ArtefactosNegocio_UseCase <<crossref>>
class "ArtefactosNegocio.UseCaseModel" as ArtefactosNegocio_UseCaseModel <<crossref>>
class "ArtefactosNegocio.Vision" as ArtefactosNegocio_Vision <<crossref>>

' Local artifact dependencies: A --> B means A depends on B
VisualSpec --> DesignSystem
InteractionSpec --> VisualSpec
InteractionSpec --> DesignSystem
UITechnologyMapping --> DesignSystem
UITechnologyMapping --> VisualSpec
UITechnologyMapping --> InteractionSpec
' Outgoing cross-references
DesignSystem --> ArtefactosNegocio_Vision
DesignSystem --> ArtefactosNegocio_SupplementarySpecification
VisualSpec --> ArtefactosNegocio_UseCaseModel
VisualSpec --> ArtefactosNegocio_UseCase
VisualSpec --> ArtefactosNegocio_SSD
InteractionSpec --> ArtefactosNegocio_SSD
InteractionSpec --> ArtefactosNegocio_OperationContract
UITechnologyMapping --> ArtefactosNegocio_UseCase
UITechnologyMapping --> ArtefactosNegocio_SSD
UITechnologyMapping --> ArtefactosNegocio_OperationContract
legend bottom
A --> B : A depends on B
Outgoing cross-references use package.name aliases.
end legend
@enduml
```

### Sub-domain ArtefactosPruebas

```plantuml
@startuml
hide circle
hide empty members
skinparam classAttributeIconSize 0
skinparam class {
  BackgroundColor<<ArtifactType>> #F7F7F7
  BackgroundColor<<crossref>> #F7F7F7
}
package "ArtefactosPruebas" {
  class "TestPlan" as TestPlan <<ArtifactType>>
  class "AcceptancePlan" as AcceptancePlan <<ArtifactType>>
  class "UnitTest" as UnitTest <<ArtifactType>>
  class "IntegrationTest" as IntegrationTest <<ArtifactType>>
  class "AcceptanceTest" as AcceptanceTest <<ArtifactType>>
  class "TestEvidence" as TestEvidence <<ArtifactType>>
  class "ImplementationCode" as ImplementationCode <<ArtifactType>>
  class "IterationVerification" as IterationVerification <<ArtifactType>>
}

' Outgoing cross-references to other subdomains: package.name aliases
class "ArtefactosDiseno.ArchitectureDelta" as ArtefactosDiseno_ArchitectureDelta <<crossref>>
class "ArtefactosDiseno.ClassDiagram" as ArtefactosDiseno_ClassDiagram <<crossref>>
class "ArtefactosDiseno.DataModel" as ArtefactosDiseno_DataModel <<crossref>>
class "ArtefactosDiseno.DesignDecisions" as ArtefactosDiseno_DesignDecisions <<crossref>>
class "ArtefactosDiseno.DomainToDesignTransition" as ArtefactosDiseno_DomainToDesignTransition <<crossref>>
class "ArtefactosDiseno.JPAMapping" as ArtefactosDiseno_JPAMapping <<crossref>>
class "ArtefactosDiseno.PackageDiagram" as ArtefactosDiseno_PackageDiagram <<crossref>>
class "ArtefactosDiseno.SWArchitectureDocument" as ArtefactosDiseno_SWArchitectureDocument <<crossref>>
class "ArtefactosDiseno.UseCaseRealization" as ArtefactosDiseno_UseCaseRealization <<crossref>>
class "ArtefactosNegocio.ArchitecturalAnalysis" as ArtefactosNegocio_ArchitecturalAnalysis <<crossref>>
class "ArtefactosNegocio.ArchitecturalDecisions" as ArtefactosNegocio_ArchitecturalDecisions <<crossref>>
class "ArtefactosNegocio.DomainInvariants" as ArtefactosNegocio_DomainInvariants <<crossref>>
class "ArtefactosNegocio.DomainModel" as ArtefactosNegocio_DomainModel <<crossref>>
class "ArtefactosNegocio.DomainRules" as ArtefactosNegocio_DomainRules <<crossref>>
class "ArtefactosNegocio.DomainSemantics" as ArtefactosNegocio_DomainSemantics <<crossref>>
class "ArtefactosNegocio.IterationPlan" as ArtefactosNegocio_IterationPlan <<crossref>>
class "ArtefactosNegocio.OperationContract" as ArtefactosNegocio_OperationContract <<crossref>>
class "ArtefactosNegocio.SSD" as ArtefactosNegocio_SSD <<crossref>>
class "ArtefactosNegocio.UseCase" as ArtefactosNegocio_UseCase <<crossref>>
class "ArtefactosUI.DesignSystem" as ArtefactosUI_DesignSystem <<crossref>>
class "ArtefactosUI.InteractionSpec" as ArtefactosUI_InteractionSpec <<crossref>>
class "ArtefactosUI.UITechnologyMapping" as ArtefactosUI_UITechnologyMapping <<crossref>>

' Local artifact dependencies: A --> B means A depends on B
TestPlan --> AcceptancePlan
TestPlan --> TestPlan
AcceptancePlan --> AcceptancePlan
UnitTest --> TestPlan
UnitTest --> ImplementationCode
IntegrationTest --> TestPlan
IntegrationTest --> AcceptancePlan
IntegrationTest --> ImplementationCode
AcceptanceTest --> AcceptancePlan
AcceptanceTest --> ImplementationCode
TestEvidence --> TestPlan
TestEvidence --> AcceptancePlan
IterationVerification --> TestPlan
IterationVerification --> AcceptancePlan
IterationVerification --> TestEvidence
IterationVerification --> ImplementationCode
' Outgoing cross-references
TestPlan --> ArtefactosNegocio_IterationPlan
TestPlan --> ArtefactosDiseno_UseCaseRealization
TestPlan --> ArtefactosNegocio_DomainModel
TestPlan --> ArtefactosNegocio_DomainSemantics
TestPlan --> ArtefactosNegocio_DomainInvariants
TestPlan --> ArtefactosNegocio_DomainRules
TestPlan --> ArtefactosNegocio_UseCase
TestPlan --> ArtefactosNegocio_SSD
TestPlan --> ArtefactosNegocio_OperationContract
TestPlan --> ArtefactosNegocio_ArchitecturalDecisions
TestPlan --> ArtefactosDiseno_DesignDecisions
TestPlan --> ArtefactosDiseno_DataModel
TestPlan --> ArtefactosDiseno_JPAMapping
TestPlan --> ArtefactosDiseno_SWArchitectureDocument
TestPlan --> ArtefactosUI_DesignSystem
TestPlan --> ArtefactosUI_InteractionSpec
TestPlan --> ArtefactosUI_UITechnologyMapping
AcceptancePlan --> ArtefactosNegocio_IterationPlan
AcceptancePlan --> ArtefactosNegocio_UseCase
AcceptancePlan --> ArtefactosNegocio_SSD
AcceptancePlan --> ArtefactosNegocio_OperationContract
AcceptancePlan --> ArtefactosNegocio_DomainModel
AcceptancePlan --> ArtefactosNegocio_DomainInvariants
AcceptancePlan --> ArtefactosNegocio_DomainRules
AcceptancePlan --> ArtefactosNegocio_ArchitecturalAnalysis
AcceptancePlan --> ArtefactosNegocio_ArchitecturalDecisions
AcceptancePlan --> ArtefactosDiseno_DesignDecisions
AcceptancePlan --> ArtefactosDiseno_UseCaseRealization
AcceptancePlan --> ArtefactosDiseno_DomainToDesignTransition
AcceptancePlan --> ArtefactosDiseno_DataModel
AcceptancePlan --> ArtefactosDiseno_JPAMapping
AcceptancePlan --> ArtefactosDiseno_SWArchitectureDocument
AcceptancePlan --> ArtefactosDiseno_ArchitectureDelta
AcceptancePlan --> ArtefactosUI_DesignSystem
AcceptancePlan --> ArtefactosUI_InteractionSpec
AcceptancePlan --> ArtefactosUI_UITechnologyMapping
UnitTest --> ArtefactosNegocio_DomainInvariants
IntegrationTest --> ArtefactosNegocio_DomainInvariants
IntegrationTest --> ArtefactosDiseno_DataModel
IntegrationTest --> ArtefactosDiseno_JPAMapping
AcceptanceTest --> ArtefactosNegocio_DomainInvariants
AcceptanceTest --> ArtefactosNegocio_UseCase
TestEvidence --> ArtefactosNegocio_UseCase
TestEvidence --> ArtefactosNegocio_ArchitecturalDecisions
ImplementationCode --> ArtefactosNegocio_DomainInvariants
ImplementationCode --> ArtefactosNegocio_DomainRules
ImplementationCode --> ArtefactosNegocio_UseCase
ImplementationCode --> ArtefactosDiseno_ClassDiagram
ImplementationCode --> ArtefactosDiseno_PackageDiagram
ImplementationCode --> ArtefactosDiseno_DataModel
ImplementationCode --> ArtefactosDiseno_JPAMapping
ImplementationCode --> ArtefactosDiseno_DesignDecisions
ImplementationCode --> ArtefactosDiseno_UseCaseRealization
IterationVerification --> ArtefactosNegocio_IterationPlan
IterationVerification --> ArtefactosNegocio_DomainModel
IterationVerification --> ArtefactosNegocio_DomainInvariants
IterationVerification --> ArtefactosNegocio_UseCase
IterationVerification --> ArtefactosNegocio_ArchitecturalDecisions
IterationVerification --> ArtefactosDiseno_DesignDecisions
IterationVerification --> ArtefactosDiseno_SWArchitectureDocument
IterationVerification --> ArtefactosDiseno_ArchitectureDelta
IterationVerification --> ArtefactosDiseno_UseCaseRealization
IterationVerification --> ArtefactosDiseno_DataModel
IterationVerification --> ArtefactosDiseno_JPAMapping
IterationVerification --> ArtefactosUI_DesignSystem
IterationVerification --> ArtefactosUI_InteractionSpec
IterationVerification --> ArtefactosUI_UITechnologyMapping
legend bottom
A --> B : A depends on B
Outgoing cross-references use package.name aliases.
end legend
@enduml
```

## Trace to Use Cases

| Use Case | Concepts | Invariants | Semantics |
| :--- | :--- | :--- | :--- |
| UC11 | Artifact, ArtifactDefinition, Domain, Schema, Discipline, JournalEntry, Evidence | I9, I10, I11, I12, I13, I14, I15, I16, I17 | Memoria Semantics |
| UC06 | Step, Gate, Approval, Phase, Iteration | I1, I2, I3, I4, I5, I13 | Proceso Semantics |
| UC10 | Check, Rubric, Artifact, ArtifactDefinition, Evidence | I10, I11, I18, I19, I20 | Validación Semantics |
| UC03 | Phase, Iteration, Step, Budget, Contract, JournalEntry, Ledger | I3, I6, I7, I8, I12, I13, I14, I16, I17, I19, I22 | Proceso Semantics, Memoria Semantics |
| UC04 | Phase, Iteration, Step, Gate, Approval, Budget, Contract | I3, I6, I7, I8, I31 | Proceso Semantics |
| UC05 | Phase, Iteration, Step, Gate, Approval, Contract, Transition, DeliveryStep, DeliveryRecord, Evidence | I3, I6, I7, I8, I42, I43 | Proceso Semantics, Memoria Semantics |
| UC01 | Domain, Router, Schema, Artifact | I9, I15, I26, I27, I29 | Memoria Semantics |
| UC02 | Phase, Iteration, Step, Gate, Approval, JournalEntry, Ledger, Domain | I1, I2, I3, I4, I5, I7, I8, I12, I13, I14, I28 | Proceso Semantics, Memoria Semantics |
| UC07 | Router, SessionBinding, Domain, Step, JournalEntry, JournalIndex, ArtifactIndex, Artifact, Evidence | I9, I13, I14, I25, I26, I30, I32, I33, I34, I35 | Memoria Semantics, Proceso Semantics |
| UC08 | Domain, Router, SessionBinding, Schema, Discipline | I9, I15, I25, I26, I27 | Memoria Semantics |
| UC09 | Domain, Phase, Step, Contract | I3, I6, I7, I30 | Proceso Semantics, Memoria Semantics |
| UC12 | Step, FlowMap, FlowManifest, Gate, Check, Contract, Skill, Rubric, ArtifactDefinition | I6, I19, I20, I22, I24, I36, I37 | Proceso Semantics, Validación Semantics, Extensión Semantics |
| UC13 | Adapter, Command, Subagent, Skill, Contract, PortabilityCheck | I23, I24, I44 | Extensión Semantics |
| UC14 | Schema, SeedMirror, FlowMap, FlowManifest, ParityCheck, ParityFinding, Evidence | I15, I21, I22, I36, I38, I39 | Validación Semantics, Memoria Semantics |
| UC15 | Installation, MethodRevision, Domain, Schema, SeedMirror, Skill, Adapter | I21, I24, I40, I41 | Extensión Semantics, Memoria Semantics |
| UC16 | MethodRevision, Publication, ParityCheck, Iteration, Ledger, Evidence, Schema, SeedMirror | I8, I21, I39, I45, I46 | Extensión Semantics, Validación Semantics, Memoria Semantics |
| UC17 | Domain, Router, ProcessStatus, Phase, Iteration, Step, Artifact | I9, I25, I26, I30, I47 | Proceso Semantics, Memoria Semantics |
| UC18 | Domain, ApprovalEvidence, Approval, JournalEntry, JournalIndex, Evidence | I5, I13, I14, I35, I48 | Proceso Semantics, Memoria Semantics |
| E7-S1 | QualityFinding, QualityPolicy, QualityGate, QualityAllowlistEntry, Check, Contract, Evidence | I49, I50, I51 | Validación Semantics |
| E7-S3 | QualityFinding, QualityPolicy, QualityGate, QualityAllowlistEntry, Check, Evidence | I49, I50, I51 | Validación Semantics |
| E8-S1 | Phase, Iteration, Step, FlowMap, FlowManifest, Gate, Approval, Budget, Transition, DeliveryStep, ProcessStatus | I1-I8, I30, I47 | Proceso Semantics |
| E8-S2 | Cross-references Proceso/Memoria/Validacion/Extension/Trazabilidad/TrazabilidadArtefactos/ArtefactosNegocio/ArtefactosDiseno/ArtefactosUI/ArtefactosPruebas via package.name aliases | I52, I53, I62 | Proceso Semantics, Trazabilidad Semantics, Trazabilidad de Artefactos Semantics |
| E8-S3 | TraceNode, TraceLink, ArtifactType, ArtifactDependency, DependencyEvidence, ProblemIdea, PlanTask | I52, I55, I57, I58, I59, I60, I61, I62 | Trazabilidad Semantics, Trazabilidad de Artefactos Semantics |
| E8-S4 | DocumentArtifact, DocumentationMetamodel | I53, I54 | Trazabilidad Semantics |

## Validation Checklist

- [x] Both discovery techniques used (category list + noun phrases)
- [x] No software classes or methods in diagrams
- [x] Out-of-scope concepts excluded
- [x] General Model is present in first section
- [x] Each sub-domain has its diagram after General Model; `TrazabilidadArtefactos` carries the metamodel and evidence
- [x] Cross-sub-domain associations outside local package
- [x] Generic Trazabilidad and concrete TrazabilidadArtefactos split with cross-references
- [x] Artifact dependency graph split into `ArtefactosNegocio`, `ArtefactosDiseno`, `ArtefactosUI` and `ArtefactosPruebas`
- [x] Cross-domain artifact dependencies shown only as outgoing `package.name` cross-references
- [x] Evidence table records cardinality and evidence for the artifact dependency edges
- [x] No semantics or invariants restated here
