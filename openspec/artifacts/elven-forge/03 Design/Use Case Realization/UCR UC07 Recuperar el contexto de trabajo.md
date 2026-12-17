# Use Case Realization - UC07 Recuperar el contexto de trabajo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realizacion materializa UC07 Recuperar el contexto de trabajo en el diseno de objetos: PhaseDriver coordina la recuperacion; DomainPaths resuelve el dominio activo desde router y pin de sesion; StateDocument aporta la memoria de trabajo; JournalIndex reconstruye o lee las entradas del journal; ArtifactIndex permanece opcional; SessionPin participa en el rechazo de un pin desconocido. La recuperacion es read-only y no altera estado, aprobaciones, artefactos ni journal. No se anade ningun elemento de diseno fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC07%20Recuperar%20el%20contexto%20de%20trabajo.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E3)](../Logical%20View/03%20E3%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E3; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC07 Recuperar el contexto de trabajo - S1](../Logical%20View/DSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC07 Recuperar el contexto de trabajo - S2](../Logical%20View/DSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC07 Recuperar el contexto de trabajo - S3](../Logical%20View/DSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20S3.sequenceDiagram.plantuml)
  - [DSD UC07 Recuperar el contexto de trabajo - S4](../Logical%20View/DSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20S4.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases class diagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.execution.paths class diagram](../Logical%20View/elvenforge.execution.paths.classDiagram.plantuml)
  - [elvenforge.storage.conventions class diagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)
  - [elvenforge.execution.indexing class diagram](../Logical%20View/elvenforge.execution.indexing.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief 1-5 | S1 - RECUPERACION DEL CONTEXTO | SSD UC07 Recuperar el contexto de trabajo S1 | recoverContext(domain) (S1) | UC07-S1-P1..P4 | DSD S1; PhaseDriver, DomainPaths, StateDocument, JournalIndex, ArtifactIndex | I9, I13, I14, I25, I30, I32-I35; R-03 recuperacion read-only; EP-009 | reviewed |
| brief 1a | S2 - RECUPERACION CON DOMINIO AMBIGUO | SSD UC07 Recuperar el contexto de trabajo S2 | recoverContext() (S2) | UC07-S2-P1..P3 | DSD S2; PhaseDriver, DomainPaths | I25, I32; U-01 errores accionables; R-03 | reviewed |
| brief 1b | S3 - RECUPERACION CON PIN DESCONOCIDO | SSD UC07 Recuperar el contexto de trabajo S3 | recoverContext(sessionId) (S3) | UC07-S3-P1..P3 | DSD S3; PhaseDriver, DomainPaths, SessionPin | I25, I32; U-01 errores accionables; R-03 | reviewed |
| brief 4a | S4 - RECUPERACION CON INDICE DE JOURNAL AUSENTE | SSD UC07 Recuperar el contexto de trabajo S4 | recoverContext(domain) (S4) | UC07-S4-P1..P3 | DSD S4; PhaseDriver, DomainPaths, StateDocument, JournalIndex | I14, I30, I34, I35; R-03; VP-006 | reviewed |

## Scenario Realizations

### Scenario S1: RECUPERACION DEL CONTEXTO

#### Requirement Traceability

- Use case steps: `brief 1-5`
- SSD: `SSD UC07 Recuperar el contexto de trabajo S1`
- Operation contracts: `recoverContext(domain) (S1)`

#### Design Sequence Diagram

![DSD UC07 Recuperar el contexto de trabajo - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20S1.sequenceDiagram/DSD_UC07_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.execution.indexing class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC07-S1-P1` satisfied by `PhaseDriver.recoverContext` -> `DomainPaths.resolveActiveDomain(domain)` (solo dominio resuelto)
- [x] `UC07-S1-P2` satisfied by `PhaseDriver.recoverContext` -> `StateDocument.currentStep/pendingSteps/approvedSteps/approvals` + `JournalIndex.entries` y resultado `workContext(...)`
- [x] `UC07-S1-P3` satisfied by recuperacion read-only: `StateDocument`, `LedgerDocument`, `ApprovalRecord`, `ArtifactRecord` y `JournalRecord` sin cambios
- [x] `UC07-S1-P4` satisfied by `ArtifactIndex` opcional, no usado ni modificado en S1

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I9, I13, I14, I25, I30, I32-I35; R-03 recuperacion read-only; EP-009`
- Glossary terms used: Domain, Router, SessionBinding, Step, JournalEntry, JournalIndex, ArtifactIndex, Recovery
- Design rationale from 9A/9B: PhaseDriver recupera el contexto en orden dominio -> estado -> journal; no muta memoria y devuelve `workContext` con paso activo, pasos, aprobaciones y ultimas entradas.

### Scenario S2: RECUPERACION CON DOMINIO AMBIGUO

#### Requirement Traceability

- Use case steps: `brief 1a`
- SSD: `SSD UC07 Recuperar el contexto de trabajo S2`
- Operation contracts: `recoverContext() (S2)`

#### Design Sequence Diagram

![DSD UC07 Recuperar el contexto de trabajo - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20S2.sequenceDiagram/DSD_UC07_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC07-S2-P1` satisfied by `PhaseDriver.recoverContext` -> `DomainPaths.resolveActiveDomain()` devolviendo `activeDomainRequired(registeredDomains)`
- [x] `UC07-S2-P2` satisfied by no seleccion de dominio ni lectura de `StateDocument`, `JournalEntry` o `ArtifactIndex`
- [x] `UC07-S2-P3` satisfied by `PhaseDriver` sin escribir en `Domain`, `Approval`, `Artifact`, `JournalEntry` ni `Ledger`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I25, I32; U-01 errores accionables; R-03`
- Glossary terms used: Domain, Router, Active domain, Recovery
- Design rationale from 9A/9B: Con varios dominios activos y sin seleccion, la recuperacion falla explicitamente sin leer memoria.

### Scenario S3: RECUPERACION CON PIN DESCONOCIDO

#### Requirement Traceability

- Use case steps: `brief 1b`
- SSD: `SSD UC07 Recuperar el contexto de trabajo S3`
- Operation contracts: `recoverContext(sessionId) (S3)`

#### Design Sequence Diagram

![DSD UC07 Recuperar el contexto de trabajo - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20S3.sequenceDiagram/DSD_UC07_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC07-S3-P1` satisfied by `PhaseDriver.recoverContext(sessionId)` -> `DomainPaths.resolveActiveDomain(sessionId)` + `SessionPin.current()` devolviendo `unknownSessionBinding(sessionId)`
- [x] `UC07-S3-P2` satisfied by rechazo sin leer estado, `JournalEntry` ni `ArtifactIndex` y sin resolver dominio alternativo
- [x] `UC07-S3-P3` satisfied by `Router`, `SessionBinding`, `Domain` y memoria sin cambios

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I25, I32; U-01 errores accionables; R-03`
- Glossary terms used: Domain, Router, SessionBinding, Recovery
- Design rationale from 9A/9B: Un pin de sesion desconocido falla sin fallback a otro dominio y sin acceder a su memoria.

### Scenario S4: RECUPERACION CON INDICE DE JOURNAL AUSENTE

#### Requirement Traceability

- Use case steps: `brief 4a`
- SSD: `SSD UC07 Recuperar el contexto de trabajo S4`
- Operation contracts: `recoverContext(domain) (S4)`

#### Design Sequence Diagram

![DSD UC07 Recuperar el contexto de trabajo - S4](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20S4.sequenceDiagram/DSD_UC07_S4.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC07-S4-P1` satisfied by `PhaseDriver.recoverContext` -> `JournalIndex.rebuild()` y `entries()` sin modificar `JournalEntry`
- [x] `UC07-S4-P2` satisfied by `PhaseDriver.recoverContext` -> `StateDocument` + `JournalIndex` devolviendo `workContext(...)` con paso activo y ultimas entradas
- [x] `UC07-S4-P3` satisfied by operacion read-only; `ArtifactIndex` ausente no bloquea y solo se regenera si el paso lo necesita

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I14, I30, I34, I35; R-03; VP-006`
- Glossary terms used: JournalEntry, JournalIndex, ArtifactIndex, Recovery, Working memory
- Design rationale from 9A/9B: La ausencia del indice del journal se tolera reconstruyendolo o leyendo el directorio; el indice de artefactos es opcional.

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC07 Recuperar el contexto de trabajo](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - UC07 Recuperar el contexto de trabajo](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC07 Recuperar el contexto de trabajo](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.execution.indexing class diagram - UC07 Recuperar el contexto de trabajo](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
