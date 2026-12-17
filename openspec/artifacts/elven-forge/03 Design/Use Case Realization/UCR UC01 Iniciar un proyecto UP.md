# Use Case Realization - UC01 Iniciar un proyecto UP

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | E6 realization (full coverage over existing contract or new contract). | js-rom |

## Goal

Esta realizacion completa el nivel full de UC01 Iniciar un proyecto UP sobre el SSD y los Operation Contracts existentes de E2: PhaseDriver coordina DomainPaths, SchemaCatalog y StateDocument para detectar/registrar el dominio, copiar el seed e inicializar estado antes del primer paso; los rechazos no dejan escrituras parciales.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC01%20Iniciar%20un%20proyecto%20UP.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC01%20Iniciar%20un%20proyecto%20UP.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC01%20Iniciar%20un%20proyecto%20UP%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E6)](../Logical%20View/06%20E6%20domain-to-design-transition.md)
- Glossary is not a persisted artifact; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC01 Iniciar un proyecto UP - S1](../Logical%20View/DSD%20UC01%20Iniciar%20un%20proyecto%20UP%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC01 Iniciar un proyecto UP - S2](../Logical%20View/DSD%20UC01%20Iniciar%20un%20proyecto%20UP%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC01 Iniciar un proyecto UP - S3](../Logical%20View/DSD%20UC01%20Iniciar%20un%20proyecto%20UP%20-%20S3.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases.classDiagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.execution.paths.classDiagram](../Logical%20View/elvenforge.execution.paths.classDiagram.plantuml)
  - [elvenforge.storage.schema.classDiagram](../Logical%20View/elvenforge.storage.schema.classDiagram.plantuml)
  - [elvenforge.storage.conventions.classDiagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - INICIO DE PROYECTO | SSD UC01 S1 | `startProject(idea, context)` | UC01-S1-P1..P5 | DSD S1 | F-05 Deterministic project bootstrap; I9, I15, I26, I27, I29 | reviewed |
| brief | S2 - DOMINIO YA REGISTRADO | SSD UC01 S2 | `startProject(idea, context)` | UC01-S2-P1..P3 | DSD S2 | F-05 Deterministic project bootstrap; I9, I15, I26, I27, I29 | reviewed |
| brief | S3 - STACK NO DETECTADO | SSD UC01 S3 | `startProject(idea, context)` | UC01-S3-P1..P3 | DSD S3 | F-05 Deterministic project bootstrap; I9, I15, I26, I27, I29 | reviewed |

## Scenario Realizations

### Scenario S1: INICIO DE PROYECTO

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC01 S1`
- Operation contracts: `startProject(idea, context)`

#### Design Sequence Diagram

![DSD UC01 Iniciar un proyecto UP - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC01%20Iniciar%20un%20proyecto%20UP%20-%20S1.sequenceDiagram/DSD_UC01_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.schema class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC01-S1-P1` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`
- [x] `UC01-S1-P2` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`
- [x] `UC01-S1-P3` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`
- [x] `UC01-S1-P4` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`
- [x] `UC01-S1-P5` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-05 Deterministic project bootstrap; I9, I15, I26, I27, I29
- Glossary terms used: Domain, Router, DomainPaths, SchemaCatalog, StateDocument, startProject
- Design rationale from 9A/9B: `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`

### Scenario S2: DOMINIO YA REGISTRADO

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC01 S2`
- Operation contracts: `startProject(idea, context)`

#### Design Sequence Diagram

![DSD UC01 Iniciar un proyecto UP - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC01%20Iniciar%20un%20proyecto%20UP%20-%20S2.sequenceDiagram/DSD_UC01_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.schema class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC01-S2-P1` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`
- [x] `UC01-S2-P2` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`
- [x] `UC01-S2-P3` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-05 Deterministic project bootstrap; I9, I15, I26, I27, I29
- Glossary terms used: Domain, Router, DomainPaths, SchemaCatalog, StateDocument, startProject
- Design rationale from 9A/9B: `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`

### Scenario S3: STACK NO DETECTADO

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC01 S3`
- Operation contracts: `startProject(idea, context)`

#### Design Sequence Diagram

![DSD UC01 Iniciar un proyecto UP - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC01%20Iniciar%20un%20proyecto%20UP%20-%20S3.sequenceDiagram/DSD_UC01_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.schema class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC01-S3-P1` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`
- [x] `UC01-S3-P2` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`
- [x] `UC01-S3-P3` satisfied by `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-05 Deterministic project bootstrap; I9, I15, I26, I27, I29
- Glossary terms used: Domain, Router, DomainPaths, SchemaCatalog, StateDocument, startProject
- Design rationale from 9A/9B: `PhaseDriver.startProject`; `DomainPaths.checkDomainEntry`/`registerRouterEntry`; `SchemaCatalog.schemaPath`; `StateDocument.startIteration`; `PhaseDriver.resolveCurrentStep`

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC01 Iniciar un proyecto UP](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - UC01 Iniciar un proyecto UP](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.schema class diagram - UC01 Iniciar un proyecto UP](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC01 Iniciar un proyecto UP](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
