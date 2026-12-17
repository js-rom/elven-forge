# Use Case Realization - UC10 Validar un artefacto

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | E6 realization (full coverage over existing contract or new contract). | js-rom |

## Goal

Esta realizacion completa el nivel full de UC10 Validar un artefacto sobre el SSD y los Operation Contracts existentes de E1: CheckEngine valida el artefacto contra los checks declarados, distingue errores de avisos y no muta estado. No se cambian los identificadores ni las postcondiciones del contrato original.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC10%20Validar%20un%20artefacto.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC10%20Validar%20un%20artefacto.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC10%20Validar%20un%20artefacto%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E6)](../Logical%20View/06%20E6%20domain-to-design-transition.md)
- Glossary is not a persisted artifact; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC10 Validar un artefacto - S1](../Logical%20View/DSD%20UC10%20Validar%20un%20artefacto%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC10 Validar un artefacto - S2](../Logical%20View/DSD%20UC10%20Validar%20un%20artefacto%20-%20S2.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.execution.validation.classDiagram](../Logical%20View/elvenforge.execution.validation.classDiagram.plantuml)
  - [elvenforge.storage.conventions.classDiagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)
  - [elvenforge.method.flows.classDiagram](../Logical%20View/elvenforge.method.flows.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - VALIDACION CONFORME | SSD UC10 S1 | `validateArtifact(step, artifact)` | UC10-S1-P1..P4 | DSD S1 | F-02 Declarative artifact validation; I18, I19, I20 | reviewed |
| brief | S2 - VALIDACION CON INCUMPLIMIENTOS | SSD UC10 S2 | `validateArtifact(step, artifact)` | UC10-S2-P1..P2 | DSD S2 | F-02 Declarative artifact validation; I18, I19, I20 | reviewed |

## Scenario Realizations

### Scenario S1: VALIDACION CONFORME

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC10 S1`
- Operation contracts: `validateArtifact(step, artifact)`

#### Design Sequence Diagram

![DSD UC10 Validar un artefacto - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC10%20Validar%20un%20artefacto%20-%20S1.sequenceDiagram/DSD_UC10_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.validation class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.method.flows class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC10-S1-P1` satisfied by `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks`; result `validationResult(errors, warnings)`
- [x] `UC10-S1-P2` satisfied by `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks`; result `validationResult(errors, warnings)`
- [x] `UC10-S1-P3` satisfied by `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks`; result `validationResult(errors, warnings)`
- [x] `UC10-S1-P4` satisfied by `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks`; result `validationResult(errors, warnings)`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-02 Declarative artifact validation; I18, I19, I20
- Glossary terms used: Artifact, Check, CheckEngine, FlowManifest, StateDocument, validationResult
- Design rationale from 9A/9B: `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks`; result `validationResult(errors, warnings)`

### Scenario S2: VALIDACION CON INCUMPLIMIENTOS

#### Requirement Traceability

- Use case steps: `brief`
- SSD: `SSD UC10 S2`
- Operation contracts: `validateArtifact(step, artifact)`

#### Design Sequence Diagram

![DSD UC10 Validar un artefacto - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC10%20Validar%20un%20artefacto%20-%20S2.sequenceDiagram/DSD_UC10_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.validation class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.method.flows class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC10-S2-P1` satisfied by `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks`; result `validationResult(errors, warnings)`
- [x] `UC10-S2-P2` satisfied by `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks`; result `validationResult(errors, warnings)`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: F-02 Declarative artifact validation; I18, I19, I20
- Glossary terms used: Artifact, Check, CheckEngine, FlowManifest, StateDocument, validationResult
- Design rationale from 9A/9B: `CheckEngine.validateArtifact` + `locateArtifact` + `applyChecks`; result `validationResult(errors, warnings)`

## Consolidated Design Class View (Use Case Level)

![elvenforge.execution.validation class diagram - UC10 Validar un artefacto](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC10 Validar un artefacto](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.method.flows class diagram - UC10 Validar un artefacto](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
