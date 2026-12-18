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
| E8-2 | Every subdomain diagram shows its complete own classes and its incoming/outgoing cross-references to other subdomains using `package.name` aliases. | `01 Business Modeling/Domain Model.md`; `01 Business Modeling/Domain Semantics.md` |
| E8-3 | `Trazabilidad` is a new subdomain modeling the end-to-end chain from `ProblemIdea` through requirements, domain/invariants/rules, Iteration Plan tasks, contracts/scenarios/design, tests and code, with `TraceNode` and `TraceLink` as core concepts. | `01 Business Modeling/Domain Model.md`; `01 Business Modeling/Domain Semantics.md`; `01 Business Modeling/Domain Invariants.md` |
| E8-4 | `03 Design/Data Model` is modeled as the self-describing documentation data-layer metamodel: `DocumentationMetamodel` and `DocumentArtifact` distinguish metamodel and instance levels; `.md` artifacts are traceable instances and the Data Model includes itself as self-referential instance, not as the product database schema. | `01 Business Modeling/Domain Model.md`; `01 Business Modeling/Domain Invariants.md` |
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
class "Trazabilidad.PlanTask" as Trazabilidad_PlanTask <<crossref>>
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
Iteration "1" *-- "0..*" Trazabilidad_PlanTask : planifica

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
4. E8 keeps the General Model centered on the `Proceso` module and renders references to other subdomains as `package.name` cross-reference aliases; each subdomain diagram mirrors its incoming and outgoing cross-references, and the new `Trazabilidad` subdomain models the documentation data metamodel, `.md` artifacts and the end-to-end trace chain.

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
class "Trazabilidad.PlanTask" as Trazabilidad_PlanTask <<crossref>>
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
Iteration "1" *-- "0..*" Trazabilidad_PlanTask : planifica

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
  class ProblemIdea {
    + id
    + statement
    + source
  }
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
  class PlanTask {
    + id
    + scopeId
    + estimateHours
    + status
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
class "Proceso.Iteration" as Proceso_Iteration <<crossref>>
class "Memoria.Artifact" as Memoria_Artifact <<crossref>>
class "Memoria.ArtifactDefinition" as Memoria_ArtifactDefinition <<crossref>>
class "Memoria.JournalEntry" as Memoria_JournalEntry <<crossref>>
class "Memoria.Discipline" as Memoria_Discipline <<crossref>>
class "Memoria.Schema" as Memoria_Schema <<crossref>>
class "Validacion.Contract" as Validacion_Contract <<crossref>>
class "Extension.Publication" as Extension_Publication <<crossref>>

' Asociaciones internas de Trazabilidad
ProblemIdea "1" -- "0..*" TraceNode : origina
TraceLink "*" --> "1" TraceNode : origen
TraceLink "*" --> "1" TraceNode : destino
DocumentArtifact "*" --> "1" DocumentationMetamodel : instancia de
DocumentationMetamodel "1" --> "1" DocumentationMetamodel : se describe a si mismo
DocumentArtifact "0..1" -- "1" TraceNode : se traza como
PlanTask "1" -- "0..*" TraceNode : se traza en

' Cross-references entrantes a Trazabilidad
Proceso_Iteration "1" *-- "0..*" PlanTask : planifica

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
| E8-S2 | Cross-references Proceso/Memoria/Validacion/Extension/Trazabilidad via package.name aliases | I52, I53 | Proceso Semantics, Trazabilidad Semantics |
| E8-S3 | ProblemIdea, TraceNode, TraceLink, PlanTask | I52, I55 | Trazabilidad Semantics |
| E8-S4 | DocumentArtifact, DocumentationMetamodel | I53, I54 | Trazabilidad Semantics |

## Validation Checklist

- [x] Both discovery techniques used (category list + noun phrases)
- [x] No software classes or methods in diagrams
- [x] Out-of-scope concepts excluded
- [x] General Model is present in first section
- [x] One diagram per sub-domain after General Model
- [x] Cross-sub-domain associations outside local package
- [x] No semantics or invariants restated here
