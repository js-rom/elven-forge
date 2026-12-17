# Use Case Realization - UC02 Ejecutar la fase de inception

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realizacion materializa UC02 Ejecutar la fase de inception en el diseno de objetos: PhaseDriver coordina arranque, pasos, gate, persistencia del lote y cierre; CheckEngine valida; ApprovalRegistry normaliza, ordena y registra aprobaciones; ArtifactIndex verifica el lote; StateDocument, LedgerDocument, JournalRecord, JournalIndex, ArtifactRecord y ContractDocument conservan la evidencia; DomainPaths y SchemaCatalog resuelven rutas y esquema. No se anade diseno fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC02%20Ejecutar%20la%20fase%20de%20inception.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC02%20Ejecutar%20la%20fase%20de%20inception.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E2)](../Logical%20View/02%20E2%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E2; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC02 Ejecutar la fase de inception - S1](../Logical%20View/DSD%20UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC02 Ejecutar la fase de inception - S2](../Logical%20View/DSD%20UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC02 Ejecutar la fase de inception - S3](../Logical%20View/DSD%20UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20S3.sequenceDiagram.plantuml)
  - [DSD UC02 Ejecutar la fase de inception - S4](../Logical%20View/DSD%20UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20S4.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.execution.gates class diagram](../Logical%20View/elvenforge.execution.gates.classDiagram.plantuml)
  - [elvenforge.execution.indexing class diagram](../Logical%20View/elvenforge.execution.indexing.classDiagram.plantuml)
  - [elvenforge.execution.paths class diagram](../Logical%20View/elvenforge.execution.paths.classDiagram.plantuml)
  - [elvenforge.execution.validation class diagram](../Logical%20View/elvenforge.execution.validation.classDiagram.plantuml)
  - [elvenforge.method.contracts class diagram](../Logical%20View/elvenforge.method.contracts.classDiagram.plantuml)
  - [elvenforge.orchestration.phases class diagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.storage.conventions class diagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)
  - [elvenforge.storage.schema class diagram](../Logical%20View/elvenforge.storage.schema.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief 1-8 | S1 - FLUJO PRINCIPAL DE INCEPTION | SSD UC02 Ejecutar la fase de inception S1 | startInception(domain) (S1); persistBatch(artifacts) (S1); closeInception(domain) (S1) | UC02-S1-P1..P13 | I1-I8, I12-I14, I18-I19, I28-I29; F-04 cierre de lote; F-05 bootstrap | reviewed |
| brief 4a | S2 - GATE RECHAZADO | SSD UC02 Ejecutar la fase de inception S2 | approveStep(token) (reused UC06 S2) | none new (included operation) | I1, I2, I3; U-02 friccion controlada | reviewed |
| brief 4b | S3 - CHECK INCUMPLIDO | SSD UC02 Ejecutar la fase de inception S3 | validateArtifact(step, artifact) (reused UC10 S2) | none new (included operation) | I18, I19; F-02 validacion declarativa | reviewed |
| brief 6a, 7a | S4 - LOTE DE PERSISTENCIA INCOMPLETO | SSD UC02 Ejecutar la fase de inception S4 | persistBatch(artifacts) (S4) | UC02-S4-P1..P4 | I12, I13, I14, I28; R-05 integridad de cierre de lote | reviewed |

## Scenario Realizations

### Scenario S1: FLUJO PRINCIPAL DE INCEPTION

#### Requirement Traceability

- Use case steps: `brief 1-8`
- SSD: `SSD UC02 Ejecutar la fase de inception S1`
- Operation contracts: `startInception(domain) (S1); persistBatch(artifacts) (S1); closeInception(domain) (S1)`

#### Design Sequence Diagram

![DSD UC02 Ejecutar la fase de inception - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20S1.sequenceDiagram/DSD_UC02_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.schema class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.execution.validation class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

![elvenforge.execution.gates class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.execution.indexing class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.method.contracts class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.contracts.classDiagram/elvenforge.method.contracts.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC02-S1-P1` satisfied by `PhaseDriver` -> `StateDocument`
- [x] `UC02-S1-P2` satisfied by `PhaseDriver` -> `LedgerDocument`
- [x] `UC02-S1-P3` satisfied by `PhaseDriver` (`StateDocument`, `FlowManifest`)
- [x] `UC02-S1-P4` satisfied by `PhaseDriver`; `StateDocument` unchanged
- [x] `UC02-S1-P5` satisfied by `PhaseDriver` with `DomainPaths` and `SchemaCatalog`
- [x] `UC02-S1-P6` satisfied by `PhaseDriver` -> `JournalRecord`, `JournalIndex`
- [x] `UC02-S1-P7` satisfied by `PhaseDriver` -> `ArtifactRecord`
- [x] `UC02-S1-P8` satisfied by `ArtifactIndex.verifyBatch`
- [x] `UC02-S1-P9` satisfied by `PhaseDriver`; `StateDocument` unchanged
- [x] `UC02-S1-P10` satisfied by `PhaseDriver` -> `JournalRecord`, `ContractDocument`
- [x] `UC02-S1-P11` satisfied by `LedgerDocument`
- [x] `UC02-S1-P12` satisfied by `StateDocument`, `LedgerDocument`
- [x] `UC02-S1-P13` satisfied by `PhaseDriver`; `ArtifactRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I1-I8, I12-I14, I18-I19, I28-I29; F-04 cierre de lote; F-05 bootstrap`
- Glossary terms used: Phase, Iteration, Step, Gate, Approval, Artifact, JournalEntry, Ledger, Evidence
- Design rationale from 9A/9B: Flujo completo de inception con aprobaciones, persistencia del lote y handoff a elaboracion.

### Scenario S2: GATE RECHAZADO

#### Requirement Traceability

- Use case steps: `brief 4a`
- SSD: `SSD UC02 Ejecutar la fase de inception S2`
- Operation contracts: `approveStep(token) (reused UC06 S2)`

#### Design Sequence Diagram

![DSD UC02 Ejecutar la fase de inception - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20S2.sequenceDiagram/DSD_UC02_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] Included operation `approveStep(token)`: rejection postconditions `UC06-S2-P1`, `UC06-S2-P2` verified in UC06 contracts (no new UC02 postcondition).

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I1, I2, I3; U-02 friccion controlada`
- Glossary terms used: Gate, Approval, Step
- Design rationale from 9A/9B: Token invalido o fuera de orden: no se registra aprobacion ni avanza el paso (contrato UC06).

### Scenario S3: CHECK INCUMPLIDO

#### Requirement Traceability

- Use case steps: `brief 4b`
- SSD: `SSD UC02 Ejecutar la fase de inception S3`
- Operation contracts: `validateArtifact(step, artifact) (reused UC10 S2)`

#### Design Sequence Diagram

![DSD UC02 Ejecutar la fase de inception - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20S3.sequenceDiagram/DSD_UC02_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.validation class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] Included operation `validateArtifact(step, artifact)`: check failure postconditions `UC10-S2-P1`, `UC10-S2-P2` verified in UC10 contracts (no new UC02 postcondition).

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I18, I19; F-02 validacion declarativa`
- Glossary terms used: Check, Artifact, Evidence
- Design rationale from 9A/9B: Un check declarado incumplido es error, nunca aviso; el artefacto corregido se revalida (contrato UC10).

### Scenario S4: LOTE DE PERSISTENCIA INCOMPLETO

#### Requirement Traceability

- Use case steps: `brief 6a, 7a`
- SSD: `SSD UC02 Ejecutar la fase de inception S4`
- Operation contracts: `persistBatch(artifacts) (S4)`

#### Design Sequence Diagram

![DSD UC02 Ejecutar la fase de inception - S4](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20S4.sequenceDiagram/DSD_UC02_S4.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.schema class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.execution.indexing class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC02-S4-P1` satisfied by `PhaseDriver` -> `ArtifactRecord`
- [x] `UC02-S4-P2` satisfied by `PhaseDriver` -> `JournalRecord`
- [x] `UC02-S4-P3` satisfied by `ArtifactIndex.verifyBatch`
- [x] `UC02-S4-P4` satisfied by `PhaseDriver` -> `ArtifactIndex`, `DomainPaths`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I12, I13, I14, I28; R-05 integridad de cierre de lote`
- Glossary terms used: Artifact, Iteration, JournalEntry
- Design rationale from 9A/9B: El artefacto fallido permanece approved; verifyBatch devuelve pendingArtifacts y bloquea closeInception.

## Consolidated Design Class View (Use Case Level)

![elvenforge.execution.gates class diagram - UC02 Ejecutar la fase de inception](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.execution.indexing class diagram - UC02 Ejecutar la fase de inception](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.execution.paths class diagram - UC02 Ejecutar la fase de inception](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.execution.validation class diagram - UC02 Ejecutar la fase de inception](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

![elvenforge.method.contracts class diagram - UC02 Ejecutar la fase de inception](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.contracts.classDiagram/elvenforge.method.contracts.classDiagram.svg)

![elvenforge.orchestration.phases class diagram - UC02 Ejecutar la fase de inception](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC02 Ejecutar la fase de inception](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.storage.schema class diagram - UC02 Ejecutar la fase de inception](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
