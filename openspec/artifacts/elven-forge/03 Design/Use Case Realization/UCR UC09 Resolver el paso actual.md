# Use Case Realization - UC09 Resolver el paso actual

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realizacion materializa UC09 Resolver el paso actual en el diseno de objetos: PhaseDriver resuelve el paso activo desde StateDocument y FlowManifest, y carga unicamente el contrato del paso activo mediante loadStepContract. La operacion es read-only: no modifica current_step, approved_steps, aprobaciones, artefactos, journal ni ledger; devuelve currentStep(step, contract) o noPendingStep(phase). No se anade ningun elemento de diseno fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC09%20Resolver%20el%20paso%20actual.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC09%20Resolver%20el%20paso%20actual.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC09%20Resolver%20el%20paso%20actual%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E3)](../Logical%20View/03%20E3%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E3; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC09 Resolver el paso actual - S1](../Logical%20View/DSD%20UC09%20Resolver%20el%20paso%20actual%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC09 Resolver el paso actual - S2](../Logical%20View/DSD%20UC09%20Resolver%20el%20paso%20actual%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC09 Resolver el paso actual - S3](../Logical%20View/DSD%20UC09%20Resolver%20el%20paso%20actual%20-%20S3.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases class diagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.storage.conventions class diagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)
  - [elvenforge.method.flows class diagram](../Logical%20View/elvenforge.method.flows.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief 1-3 | S1 - PASO ACTUAL PENDIENTE | SSD UC09 Resolver el paso actual S1 | resolveCurrentStep(state) (S1) | UC09-S1-P1..P3 | DSD S1; PhaseDriver, StateDocument, FlowManifest | I6, I30; F-06 active-step resolution; P-01 contexto | reviewed |
| brief 2 | S2 - PRIMER PASO PENDIENTE | SSD UC09 Resolver el paso actual S2 | resolveCurrentStep(state) (S2) | UC09-S2-P1..P3 | DSD S2; PhaseDriver, StateDocument, FlowManifest | I6, I30; F-06 active-step resolution; P-01 contexto | reviewed |
| brief 2 | S3 - SIN PASOS PENDIENTES | SSD UC09 Resolver el paso actual S3 | resolveCurrentStep(state) (S3) | UC09-S3-P1..P2 | DSD S3; PhaseDriver, StateDocument | I6, I30; F-06 active-step resolution | reviewed |

## Scenario Realizations

### Scenario S1: PASO ACTUAL PENDIENTE

#### Requirement Traceability

- Use case steps: `brief 1-3`
- SSD: `SSD UC09 Resolver el paso actual S1`
- Operation contracts: `resolveCurrentStep(state) (S1)`

#### Design Sequence Diagram

![DSD UC09 Resolver el paso actual - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC09%20Resolver%20el%20paso%20actual%20-%20S1.sequenceDiagram/DSD_UC09_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.method.flows class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC09-S1-P1` satisfied by `PhaseDriver.resolveCurrentStep` + `StateDocument.currentStep/pendingSteps` + `FlowManifest.stepRoute` + `PhaseDriver.loadStepContract` devolviendo `currentStep(step, contract)`
- [x] `UC09-S1-P2` satisfied by `current_step` sin cambios; `approved_steps` y `Approval` sin cambios
- [x] `UC09-S1-P3` satisfied by `ArtifactRecord`, `Iteration`, `JournalRecord` y `LedgerDocument` sin cambios

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I6, I30; F-06 active-step resolution; P-01 contexto`
- Glossary terms used: Step, Contract, Active step, Working memory
- Design rationale from 9A/9B: El paso activo se resuelve desde el estado; solo se carga el contrato del paso activo.

### Scenario S2: PRIMER PASO PENDIENTE

#### Requirement Traceability

- Use case steps: `brief 2`
- SSD: `SSD UC09 Resolver el paso actual S2`
- Operation contracts: `resolveCurrentStep(state) (S2)`

#### Design Sequence Diagram

![DSD UC09 Resolver el paso actual - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC09%20Resolver%20el%20paso%20actual%20-%20S2.sequenceDiagram/DSD_UC09_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.method.flows class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC09-S2-P1` satisfied by `StateDocument.pendingSteps()` + `FlowManifest.stepRoute` + `PhaseDriver.loadStepContract` devolviendo `currentStep(step, contract)` con el primer pendiente
- [x] `UC09-S2-P2` satisfied by `current_step` y `approved_steps` sin cambios; no se crea `Approval`
- [x] `UC09-S2-P3` satisfied by `ArtifactRecord`, `Iteration`, `JournalRecord` y `LedgerDocument` sin cambios

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I6, I30; F-06 active-step resolution; P-01 contexto`
- Glossary terms used: Step, Contract, Active step, Working memory
- Design rationale from 9A/9B: Si current_step ya no esta pendiente se toma el primero de pending_steps y se carga solo su contrato.

### Scenario S3: SIN PASOS PENDIENTES

#### Requirement Traceability

- Use case steps: `brief 2`
- SSD: `SSD UC09 Resolver el paso actual S3`
- Operation contracts: `resolveCurrentStep(state) (S3)`

#### Design Sequence Diagram

![DSD UC09 Resolver el paso actual - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC09%20Resolver%20el%20paso%20actual%20-%20S3.sequenceDiagram/DSD_UC09_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC09-S3-P1` satisfied by `StateDocument.pendingSteps()` vacio -> `PhaseDriver.resolveCurrentStep` devuelve `noPendingStep(phase)` sin cargar contrato
- [x] `UC09-S3-P2` satisfied by `current_step`, `approved_steps`, `ArtifactRecord`, `JournalRecord` y `LedgerDocument` sin cambios; no se crea `Approval`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I6, I30; F-06 active-step resolution`
- Glossary terms used: Step, Contract, Active step
- Design rationale from 9A/9B: Sin pasos pendientes no hay paso activo ni contrato que cargar; no se muta el estado.

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC09 Resolver el paso actual](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC09 Resolver el paso actual](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.method.flows class diagram - UC09 Resolver el paso actual](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
