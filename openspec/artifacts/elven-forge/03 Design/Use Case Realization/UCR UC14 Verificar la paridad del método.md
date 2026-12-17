# Use Case Realization - UC14 Verificar la paridad del método

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realizacion materializa UC14 Verificar la paridad del metodo en el diseno de objetos: ParityChecker ejecuta la comprobacion read-only, DomainPaths resuelve la ruta del SeedMirror y ParityChecker compara schema host/seed y paridad de flujo (FlowMap, FlowManifest, contratos y Schema). Los findings se separan en errores de contenido/ausencia y avisos de formato sin modificar artefactos. No se anade ningun elemento de diseno fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E4)](../Logical%20View/04%20E4%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E4; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC14 Verificar la paridad del método - S1](../Logical%20View/DSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC14 Verificar la paridad del método - S2](../Logical%20View/DSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC14 Verificar la paridad del método - S3](../Logical%20View/DSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo%20-%20S3.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.execution.parity class diagram](../Logical%20View/elvenforge.execution.parity.classDiagram.plantuml)
  - [elvenforge.execution.paths class diagram](../Logical%20View/elvenforge.execution.paths.classDiagram.plantuml)
  - [elvenforge.method.flows class diagram](../Logical%20View/elvenforge.method.flows.classDiagram.plantuml)
  - [elvenforge.storage.schema class diagram](../Logical%20View/elvenforge.storage.schema.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief 1-3 | S1 - PARIDAD VERDE | SSD UC14 Verificar la paridad del método S1 | checkParity() (S1) | UC14-S1-P1..P3 | DSD S1; ParityChecker, DomainPaths, FlowManifest, FlowMap, SchemaCatalog | I21, I22, I36, I38, I39; S-01 seed/flow parity | reviewed |
| brief 2a | S2 - PARIDAD FALLIDA POR AUSENCIA O CONTENIDO | SSD UC14 Verificar la paridad del método S2 | checkParity() (S2) | UC14-S2-P1..P3 | DSD S2; ParityChecker, DomainPaths | I38, I39; U-01 errores accionables | reviewed |
| brief 2b | S3 - PARIDAD CON AVISOS DE FORMATO | SSD UC14 Verificar la paridad del método S3 | checkParity() (S3) | UC14-S3-P1..P3 | DSD S3; ParityChecker, DomainPaths | I21, I38, VP-007 | reviewed |

## Scenario Realizations

### Scenario S1: PARIDAD VERDE

#### Requirement Traceability

- Use case steps: `brief 1-3`
- SSD: `SSD UC14 Verificar la paridad del método S1`
- Operation contracts: `checkParity() (S1)`

#### Design Sequence Diagram

![DSD UC14 Verificar la paridad del método - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo%20-%20S1.sequenceDiagram/DSD_UC14_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.parity class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

![elvenforge.execution.paths class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.method.flows class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.storage.schema class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC14-S1-P1` satisfied by `ParityChecker.compareSchemaMirror` + `DomainPaths.seedMirrorPath`
- [x] `UC14-S1-P2` satisfied by `ParityChecker.compareFlowParity`; `FlowManifest`, `FlowMap`, `SchemaCatalog`
- [x] `UC14-S1-P3` satisfied by `ParityChecker.checkParity`; `ArtifactRecord`, `ApprovalRecord`, `SchemaCatalog` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I21, I22, I36, I38, I39; S-01 Seed mirror and flow parity`
- Glossary terms used: Schema, SeedMirror, FlowMap, FlowManifest, ParityCheck, ParityFinding
- Design rationale from 9A/9B: Parity compares host/seed and flow read-only; green result returns no errors and no warnings.

### Scenario S2: PARIDAD FALLIDA POR AUSENCIA O CONTENIDO

#### Requirement Traceability

- Use case steps: `brief 2a`
- SSD: `SSD UC14 Verificar la paridad del método S2`
- Operation contracts: `checkParity() (S2)`

#### Design Sequence Diagram

![DSD UC14 Verificar la paridad del método - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo%20-%20S2.sequenceDiagram/DSD_UC14_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.parity class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

![elvenforge.execution.paths class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.method.flows class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.storage.schema class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC14-S2-P1` satisfied by `ParityChecker.compareSchemaMirror` / `compareFlowParity`
- [x] `UC14-S2-P2` satisfied by `ParityChecker.checkParity` returning `parityFailed(errors)`
- [x] `UC14-S2-P3` satisfied by `ParityChecker` read-only; `SchemaCatalog`, `FlowMap`, `FlowManifest`, `ArtifactRecord`, `ApprovalRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I38, I39; U-01 errores accionables`
- Glossary terms used: Schema, SeedMirror, ParityCheck, ParityFinding
- Design rationale from 9A/9B: Missing/content findings report path and kind; non-green parity blocks change completion.

### Scenario S3: PARIDAD CON AVISOS DE FORMATO

#### Requirement Traceability

- Use case steps: `brief 2b`
- SSD: `SSD UC14 Verificar la paridad del método S3`
- Operation contracts: `checkParity() (S3)`

#### Design Sequence Diagram

![DSD UC14 Verificar la paridad del método - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo%20-%20S3.sequenceDiagram/DSD_UC14_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.parity class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

![elvenforge.execution.paths class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.method.flows class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.storage.schema class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC14-S3-P1` satisfied by `ParityChecker.compareSchemaMirror` (solo findings `format`)
- [x] `UC14-S3-P2` satisfied by `ParityChecker.checkParity` returning `parityPassedWithWarnings(warnings)`
- [x] `UC14-S3-P3` satisfied by `ParityChecker` read-only; `SchemaCatalog`, `ArtifactRecord` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I21, I38, VP-007`
- Glossary terms used: Schema, SeedMirror, ParityFinding
- Design rationale from 9A/9B: EOL/BOM differences are format warnings and do not block parity.

## Consolidated Design Class View (Use Case Level)

![elvenforge.execution.parity class diagram - UC14 Verificar la paridad del método](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.parity.classDiagram/elvenforge.execution.parity.classDiagram.svg)

![elvenforge.execution.paths class diagram - UC14 Verificar la paridad del método](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.method.flows class diagram - UC14 Verificar la paridad del método](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.method.flows.classDiagram/elvenforge.method.flows.classDiagram.svg)

![elvenforge.storage.schema class diagram - UC14 Verificar la paridad del método](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
