# Use Case Realization - UC18 Consultar la evidencia de aprobaciones

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | E6 realization (full coverage over existing contract or new contract). | js-rom |

## Goal

Esta realizacion materializa UC18 Consultar la evidencia de aprobaciones: PhaseDriver expone getApprovalEvidence/readApprovals/readJournalDecisions/rebuildJournalIndex sobre StateDocument, ApprovalRegistry y JournalIndex, devolviendo un registro consultable de aprobaciones y decisiones del journal sin reconstruir memoria ni mutar estado.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC18%20Consultar%20la%20evidencia%20de%20aprobaciones%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E6)](../Logical%20View/06%20E6%20domain-to-design-transition.md)
- Glossary is not a persisted artifact; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC18 Consultar la evidencia de aprobaciones - S1](../Logical%20View/DSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC18 Consultar la evidencia de aprobaciones - S2](../Logical%20View/DSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC18 Consultar la evidencia de aprobaciones - S3](../Logical%20View/DSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones%20-%20S3.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.orchestration.phases.classDiagram](../Logical%20View/elvenforge.orchestration.phases.classDiagram.plantuml)
  - [elvenforge.execution.gates.classDiagram](../Logical%20View/elvenforge.execution.gates.classDiagram.plantuml)
  - [elvenforge.storage.conventions.classDiagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - CONSULTA DE EVIDENCIA DE APROBACIONES | SSD UC18 S1 | `getApprovalEvidence()` | UC18-S1-P1..P3 | DSD S1 | R-07 Consultable approval evidence, U-01 Actionable errors; I5, I13, I14, I35, I48; EP-012 | reviewed |
| brief | S2 - SIN APROBACIONES REGISTRADAS | SSD UC18 S2 | `getApprovalEvidence()` | UC18-S2-P1..P3 | DSD S2 | R-07 Consultable approval evidence, U-01 Actionable errors; I5, I13, I14, I35, I48; EP-012 | reviewed |
| brief | S3 - INDICE DE JOURNAL AUSENTE | SSD UC18 S3 | `getApprovalEvidence()` | UC18-S3-P1..P3 | DSD S3 | R-07 Consultable approval evidence, U-01 Actionable errors; I5, I13, I14, I35, I48; EP-012 | reviewed |

## Scenario Realizations

### Scenario S1: CONSULTA DE EVIDENCIA DE APROBACIONES

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC18 S1`
- Operation contracts: `getApprovalEvidence()`

#### Design Sequence Diagram

![DSD UC18 Consultar la evidencia de aprobaciones - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones%20-%20S1.sequenceDiagram/DSD_UC18_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC18-S1-P1` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`
- [x] `UC18-S1-P2` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`
- [x] `UC18-S1-P3` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: R-07 Consultable approval evidence, U-01 Actionable errors; I5, I13, I14, I35, I48; EP-012
- Glossary terms used: ApprovalEvidence, Approval, ApprovalRecord, JournalEntry, JournalIndex, Evidence
- Design rationale from 9A/9B: `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`

### Scenario S2: SIN APROBACIONES REGISTRADAS

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC18 S2`
- Operation contracts: `getApprovalEvidence()`

#### Design Sequence Diagram

![DSD UC18 Consultar la evidencia de aprobaciones - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones%20-%20S2.sequenceDiagram/DSD_UC18_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC18-S2-P1` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`
- [x] `UC18-S2-P2` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`
- [x] `UC18-S2-P3` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: R-07 Consultable approval evidence, U-01 Actionable errors; I5, I13, I14, I35, I48; EP-012
- Glossary terms used: ApprovalEvidence, Approval, ApprovalRecord, JournalEntry, JournalIndex, Evidence
- Design rationale from 9A/9B: `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`

### Scenario S3: INDICE DE JOURNAL AUSENTE

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC18 S3`
- Operation contracts: `getApprovalEvidence()`

#### Design Sequence Diagram

![DSD UC18 Consultar la evidencia de aprobaciones - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones%20-%20S3.sequenceDiagram/DSD_UC18_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.orchestration.phases class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC18-S3-P1` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`
- [x] `UC18-S3-P2` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`
- [x] `UC18-S3-P3` satisfied by `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: R-07 Consultable approval evidence, U-01 Actionable errors; I5, I13, I14, I35, I48; EP-012
- Glossary terms used: ApprovalEvidence, Approval, ApprovalRecord, JournalEntry, JournalIndex, Evidence
- Design rationale from 9A/9B: `PhaseDriver.getApprovalEvidence`/`readApprovals`/`readJournalDecisions`/`rebuildJournalIndex`; `StateDocument.approvals`; `JournalIndex.entries`/`rebuild`

## Consolidated Design Class View (Use Case Level)

![elvenforge.orchestration.phases class diagram - UC18 Consultar la evidencia de aprobaciones](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.orchestration.phases.classDiagram/elvenforge.orchestration.phases.classDiagram.svg)

![elvenforge.execution.gates class diagram - UC18 Consultar la evidencia de aprobaciones](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.gates.classDiagram/elvenforge.execution.gates.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC18 Consultar la evidencia de aprobaciones](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
