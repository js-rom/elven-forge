# Use Case Realization - UC04 Ejecutar una iteración de construcción

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | E6 realization (full coverage over existing contract or new contract). | js-rom |

## Goal

Esta realizacion eleva a full el slice de UC04 Ejecutar una iteracion de construccion sobre el SSD y los Operation Contracts existentes de E3, preservando los TBD de EP-005: PhaseDriver ofrece la frontera constructionNotAvailable en v1 y documenta el flujo planificado TBD sin inventar manifiestos ni pasos.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E6)](../Logical%20View/06%20E6%20domain-to-design-transition.md)
- Glossary is not a persisted artifact; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC04 Ejecutar una iteración de construcción - S1](../Logical%20View/DSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC04 Ejecutar una iteración de construcción - S2](../Logical%20View/DSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n%20-%20S2.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases.classDiagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.storage.conventions.classDiagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - FLUJO PLANIFICADO DE CONSTRUCCION (TBD) | SSD UC04 S1 | `startConstructionIteration(domain)`, `verifyConstructionStep(step, evidence)`, `closeConstructionIteration(domain)` | UC04-S1-P1..P9 | DSD S1 | F-07 Construction capability boundary; I3, I6, I7, I8, I31; EP-005 | reviewed |
| brief | S2 - CONSTRUCCION NO DISPONIBLE EN V1 | SSD UC04 S2 | `startConstructionIteration(domain)` | UC04-S2-P1..P3 | DSD S2 | F-07 Construction capability boundary; I3, I6, I7, I8, I31; EP-005 | reviewed |

## Scenario Realizations

### Scenario S1: FLUJO PLANIFICADO DE CONSTRUCCION (TBD)

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC04 S1`
- Operation contracts: `startConstructionIteration(domain)`, `verifyConstructionStep(step, evidence)`, `closeConstructionIteration(domain)`

#### Design Sequence Diagram

![DSD UC04 Ejecutar una iteración de construcción - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n%20-%20S1.sequenceDiagram/DSD_UC04_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC04-S1-P1` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S1-P2` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S1-P3` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S1-P4` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S1-P5` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S1-P6` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S1-P7` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S1-P8` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S1-P9` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-07 Construction capability boundary; I3, I6, I7, I8, I31; EP-005
- Glossary terms used: PhaseDriver, Iteration, Step, Construction, LedgerDocument, TBD
- Design rationale from 9A/9B: `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005

### Scenario S2: CONSTRUCCION NO DISPONIBLE EN V1

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC04 S2`
- Operation contracts: `startConstructionIteration(domain)`

#### Design Sequence Diagram

![DSD UC04 Ejecutar una iteración de construcción - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n%20-%20S2.sequenceDiagram/DSD_UC04_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC04-S2-P1` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S2-P2` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005
- [x] `UC04-S2-P3` satisfied by `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-07 Construction capability boundary; I3, I6, I7, I8, I31; EP-005
- Glossary terms used: PhaseDriver, Iteration, Step, Construction, LedgerDocument, TBD
- Design rationale from 9A/9B: `PhaseDriver.startConstructionIteration`/`verifyConstructionStep`/`closeConstructionIteration`/`proposeConstructionStep`/`checkConstructionManifest`/`verifyIteration`/`approveStep`; `LedgerDocument.closeIteration`; TBD paths marked EP-005

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC04 Ejecutar una iteración de construcción](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC04 Ejecutar una iteración de construcción](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
