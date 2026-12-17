# Use Case Realization - UC05 Ejecutar la transición

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | E6 realization (full coverage over existing contract or new contract). | js-rom |

## Goal

Esta realizacion eleva a full el slice de UC05 Ejecutar la transicion sobre el SSD y los Operation Contracts existentes de E5, preservando los TBD de EP-005: PhaseDriver mantiene la frontera transitionNotAvailable en v1 y documenta el flujo planificado TBD con aprobacion y evidencia por DeliveryStep.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC05%20Ejecutar%20la%20transici%C3%B3n.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC05%20Ejecutar%20la%20transici%C3%B3n.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC05%20Ejecutar%20la%20transici%C3%B3n%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E6)](../Logical%20View/06%20E6%20domain-to-design-transition.md)
- Glossary is not a persisted artifact; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC05 Ejecutar la transición - S1](../Logical%20View/DSD%20UC05%20Ejecutar%20la%20transici%C3%B3n%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC05 Ejecutar la transición - S2](../Logical%20View/DSD%20UC05%20Ejecutar%20la%20transici%C3%B3n%20-%20S2.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases.classDiagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.storage.conventions.classDiagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - TRANSICION NO DISPONIBLE EN V1 | SSD UC05 S1 | `startTransition(domain)` | UC05-S1-P1..P3 | DSD S1 | F-09 Transition capability boundary; I3, I6, I7, I8, I42, I43; EP-005 | reviewed |
| brief | S2 - FLUJO PLANIFICADO DE TRANSICION (TBD) | SSD UC05 S2 | `startTransition(domain)`, `verifyDeliveryStep(step, evidence)`, `closeTransition(domain)` | UC05-S2-P1..P9 | DSD S2 | F-09 Transition capability boundary; I3, I6, I7, I8, I42, I43; EP-005 | reviewed |

## Scenario Realizations

### Scenario S1: TRANSICION NO DISPONIBLE EN V1

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC05 S1`
- Operation contracts: `startTransition(domain)`

#### Design Sequence Diagram

![DSD UC05 Ejecutar la transición - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC05%20Ejecutar%20la%20transici%C3%B3n%20-%20S1.sequenceDiagram/DSD_UC05_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC05-S1-P1` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S1-P2` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S1-P3` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-09 Transition capability boundary; I3, I6, I7, I8, I42, I43; EP-005
- Glossary terms used: PhaseDriver, Transition, DeliveryStep, DeliveryRecord, JournalRecord, TBD
- Design rationale from 9A/9B: `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005

### Scenario S2: FLUJO PLANIFICADO DE TRANSICION (TBD)

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC05 S2`
- Operation contracts: `startTransition(domain)`, `verifyDeliveryStep(step, evidence)`, `closeTransition(domain)`

#### Design Sequence Diagram

![DSD UC05 Ejecutar la transición - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC05%20Ejecutar%20la%20transici%C3%B3n%20-%20S2.sequenceDiagram/DSD_UC05_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC05-S2-P1` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S2-P2` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S2-P3` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S2-P4` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S2-P5` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S2-P6` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S2-P7` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S2-P8` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005
- [x] `UC05-S2-P9` satisfied by `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-09 Transition capability boundary; I3, I6, I7, I8, I42, I43; EP-005
- Glossary terms used: PhaseDriver, Transition, DeliveryStep, DeliveryRecord, JournalRecord, TBD
- Design rationale from 9A/9B: `PhaseDriver.startTransition`/`verifyDeliveryStep`/`closeTransition`/`checkTransitionManifest`/`approveStep`; `JournalRecord`; `LedgerDocument`; TBD paths marked EP-005

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC05 Ejecutar la transición](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC05 Ejecutar la transición](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
