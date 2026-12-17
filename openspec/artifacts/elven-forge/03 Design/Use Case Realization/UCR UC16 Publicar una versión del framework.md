# Use Case Realization - UC16 Publicar una versión del framework

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realizacion materializa UC16 Publicar una version del framework en el diseno de objetos: PhaseDriver coordina publishVersion, delega la comprobacion de paridad en ParityChecker y verifica en LedgerDocument que la iteracion esta cerrada con su historial antes de tagRevision. Los rechazos por paridad no verde, iteracion abierta/sin historial o etiqueta existente no crean ni reescriben Publication o tags y no reescriben artefactos de dominio. No se anade ningun elemento de diseno fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E5)](../Logical%20View/05%20E5%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E5; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC16 Publicar una versión del framework - S1](../Logical%20View/DSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC16 Publicar una versión del framework - S2](../Logical%20View/DSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC16 Publicar una versión del framework - S3](../Logical%20View/DSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20S3.sequenceDiagram.plantuml)
  - [DSD UC16 Publicar una versión del framework - S4](../Logical%20View/DSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20S4.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases class diagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.execution.parity class diagram](../Logical%20View/elvenforge.execution.parity.classDiagram.plantuml)
  - [elvenforge.storage.conventions class diagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)
  - [elvenforge.execution.paths class diagram](../Logical%20View/elvenforge.execution.paths.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - PUBLICACION DE UNA REVISION | SSD UC16 Publicar una versión del framework S1 | publishVersion(tag) (S1) | UC16-S1-P1..P3 | DSD S1; PhaseDriver, ParityChecker, LedgerDocument, Installation | R-06; I8, I21, I39, I45, I46; AD-022 | reviewed |
| brief | S2 - PARIDAD NO VERDE | SSD UC16 Publicar una versión del framework S2 | publishVersion(tag) (S2) | UC16-S2-P1..P3 | DSD S2; PhaseDriver, ParityChecker | R-06; U-01; I39, I45 | reviewed |
| brief | S3 - ITERACION ABIERTA O SIN HISTORIAL | SSD UC16 Publicar una versión del framework S3 | publishVersion(tag) (S3) | UC16-S3-P1..P3 | DSD S3; PhaseDriver, LedgerDocument | R-06; U-01; I8, I45 | reviewed |
| brief | S4 - ETIQUETA YA EXISTENTE | SSD UC16 Publicar una versión del framework S4 | publishVersion(tag) (S4) | UC16-S4-P1..P3 | DSD S4; PhaseDriver, Installation | R-06; U-01; I45, I46 | reviewed |

## Scenario Realizations

### Scenario S1: PUBLICACION DE UNA REVISION

#### Requirement Traceability

- Use case steps: `brief` (paridad verde, iteracion cerrada con historial y revision etiquetada reproducible)
- SSD: `SSD UC16 Publicar una version del framework S1`
- Operation contracts: `publishVersion(tag) (S1)`

#### Design Sequence Diagram

![DSD UC16 Publicar una versión del framework - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20S1.sequenceDiagram/DSD_UC16_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.parity class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC16-S1-P1` satisfied by `PhaseDriver.publishVersion`; result `versionPublished(tag, revision)`
- [x] `UC16-S1-P2` satisfied by `ParityChecker.checkParity`; `LedgerDocument.recordFor(iteration)`
- [x] `UC16-S1-P3` satisfied by `PhaseDriver.tagRevision`; `Installation`, `ArtifactRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `R-06; I8, I21, I39, I45, I46; AD-022`
- Glossary terms used: Publication, MethodRevision, ParityCheck, Iteration, Ledger, Evidence
- Design rationale from 9A/9B: publication is declared only after green parity and closed iteration evidence; tag is immutable.

### Scenario S2: PARIDAD NO VERDE

#### Requirement Traceability

- Use case steps: `brief` (la paridad entre lo desarrollado y lo distribuido no esta verde)
- SSD: `SSD UC16 Publicar una version del framework S2`
- Operation contracts: `publishVersion(tag) (S2)`

#### Design Sequence Diagram

![DSD UC16 Publicar una versión del framework - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20S2.sequenceDiagram/DSD_UC16_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.parity class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC16-S2-P1` satisfied by `PhaseDriver.publishVersion` -> `ParityChecker.checkParity`; result `publicationBlockedByParity`
- [x] `UC16-S2-P2` satisfied by `PhaseDriver`; `Installation` tags unchanged
- [x] `UC16-S2-P3` satisfied by `PhaseDriver`; `ArtifactRecord`, `LedgerDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `R-06; U-01; I39, I45`
- Glossary terms used: ParityCheck, Publication, MethodRevision
- Design rationale from 9A/9B: non-green parity blocks publication and creates no tag.

### Scenario S3: ITERACION ABIERTA O SIN HISTORIAL

#### Requirement Traceability

- Use case steps: `brief` (la iteracion no esta cerrada o carece de historial/ledger)
- SSD: `SSD UC16 Publicar una version del framework S3`
- Operation contracts: `publishVersion(tag) (S3)`

#### Design Sequence Diagram

![DSD UC16 Publicar una versión del framework - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20S3.sequenceDiagram/DSD_UC16_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC16-S3-P1` satisfied by `PhaseDriver.verifyIterationClosed`; `LedgerDocument.recordFor`; result `publicationBlockedByIteration`
- [x] `UC16-S3-P2` satisfied by `PhaseDriver`; `Installation` tags unchanged
- [x] `UC16-S3-P3` satisfied by `PhaseDriver`; `ArtifactRecord`, `LedgerDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `R-06; U-01; I8, I45`
- Glossary terms used: Iteration, Ledger, Publication, Evidence
- Design rationale from 9A/9B: open iteration or missing history blocks publication without creating a tag.

### Scenario S4: ETIQUETA YA EXISTENTE

#### Requirement Traceability

- Use case steps: `brief` (la etiqueta ya identifica una revision publicada)
- SSD: `SSD UC16 Publicar una version del framework S4`
- Operation contracts: `publishVersion(tag) (S4)`

#### Design Sequence Diagram

![DSD UC16 Publicar una versión del framework - S4](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20S4.sequenceDiagram/DSD_UC16_S4.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC16-S4-P1` satisfied by `PhaseDriver.tagRevision`; result `publicationTagExists`
- [x] `UC16-S4-P2` satisfied by `PhaseDriver`; `Installation` tag unchanged
- [x] `UC16-S4-P3` satisfied by `PhaseDriver`; `ArtifactRecord`, `LedgerDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `R-06; U-01; I45, I46`
- Glossary terms used: Publication, MethodRevision, Evidence
- Design rationale from 9A/9B: existing tags are never rewritten or moved.

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC16 Publicar una versión del framework](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.parity class diagram - UC16 Publicar una versión del framework](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC16 Publicar una versión del framework](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.execution.paths class diagram - UC16 Publicar una versión del framework](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
