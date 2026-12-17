# Use Case Realization - UC13 Portar el flujo a otro CLI

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realizacion materializa UC13 Portar el flujo a otro CLI en el diseno de objetos: AdapterSurface (nueva clase en elvenforge.adapters) describe la superficie del CLI, mapea comandos, skills y subagentes a un adaptador y comprueba con PortabilityCheck/verifyAdapterContracts que cada paso se ejecuta con el mismo contrato que el adaptador de referencia. Las superficies incompletas o divergencias de contrato se rechazan sin registrar el adaptador ni modificar contratos de paso. No se anade ningun elemento de diseno fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC13%20Portar%20el%20flujo%20a%20otro%20CLI%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E5)](../Logical%20View/05%20E5%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E5; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC13 Portar el flujo a otro CLI - S1](../Logical%20View/DSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC13 Portar el flujo a otro CLI - S2](../Logical%20View/DSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC13 Portar el flujo a otro CLI - S3](../Logical%20View/DSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI%20-%20S3.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.adapters class diagram](../Logical%20View/elvenforge.adapters.classDiagram.plantuml)
  - [elvenforge.orchestration.phases class diagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.method.contracts class diagram](../Logical%20View/elvenforge.method.contracts.classDiagram.plantuml)
  - [elvenforge.method.flows class diagram](../Logical%20View/elvenforge.method.flows.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - PORTAR EL FLUJO CON ADAPTADOR COMPLETO | SSD UC13 Portar el flujo a otro CLI S1 | portFlow(cli, surface) (S1) | UC13-S1-P1..P3 | DSD S1; AdapterSurface, ContractDocument, FlowManifest, FlowMap | F-03, S-05; I23, I24, I44; AD-021 | reviewed |
| brief | S2 - SUPERFICIE DEL CLI INCOMPLETA | SSD UC13 Portar el flujo a otro CLI S2 | portFlow(cli, surface) (S2) | UC13-S2-P1..P3 | DSD S2; AdapterSurface | F-03, S-05; U-01; I24, I44 | reviewed |
| brief | S3 - CONTRATO DIVERGENTE RESPECTO AL ADAPTADOR DE REFERENCIA | SSD UC13 Portar el flujo a otro CLI S3 | portFlow(cli, surface) (S3) | UC13-S3-P1..P3 | DSD S3; AdapterSurface, ContractDocument, FlowManifest | F-03, S-05; U-01; I23, I44 | reviewed |

## Scenario Realizations

### Scenario S1: PORTAR EL FLUJO CON ADAPTADOR COMPLETO

#### Requirement Traceability

- Use case steps: `brief` (describir el CLI, mapearlo a un adaptador y comprobar contratos de paso)
- SSD: `SSD UC13 Portar el flujo a otro CLI S1`
- Operation contracts: `portFlow(cli, surface) (S1)`

#### Design Sequence Diagram

![DSD UC13 Portar el flujo a otro CLI - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI%20-%20S1.sequenceDiagram/DSD_UC13_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.adapters class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.adapters.classDiagram/elvenforge.adapters.classDiagram.svg)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.method.contracts class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.contracts.classDiagram/elvenforge.method.contracts.classDiagram.svg)

![elvenforge.method.flows class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC13-S1-P1` satisfied by `AdapterSurface.portFlow` / `mapSurfaceToAdapter`; result `flowPorted`
- [x] `UC13-S1-P2` satisfied by `AdapterSurface.verifyAdapterContracts`; `ContractDocument`, `FlowManifest`
- [x] `UC13-S1-P3` satisfied by `AdapterSurface.portFlow`; `ContractDocument`, `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `F-03, S-05; I23, I24, I44; AD-021`
- Glossary terms used: Adapter, Command, Skill, Subagent, Contract, PortabilityCheck
- Design rationale from 9A/9B: AdapterSurface maps the CLI surface and green PortabilityCheck registers the adapter without changing step contracts.

### Scenario S2: SUPERFICIE DEL CLI INCOMPLETA

#### Requirement Traceability

- Use case steps: `brief` (el CLI no declara todos los comandos, skills o subagentes necesarios)
- SSD: `SSD UC13 Portar el flujo a otro CLI S2`
- Operation contracts: `portFlow(cli, surface) (S2)`

#### Design Sequence Diagram

![DSD UC13 Portar el flujo a otro CLI - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI%20-%20S2.sequenceDiagram/DSD_UC13_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.adapters class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.adapters.classDiagram/elvenforge.adapters.classDiagram.svg)

![elvenforge.method.contracts class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.contracts.classDiagram/elvenforge.method.contracts.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC13-S2-P1` satisfied by `AdapterSurface.portFlow` -> `describeCliSurface`; result `adapterSurfaceIncomplete`
- [x] `UC13-S2-P2` satisfied by `AdapterSurface`; no adapter mapping persisted
- [x] `UC13-S2-P3` satisfied by `AdapterSurface`; `ContractDocument`, `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `F-03, S-05; U-01; I24, I44`
- Glossary terms used: Adapter, Command, Skill, Subagent
- Design rationale from 9A/9B: missing surface items reject with findings and leave no registered adapter.

### Scenario S3: CONTRATO DIVERGENTE RESPECTO AL ADAPTADOR DE REFERENCIA

#### Requirement Traceability

- Use case steps: `brief` (el adaptador destino no reproduce el contrato de pasos del adaptador de referencia)
- SSD: `SSD UC13 Portar el flujo a otro CLI S3`
- Operation contracts: `portFlow(cli, surface) (S3)`

#### Design Sequence Diagram

![DSD UC13 Portar el flujo a otro CLI - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI%20-%20S3.sequenceDiagram/DSD_UC13_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.adapters class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.adapters.classDiagram/elvenforge.adapters.classDiagram.svg)

![elvenforge.method.contracts class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.contracts.classDiagram/elvenforge.method.contracts.classDiagram.svg)

![elvenforge.method.flows class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC13-S3-P1` satisfied by `AdapterSurface.verifyAdapterContracts`; result `contractDivergence`
- [x] `UC13-S3-P2` satisfied by `AdapterSurface`; `ContractDocument` unchanged
- [x] `UC13-S3-P3` satisfied by `AdapterSurface`; `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `F-03, S-05; U-01; I23, I44`
- Glossary terms used: Adapter, Contract, PortabilityCheck, Step
- Design rationale from 9A/9B: contract divergence is reported without changing step contracts per CLI.

## Consolidated Design Class View (Use Case Level)

![elvenforge.adapters class diagram - UC13 Portar el flujo a otro CLI](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.adapters.classDiagram/elvenforge.adapters.classDiagram.svg)

![elvenforge.orchestration.phases class diagram - UC13 Portar el flujo a otro CLI](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.method.contracts class diagram - UC13 Portar el flujo a otro CLI](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.contracts.classDiagram/elvenforge.method.contracts.classDiagram.svg)

![elvenforge.method.flows class diagram - UC13 Portar el flujo a otro CLI](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
