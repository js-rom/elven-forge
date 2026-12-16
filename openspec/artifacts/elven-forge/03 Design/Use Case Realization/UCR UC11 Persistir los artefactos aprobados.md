# Use Case Realization - UC11 Persistir los artefactos aprobados

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-16 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realización materializa UC11 Persistir los artefactos aprobados en el diseño de objetos: PhaseDriver dirige la persistencia del paso, DomainPaths resuelve el dominio, la raíz de artefactos y la ruta de cada artefacto, SchemaCatalog aporta la plantilla de ruta, los registros de estado y journal conservan el resultado y ArtifactIndex verifica el lote. No se añade ningún elemento de diseño fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC11%20Persistir%20los%20artefactos%20aprobados.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC11%20Persistir%20los%20artefactos%20aprobados.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC11%20Persistir%20los%20artefactos%20aprobados%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain-to-Design Transition Map](../Logical%20View/01%20E1%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E1; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) — plain text links to the original `.plantuml` files:
  - [DSD UC11 Persistir los artefactos aprobados - S1](../Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC11 Persistir los artefactos aprobados - S2](../Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC11 Persistir los artefactos aprobados - S3](../Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S3.sequenceDiagram.plantuml)
  - [DSD UC11 Persistir los artefactos aprobados - S4](../Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S4.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) — plain text links to the original `.plantuml` files:
  - [elvenforge.execution.indexing class diagram](../Logical%20View/elvenforge.execution.indexing.classDiagram.plantuml)
  - [elvenforge.execution.paths class diagram](../Logical%20View/elvenforge.execution.paths.classDiagram.plantuml)
  - [elvenforge.method.contracts class diagram](../Logical%20View/elvenforge.method.contracts.classDiagram.plantuml)
  - [elvenforge.orchestration.phases class diagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.storage.conventions class diagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)
  - [elvenforge.storage.schema class diagram](../Logical%20View/elvenforge.storage.schema.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1-8 | S1 - PERSISTENCIA COMPLETA | SSD UC11 Persistir los artefactos aprobados S1 | persistStep(step, artifacts) (S1) | UC11-S1-P1, UC11-S1-P2, UC11-S1-P3, UC11-S1-P4, UC11-S1-P5, UC11-S1-P6 | I10, I11, I12, I13, I14, I17; R-02 Persistencia sin pérdida; P-01 coste de contexto | reviewed |
| 2a | S2 - DOMINIO NO RESUELTO | SSD UC11 Persistir los artefactos aprobados S2 | persistStep(step, artifacts) (S2) | UC11-S2-P1, UC11-S2-P2, UC11-S2-P3 | I9; rechazo sin escrituras | reviewed |
| 3a | S3 - RUTA NO RESOLUBLE | SSD UC11 Persistir los artefactos aprobados S3 | persistStep(step, artifacts) (S3A); persistStep(step, artifacts, explicitFile) (S3B) | UC11-S3-P1, UC11-S3-P2, UC11-S3-P3, UC11-S3-P4, UC11-S3-P5 | I11, I12; el placeholder sin valor nunca inventa ruta | reviewed |
| 4a, 5a, 7a | S4 - LOTE INCOMPLETO | SSD UC11 Persistir los artefactos aprobados S4 | persistStep(step, artifacts) (S4) | UC11-S4-P1, UC11-S4-P2, UC11-S4-P3, UC11-S4-P4 | I12, I13, I14; lote incompleto reportado y reintento dirigido | reviewed |

## Scenario Realizations

### Scenario S1: PERSISTENCIA COMPLETA

#### Requirement Traceability

- Use case steps: `1-8`
- SSD: `SSD UC11 Persistir los artefactos aprobados S1`
- Operation contracts: `persistStep(step, artifacts) (S1)`

#### Design Sequence Diagram

![DSD UC11 Persistir los artefactos aprobados - S1 PERSISTENCIA COMPLETA](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S1.sequenceDiagram/DSD_UC11_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.execution.indexing class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.storage.schema class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

![elvenforge.method.contracts class diagram - S1 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.contracts.classDiagram/elvenforge.method.contracts.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC11-S1-P1` satisfied by `DomainPaths` -> `ArtifactRecord` (path)
- [x] `UC11-S1-P2` satisfied by `PhaseDriver` with `DomainPaths` and `ContractDocument`
- [x] `UC11-S1-P3` satisfied by `PhaseDriver` -> `JournalRecord`, `JournalIndex`
- [x] `UC11-S1-P4` satisfied by `PhaseDriver` -> `ArtifactRecord.status`
- [x] `UC11-S1-P5` satisfied by `ArtifactIndex` (verifyBatch)
- [x] `UC11-S1-P6` satisfied by `PhaseDriver`; `StateDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I10, I11, I12, I13, I14, I17; R-02 Persistencia sin pérdida; P-01 coste de contexto`
- Glossary terms used: Domain, Schema, ArtifactDefinition, Artifact, JournalEntry, Iteration, Step
- Naming rationale from business modeling: persistStep atraviesa DomainPaths, SchemaCatalog, registros de estado/journal y ArtifactIndex.verifyBatch.

### Scenario S2: DOMINIO NO RESUELTO

#### Requirement Traceability

- Use case steps: `2a`
- SSD: `SSD UC11 Persistir los artefactos aprobados S2`
- Operation contracts: `persistStep(step, artifacts) (S2)`

#### Design Sequence Diagram

![DSD UC11 Persistir los artefactos aprobados - S2 DOMINIO NO RESUELTO](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S2.sequenceDiagram/DSD_UC11_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S2 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S2 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC11-S2-P1` satisfied by `DomainPaths`
- [x] `UC11-S2-P2` satisfied by `DomainPaths`; `StateDocument` unchanged
- [x] `UC11-S2-P3` satisfied by `DomainPaths`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I9; rechazo sin escrituras`
- Glossary terms used: Domain, Artifact, JournalEntry
- Naming rationale from business modeling: DomainPaths rechaza el dominio no resuelto; no se modifica estado ni se escribe.

### Scenario S3: RUTA NO RESOLUBLE

#### Requirement Traceability

- Use case steps: `3a`
- SSD: `SSD UC11 Persistir los artefactos aprobados S3`
- Operation contracts: `persistStep(step, artifacts) (S3A); persistStep(step, artifacts, explicitFile) (S3B)`

#### Design Sequence Diagram

![DSD UC11 Persistir los artefactos aprobados - S3 RUTA NO RESOLUBLE](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S3.sequenceDiagram/DSD_UC11_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S3 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S3 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.storage.schema class diagram - S3 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC11-S3-P1` satisfied by `DomainPaths`
- [x] `UC11-S3-P2` satisfied by `DomainPaths`; `ArtifactRecord` unchanged
- [x] `UC11-S3-P3` satisfied by `DomainPaths` -> `ArtifactRecord` (explicitFile path)
- [x] `UC11-S3-P4` satisfied by `PhaseDriver` -> `JournalRecord`, `JournalIndex`
- [x] `UC11-S3-P5` satisfied by `PhaseDriver` -> `ArtifactRecord.status`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I11, I12; el placeholder sin valor nunca inventa ruta`
- Glossary terms used: Artifact, ArtifactDefinition, JournalEntry, Step
- Naming rationale from business modeling: Rechazo por placeholder sin valor; la repetición usa explicitFile.

### Scenario S4: LOTE INCOMPLETO

#### Requirement Traceability

- Use case steps: `4a, 5a, 7a`
- SSD: `SSD UC11 Persistir los artefactos aprobados S4`
- Operation contracts: `persistStep(step, artifacts) (S4)`

#### Design Sequence Diagram

![DSD UC11 Persistir los artefactos aprobados - S4 LOTE INCOMPLETO](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC11%20Persistir%20los%20artefactos%20aprobados%20-%20S4.sequenceDiagram/DSD_UC11_S4.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S4 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.paths class diagram - S4 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.execution.indexing class diagram - S4 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S4 slice](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC11-S4-P1` satisfied by `PhaseDriver` -> `ArtifactRecord`
- [x] `UC11-S4-P2` satisfied by `PhaseDriver` -> `JournalRecord`
- [x] `UC11-S4-P3` satisfied by `ArtifactIndex` (verifyBatch)
- [x] `UC11-S4-P4` satisfied by `PhaseDriver` (retry over pending artifacts)

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I12, I13, I14; lote incompleto reportado y reintento dirigido`
- Glossary terms used: Artifact, JournalEntry, Step, Iteration
- Naming rationale from business modeling: El artefacto fallido permanece approved; verifyBatch devuelve pendingArtifacts.

## Consolidated Design Class View (Use Case Level)

![elvenforge.execution.indexing class diagram - UC11 Persistir los artefactos aprobados](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.indexing.classDiagram/elvenforge.execution.indexing.classDiagram.svg)

![elvenforge.execution.paths class diagram - UC11 Persistir los artefactos aprobados](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.method.contracts class diagram - UC11 Persistir los artefactos aprobados](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.contracts.classDiagram/elvenforge.method.contracts.classDiagram.svg)

![elvenforge.orchestration.phases class diagram - UC11 Persistir los artefactos aprobados](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC11 Persistir los artefactos aprobados](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.storage.schema class diagram - UC11 Persistir los artefactos aprobados](../../../../../../out/.agents/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending in E1; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
