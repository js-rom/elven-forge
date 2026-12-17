# Use Case Realization - UC12 Extender el flujo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realizacion materializa UC12 Extender el flujo en el diseno de objetos: PhaseDriver coordina la extension declarativa; FlowManifest valida la extension y compara el mapa legible con el manifiesto; FlowMap mantiene el mapa legible alineado; SchemaCatalog comprueba artifact ids producidos; ParityChecker valida la paridad de flujo; SkillManifest y RubricDocument registran skills/rubricas. Las extensiones invalidas o desalineadas se rechazan sin estado parcial. No se anade ningun elemento de diseno fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC12%20Extender%20el%20flujo.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC12%20Extender%20el%20flujo.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC12%20Extender%20el%20flujo%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E4)](../Logical%20View/04%20E4%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E4; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC12 Extender el flujo - S1](../Logical%20View/DSD%20UC12%20Extender%20el%20flujo%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC12 Extender el flujo - S2](../Logical%20View/DSD%20UC12%20Extender%20el%20flujo%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC12 Extender el flujo - S3](../Logical%20View/DSD%20UC12%20Extender%20el%20flujo%20-%20S3.sequenceDiagram.plantuml)
  - [DSD UC12 Extender el flujo - S4](../Logical%20View/DSD%20UC12%20Extender%20el%20flujo%20-%20S4.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases class diagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.method.flows class diagram](../Logical%20View/elvenforge.method.flows.classDiagram.plantuml)
  - [elvenforge.storage.schema class diagram](../Logical%20View/elvenforge.storage.schema.classDiagram.plantuml)
  - [elvenforge.execution.parity class diagram](../Logical%20View/elvenforge.execution.parity.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief 1-4 | S1 - ALTA DE PASO CON CONTRATO | SSD UC12 Extender el flujo S1 | extendFlow(phase, extension) (S1) | UC12-S1-P1..P4 | DSD S1; PhaseDriver, FlowManifest, SchemaCatalog, ParityChecker, FlowMap | I22, I36, I37; S-02 Method extensibility; parity-gated | reviewed |
| brief 1-3 | S2 - ALTA DE SKILL O RUBRICA | SSD UC12 Extender el flujo S2 | extendFlow(phase, extension) (S2) | UC12-S2-P1..P3 | DSD S2; PhaseDriver, FlowManifest, ParityChecker, SkillManifest, RubricDocument | I20, I24, I36; S-02 extension | reviewed |
| brief 2a | S3 - MAPA Y MANIFIESTO DESALINEADOS | SSD UC12 Extender el flujo S3 | extendFlow(phase, extension) (S3) | UC12-S3-P1..P3 | DSD S3; PhaseDriver, FlowManifest, FlowMap | I36; U-01 errores accionables | reviewed |
| brief 1a, 3a | S4 - CONTRATO DE PASO INCOMPLETO | SSD UC12 Extender el flujo S4 | extendFlow(phase, extension) (S4) | UC12-S4-P1..P3 | DSD S4; PhaseDriver, FlowManifest, SchemaCatalog | I22, I37; U-01 errores accionables | reviewed |

## Scenario Realizations

### Scenario S1: ALTA DE PASO CON CONTRATO

#### Requirement Traceability

- Use case steps: `brief 1-4`
- SSD: `SSD UC12 Extender el flujo S1`
- Operation contracts: `extendFlow(phase, extension) (S1)`

#### Design Sequence Diagram

![DSD UC12 Extender el flujo - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC12%20Extender%20el%20flujo%20-%20S1.sequenceDiagram/DSD_UC12_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.method.flows class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.storage.schema class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.execution.parity class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC12-S1-P1` satisfied by `PhaseDriver.extendFlow` -> `FlowManifest.validateExtension` + `FlowMap`
- [x] `UC12-S1-P2` satisfied by `PhaseDriver.validateStepContract` + `SchemaCatalog.templateFor`
- [x] `UC12-S1-P3` satisfied by `ParityChecker.checkFlowParity`; `PhaseDriver.extendFlow` result
- [x] `UC12-S1-P4` satisfied by `PhaseDriver`; `FlowMap`, `FlowManifest`, `ArtifactRecord` unchanged outside extension

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I22, I36, I37; S-02 Method extensibility`
- Glossary terms used: Step, FlowMap, FlowManifest, Contract, ArtifactDefinition, Schema, ParityCheck
- Design rationale from 9A/9B: Extension validates contract/schema then flow parity; valid extension returns `flowExtended` with green parity.

### Scenario S2: ALTA DE SKILL O RUBRICA

#### Requirement Traceability

- Use case steps: `brief 1-3`
- SSD: `SSD UC12 Extender el flujo S2`
- Operation contracts: `extendFlow(phase, extension) (S2)`

#### Design Sequence Diagram

![DSD UC12 Extender el flujo - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC12%20Extender%20el%20flujo%20-%20S2.sequenceDiagram/DSD_UC12_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.method.flows class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.execution.parity class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC12-S2-P1` satisfied by `PhaseDriver.extendFlow` -> `validateSkillOrRubric`; `SkillManifest`, `RubricDocument`
- [x] `UC12-S2-P2` satisfied by `FlowManifest.validateExtension` + `ParityChecker.checkFlowParity`
- [x] `UC12-S2-P3` satisfied by `PhaseDriver.extendFlow` result; `ArtifactRecord`, `ApprovalRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I20, I24, I36; S-02 Method extensibility`
- Glossary terms used: Skill, Rubric, FlowMap, FlowManifest
- Design rationale from 9A/9B: Skill/Rubric identity validated; flow stays aligned and parity green.

### Scenario S3: MAPA Y MANIFIESTO DESALINEADOS

#### Requirement Traceability

- Use case steps: `brief 2a`
- SSD: `SSD UC12 Extender el flujo S3`
- Operation contracts: `extendFlow(phase, extension) (S3)`

#### Design Sequence Diagram

![DSD UC12 Extender el flujo - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC12%20Extender%20el%20flujo%20-%20S3.sequenceDiagram/DSD_UC12_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.method.flows class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC12-S3-P1` satisfied by `PhaseDriver.extendFlow` -> `FlowManifest.compareMapAndManifest`
- [x] `UC12-S3-P2` satisfied by `FlowManifest`, `FlowMap` unchanged; `PhaseDriver`
- [x] `UC12-S3-P3` satisfied by `PhaseDriver`; `ArtifactRecord`, `Gate`, `ApprovalRecord`, `JournalRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I36; U-01 errores accionables`
- Glossary terms used: FlowMap, FlowManifest, Step, Gate
- Design rationale from 9A/9B: Mismatched ids/gates reject with `flowParityMismatch` and no partial state.

### Scenario S4: CONTRATO DE PASO INCOMPLETO

#### Requirement Traceability

- Use case steps: `brief 1a, 3a`
- SSD: `SSD UC12 Extender el flujo S4`
- Operation contracts: `extendFlow(phase, extension) (S4)`

#### Design Sequence Diagram

![DSD UC12 Extender el flujo - S4](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC12%20Extender%20el%20flujo%20-%20S4.sequenceDiagram/DSD_UC12_S4.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.method.flows class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.storage.schema class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC12-S4-P1` satisfied by `PhaseDriver.validateStepContract` + `SchemaCatalog.templateFor`
- [x] `UC12-S4-P2` satisfied by `FlowManifest`, `FlowMap` unchanged; `PhaseDriver`
- [x] `UC12-S4-P3` satisfied by `PhaseDriver`; `ArtifactRecord`, `ApprovalRecord`, `JournalRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I22, I37; U-01 errores accionables`
- Glossary terms used: Step, Contract, ArtifactDefinition, Schema
- Design rationale from 9A/9B: Missing contract section or unknown artifact id rejects with `invalidStepContract`; no Step associated.

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC12 Extender el flujo](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.method.flows class diagram - UC12 Extender el flujo](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.storage.schema class diagram - UC12 Extender el flujo](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.execution.parity class diagram - UC12 Extender el flujo](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
