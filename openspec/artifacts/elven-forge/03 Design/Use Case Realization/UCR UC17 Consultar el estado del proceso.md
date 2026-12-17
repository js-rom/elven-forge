# Use Case Realization - UC17 Consultar el estado del proceso

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | E6 realization (full coverage over existing contract or new contract). | js-rom |

## Goal

Esta realizacion materializa UC17 Consultar el estado del proceso: PhaseDriver expone inspectProcessStatus/readProcessState/listOtherDomains/listActiveDomains sobre DomainPaths, StateDocument y ArtifactIndex, devolviendo el estado del dominio activo sin mutar memoria ni seleccionar dominios por su cuenta.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC17%20Consultar%20el%20estado%20del%20proceso.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC17%20Consultar%20el%20estado%20del%20proceso.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC17%20Consultar%20el%20estado%20del%20proceso%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E6)](../Logical%20View/06%20E6%20domain-to-design-transition.md)
- Glossary is not a persisted artifact; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC17 Consultar el estado del proceso - S1](../Logical%20View/DSD%20UC17%20Consultar%20el%20estado%20del%20proceso%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC17 Consultar el estado del proceso - S2](../Logical%20View/DSD%20UC17%20Consultar%20el%20estado%20del%20proceso%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC17 Consultar el estado del proceso - S3](../Logical%20View/DSD%20UC17%20Consultar%20el%20estado%20del%20proceso%20-%20S3.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases.classDiagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.execution.paths.classDiagram](../Logical%20View/elvenforge.execution.paths.classDiagram.plantuml)
  - [elvenforge.execution.indexing.classDiagram](../Logical%20View/elvenforge.execution.indexing.classDiagram.plantuml)
  - [elvenforge.storage.conventions.classDiagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - CONSULTA DEL ESTADO DEL DOMINIO ACTIVO | SSD UC17 S1 | `inspectProcessStatus()` | UC17-S1-P1..P3 | DSD S1 | F-10 Read-only process status query, U-09 Actionable query results; I9, I25, I26, I30, I47; EP-012 | reviewed |
| brief | S2 - VARIOS DOMINIOS ACTIVOS | SSD UC17 S2 | `inspectProcessStatus()` | UC17-S2-P1..P3 | DSD S2 | F-10 Read-only process status query, U-09 Actionable query results; I9, I25, I26, I30, I47; EP-012 | reviewed |
| brief | S3 - DOMINIO ACTIVO AMBIGUO | SSD UC17 S3 | `inspectProcessStatus()` | UC17-S3-P1..P3 | DSD S3 | F-10 Read-only process status query, U-09 Actionable query results; I9, I25, I26, I30, I47; EP-012 | reviewed |

## Scenario Realizations

### Scenario S1: CONSULTA DEL ESTADO DEL DOMINIO ACTIVO

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC17 S1`
- Operation contracts: `inspectProcessStatus()`

#### Design Sequence Diagram

![DSD UC17 Consultar el estado del proceso - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC17%20Consultar%20el%20estado%20del%20proceso%20-%20S1.sequenceDiagram/DSD_UC17_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.execution.indexing class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC17-S1-P1` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`
- [x] `UC17-S1-P2` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`
- [x] `UC17-S1-P3` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-10 Read-only process status query, U-09 Actionable query results; I9, I25, I26, I30, I47; EP-012
- Glossary terms used: ProcessStatus, Domain, Router, DomainPaths, StateDocument, ArtifactIndex
- Design rationale from 9A/9B: `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`

### Scenario S2: VARIOS DOMINIOS ACTIVOS

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC17 S2`
- Operation contracts: `inspectProcessStatus()`

#### Design Sequence Diagram

![DSD UC17 Consultar el estado del proceso - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC17%20Consultar%20el%20estado%20del%20proceso%20-%20S2.sequenceDiagram/DSD_UC17_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.execution.indexing class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC17-S2-P1` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`
- [x] `UC17-S2-P2` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`
- [x] `UC17-S2-P3` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-10 Read-only process status query, U-09 Actionable query results; I9, I25, I26, I30, I47; EP-012
- Glossary terms used: ProcessStatus, Domain, Router, DomainPaths, StateDocument, ArtifactIndex
- Design rationale from 9A/9B: `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`

### Scenario S3: DOMINIO ACTIVO AMBIGUO

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC17 S3`
- Operation contracts: `inspectProcessStatus()`

#### Design Sequence Diagram

![DSD UC17 Consultar el estado del proceso - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC17%20Consultar%20el%20estado%20del%20proceso%20-%20S3.sequenceDiagram/DSD_UC17_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.execution.indexing class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC17-S3-P1` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`
- [x] `UC17-S3-P2` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`
- [x] `UC17-S3-P3` satisfied by `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-10 Read-only process status query, U-09 Actionable query results; I9, I25, I26, I30, I47; EP-012
- Glossary terms used: ProcessStatus, Domain, Router, DomainPaths, StateDocument, ArtifactIndex
- Design rationale from 9A/9B: `PhaseDriver.inspectProcessStatus`/`readProcessState`/`listOtherDomains`/`listActiveDomains`; `DomainPaths.listDomains`; `StateDocument.currentStep`/`pendingSteps`/`approvedSteps`

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC17 Consultar el estado del proceso](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - UC17 Consultar el estado del proceso](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.execution.indexing class diagram - UC17 Consultar el estado del proceso](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC17 Consultar el estado del proceso](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
