# Use Case Realization - UC06 Aprobar un paso del flujo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-16 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realización materializa UC06 Aprobar un paso del flujo: PhaseDriver es el punto de entrada, ApprovalRegistry normaliza el token, comprueba el orden y registra la aprobación, FlowManifest aporta la gramática de gates, ApprovalRecord conserva la entrada y StateDocument aplica el avance y guarda el estado. No se añade diseño fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC06%20Aprobar%20un%20paso%20del%20flujo.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC06%20Aprobar%20un%20paso%20del%20flujo.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain-to-Design Transition Map](../Logical%20View/01%20E1%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E1; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) — plain text links to the original `.plantuml` files:
  - [DSD UC06 Aprobar un paso del flujo - S1](../Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC06 Aprobar un paso del flujo - S2](../Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC06 Aprobar un paso del flujo - S3](../Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S3.sequenceDiagram.plantuml)
  - [DSD UC06 Aprobar un paso del flujo - S4](../Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S4.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) — plain text links to the original `.plantuml` files:
  - [elvenforge.execution.gates class diagram](../Logical%20View/elvenforge.execution.gates.classDiagram.plantuml)
  - [elvenforge.method.flows class diagram](../Logical%20View/elvenforge.method.flows.classDiagram.plantuml)
  - [elvenforge.orchestration.phases class diagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.storage.conventions class diagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 4-9 | S1 - APROBACIÓN VÁLIDA | SSD UC06 Aprobar un paso del flujo S1 | approveStep(token) (S1) | UC06-S1-P1, UC06-S1-P2, UC06-S1-P3, UC06-S1-P4, UC06-S1-P5, UC06-S1-P6 | I1, I2, I3, I4, I5; R-01 integridad del estado; separación aprobar/persistir | reviewed |
| 4a | S2 - TOKEN INVÁLIDO | SSD UC06 Aprobar un paso del flujo S2 | approveStep(token) (S2) | UC06-S2-P1, UC06-S2-P2 | I1, I2; rechazo sin registrar aprobación | reviewed |
| 4b | S3 - TOKEN FUERA DE ORDEN | SSD UC06 Aprobar un paso del flujo S3 | approveStep(token) (S3) | UC06-S3-P1, UC06-S3-P2 | I3; orden estricto de pasos | reviewed |
| 6a | S4 - PASO YA APROBADO | SSD UC06 Aprobar un paso del flujo S4 | approveStep(token) (S4) | UC06-S4-P1, UC06-S4-P2, UC06-S4-P3 | I4; idempotencia de la aprobación | reviewed |

## Scenario Realizations

### Scenario S1: APROBACIÓN VÁLIDA

#### Requirement Traceability

- Use case steps: `4-9`
- SSD: `SSD UC06 Aprobar un paso del flujo S1`
- Operation contracts: `approveStep(token) (S1)`

#### Design Sequence Diagram

![DSD UC06 Aprobar un paso del flujo - S1 APROBACIÓN VÁLIDA](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S1.sequenceDiagram/DSD_UC06_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.method.flows class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC06-S1-P1` satisfied by `ApprovalRegistry`
- [x] `UC06-S1-P2` satisfied by `ApprovalRegistry` -> `ApprovalRecord` (in `StateDocument`)
- [x] `UC06-S1-P3` satisfied by `PhaseDriver` -> `StateDocument`
- [x] `UC06-S1-P4` satisfied by `PhaseDriver` -> `StateDocument`
- [x] `UC06-S1-P5` satisfied by `ApprovalRegistry`
- [x] `UC06-S1-P6` satisfied by `ApprovalRegistry`; `ArtifactRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I1, I2, I3, I4, I5; R-01 integridad del estado; separación aprobar/persistir`
- Glossary terms used: Gate, Approval, Phase, Step, Iteration, Evidence
- Naming rationale from business modeling: ApprovalRegistry valida y registra; PhaseDriver aplica appendApproval, advanceStep y save.

### Scenario S2: TOKEN INVÁLIDO

#### Requirement Traceability

- Use case steps: `4a`
- SSD: `SSD UC06 Aprobar un paso del flujo S2`
- Operation contracts: `approveStep(token) (S2)`

#### Design Sequence Diagram

![DSD UC06 Aprobar un paso del flujo - S2 TOKEN INVÁLIDO](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S2.sequenceDiagram/DSD_UC06_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - S2 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC06-S2-P1` satisfied by `ApprovalRegistry`
- [x] `UC06-S2-P2` satisfied by `ApprovalRegistry`; `StateDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I1, I2; rechazo sin registrar aprobación`
- Glossary terms used: Gate, Approval, Step
- Naming rationale from business modeling: isValidToken devuelve false; no se crea ApprovalRecord ni cambia el estado.

### Scenario S3: TOKEN FUERA DE ORDEN

#### Requirement Traceability

- Use case steps: `4b`
- SSD: `SSD UC06 Aprobar un paso del flujo S3`
- Operation contracts: `approveStep(token) (S3)`

#### Design Sequence Diagram

![DSD UC06 Aprobar un paso del flujo - S3 TOKEN FUERA DE ORDEN](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S3.sequenceDiagram/DSD_UC06_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - S3 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC06-S3-P1` satisfied by `ApprovalRegistry`
- [x] `UC06-S3-P2` satisfied by `ApprovalRegistry`; `StateDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I3; orden estricto de pasos`
- Glossary terms used: Gate, Approval, Step, Phase
- Naming rationale from business modeling: checkOrder devuelve false; no se registra aprobación ni avance.

### Scenario S4: PASO YA APROBADO

#### Requirement Traceability

- Use case steps: `6a`
- SSD: `SSD UC06 Aprobar un paso del flujo S4`
- Operation contracts: `approveStep(token) (S4)`

#### Design Sequence Diagram

![DSD UC06 Aprobar un paso del flujo - S4 PASO YA APROBADO](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20S4.sequenceDiagram/DSD_UC06_S4.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S4 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - S4 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S4 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC06-S4-P1` satisfied by `ApprovalRegistry`
- [x] `UC06-S4-P2` satisfied by `ApprovalRegistry` (idempotent update)
- [x] `UC06-S4-P3` satisfied by `ApprovalRegistry`; `StateDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I4; idempotencia de la aprobación`
- Glossary terms used: Gate, Approval, Phase, Step
- Naming rationale from business modeling: isAlreadyApproved devuelve true; no se duplica la Approval ni cambia el estado.

## Consolidated Design Class View (Use Case Level)

![elvenforge.execution.gates class diagram - UC06 Aprobar un paso del flujo](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.method.flows class diagram - UC06 Aprobar un paso del flujo](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.orchestration.phases class diagram - UC06 Aprobar un paso del flujo](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC06 Aprobar un paso del flujo](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending in E1; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
