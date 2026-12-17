# Use Case Realization - UC08 Gestionar los dominios del repositorio

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | First draft for use case realization mapping. | js-rom |

## Goal

Esta realizacion materializa UC08 Gestionar los dominios del repositorio en el diseno de objetos: DomainPaths valida configuracion y schema, registra y consulta dominios en el router y resuelve dominio, estado, journal y artefactos; SessionPin conserva el pin de sesion; DomainConfig y SchemaCatalog aportan configuracion y schema. No se anade ningun elemento de diseno fuera de 9A/9B.

## Inputs and References

- [Use Case](../../02%20Requirements/use-cases/UC08%20Gestionar%20los%20dominios%20del%20repositorio.md)
- [System Sequence Diagrams](../../02%20Requirements/SSDs/SSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E2)](../Logical%20View/02%20E2%20domain-to-design-transition.md)
- Glossary is not a persisted artifact in E2; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD UC08 Gestionar los dominios del repositorio - S1](../Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S1.sequenceDiagram.plantuml)
  - [DSD UC08 Gestionar los dominios del repositorio - S2](../Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S2.sequenceDiagram.plantuml)
  - [DSD UC08 Gestionar los dominios del repositorio - S3](../Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S3.sequenceDiagram.plantuml)
  - [DSD UC08 Gestionar los dominios del repositorio - S4](../Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S4.sequenceDiagram.plantuml)
  - [DSD UC08 Gestionar los dominios del repositorio - S5](../Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S5.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.execution.paths class diagram](../Logical%20View/elvenforge.execution.paths.classDiagram.plantuml)
  - [elvenforge.storage.conventions class diagram](../Logical%20View/elvenforge.storage.conventions.classDiagram.plantuml)
  - [elvenforge.storage.schema class diagram](../Logical%20View/elvenforge.storage.schema.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief 1, 3, 4 | S1 - ALTA Y CONSULTA DE DOMINIO | SSD UC08 Gestionar los dominios del repositorio S1 | registerDomain(domain, configPath) (S1); listDomains() (S1) | UC08-S1-P1..P6 | I9, I15, I25, I26, I27; R-04 aislamiento de sesion; U-03 seleccion explicita | reviewed |
| brief 2 | S2 - CAMBIO DE DOMINIO ACTIVO | SSD UC08 Gestionar los dominios del repositorio S2 | selectActiveDomain(domain) (S2) | UC08-S2-P1..P3 | I9, I25, I26, I27; R-04 aislamiento de sesion | reviewed |
| brief 1a | S3 - CONFIGURACION DE DOMINIO INVALIDA | SSD UC08 Gestionar los dominios del repositorio S3 | registerDomain(domain, configPath) (S3) | UC08-S3-P1..P3 | I26, I27; U-01 errores accionables; Sec-03 validacion config/schema | reviewed |
| brief 5 | S4 - DOMINIO ACTIVO AMBIGUO | SSD UC08 Gestionar los dominios del repositorio S4 | resolveActiveDomain() (S4) | UC08-S4-P1..P2 | I25; R-04 aislamiento de sesion; U-04 seleccion explicita | reviewed |
| brief 5a | S5 - PIN DE SESION DESCONOCIDO | SSD UC08 Gestionar los dominios del repositorio S5 | resolveActiveDomain(sessionId) (S5) | UC08-S5-P1..P2 | I25; U-01 errores accionables; R-04 aislamiento de sesion | reviewed |

## Scenario Realizations

### Scenario S1: ALTA Y CONSULTA DE DOMINIO

#### Requirement Traceability

- Use case steps: `brief 1, 3, 4`
- SSD: `SSD UC08 Gestionar los dominios del repositorio S1`
- Operation contracts: `registerDomain(domain, configPath) (S1); listDomains() (S1)`

#### Design Sequence Diagram

![DSD UC08 Gestionar los dominios del repositorio - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S1.sequenceDiagram/DSD_UC08_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.paths class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.conventions class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.storage.schema class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC08-S1-P1` satisfied by `DomainConfig` + `DomainPaths` (`registerDomain`)
- [x] `UC08-S1-P2` satisfied by `DomainPaths` -> `SchemaCatalog` (`resolveDomainPaths`)
- [x] `UC08-S1-P3` satisfied by `DomainPaths.registerDomain` result
- [x] `UC08-S1-P4` satisfied by `DomainPaths`; `StateDocument` unchanged
- [x] `UC08-S1-P5` satisfied by `DomainPaths.listDomains` result
- [x] `UC08-S1-P6` satisfied by `DomainPaths`; `StateDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I9, I15, I25, I26, I27; R-04 aislamiento de sesion; U-03 seleccion explicita`
- Glossary terms used: Domain, Router, DomainConfig, Schema, Artifact
- Design rationale from 9A/9B: DomainPaths valida config/schema y registra una entrada unica en el router; listDomains devuelve registrados y dominio activo.

### Scenario S2: CAMBIO DE DOMINIO ACTIVO

#### Requirement Traceability

- Use case steps: `brief 2`
- SSD: `SSD UC08 Gestionar los dominios del repositorio S2`
- Operation contracts: `selectActiveDomain(domain) (S2)`

#### Design Sequence Diagram

![DSD UC08 Gestionar los dominios del repositorio - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S2.sequenceDiagram/DSD_UC08_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.paths class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.schema class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC08-S2-P1` satisfied by `SessionPin` + `DomainConfig` (activeDomain)
- [x] `UC08-S2-P2` satisfied by `DomainPaths` + `SessionPin`
- [x] `UC08-S2-P3` satisfied by `DomainPaths`; `StateDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I9, I25, I26, I27; R-04 aislamiento de sesion`
- Glossary terms used: Domain, Router, SessionBinding (SessionPin), Schema
- Design rationale from 9A/9B: DomainPaths resuelve desde el router y fija el pin de sesion; no se mueven ficheros.

### Scenario S3: CONFIGURACION DE DOMINIO INVALIDA

#### Requirement Traceability

- Use case steps: `brief 1a`
- SSD: `SSD UC08 Gestionar los dominios del repositorio S3`
- Operation contracts: `registerDomain(domain, configPath) (S3)`

#### Design Sequence Diagram

![DSD UC08 Gestionar los dominios del repositorio - S3](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S3.sequenceDiagram/DSD_UC08_S3.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.paths class diagram - S3 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC08-S3-P1` satisfied by `DomainPaths` (`validateDomainConfig`)
- [x] `UC08-S3-P2` satisfied by `DomainPaths`; `StateDocument` unchanged
- [x] `UC08-S3-P3` satisfied by `DomainPaths`; `LedgerDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I26, I27; U-01 errores accionables; Sec-03 validacion config/schema`
- Glossary terms used: Domain, Router, DomainConfig, Schema
- Design rationale from 9A/9B: Configuracion invalida o schema ausente rechazan el alta sin crear entrada en el router.

### Scenario S4: DOMINIO ACTIVO AMBIGUO

#### Requirement Traceability

- Use case steps: `brief 5`
- SSD: `SSD UC08 Gestionar los dominios del repositorio S4`
- Operation contracts: `resolveActiveDomain() (S4)`

#### Design Sequence Diagram

![DSD UC08 Gestionar los dominios del repositorio - S4](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S4.sequenceDiagram/DSD_UC08_S4.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.paths class diagram - S4 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC08-S4-P1` satisfied by `DomainPaths` (resolution chain)
- [x] `UC08-S4-P2` satisfied by `DomainPaths`; `StateDocument` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I25; R-04 aislamiento de sesion; U-04 seleccion explicita`
- Glossary terms used: Domain, Router, SessionBinding
- Design rationale from 9A/9B: Con varios dominios activos sin seleccion se devuelve activeDomainRequired; no se elige en silencio.

### Scenario S5: PIN DE SESION DESCONOCIDO

#### Requirement Traceability

- Use case steps: `brief 5a`
- SSD: `SSD UC08 Gestionar los dominios del repositorio S5`
- Operation contracts: `resolveActiveDomain(sessionId) (S5)`

#### Design Sequence Diagram

![DSD UC08 Gestionar los dominios del repositorio - S5](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20S5.sequenceDiagram/DSD_UC08_S5.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.paths class diagram - S5 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `UC08-S5-P1` satisfied by `SessionPin` + `DomainPaths`
- [x] `UC08-S5-P2` satisfied by `SessionPin`; `DomainPaths` unchanged

#### Supplementary Specification and Glossary Alignment

- Constraints applied: `I25; U-01 errores accionables; R-04 aislamiento de sesion`
- Glossary terms used: Domain, SessionBinding (SessionPin)
- Design rationale from 9A/9B: Un pin de sesion a un dominio no registrado devuelve unknownSessionBinding sin fallback.

## Consolidated Design Class View (Use Case Level)

![elvenforge.execution.paths class diagram - UC08 Gestionar los dominios del repositorio](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.paths.classDiagram/elvenforge.execution.paths.classDiagram.svg)

![elvenforge.storage.conventions class diagram - UC08 Gestionar los dominios del repositorio](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.conventions.classDiagram/elvenforge.storage.conventions.classDiagram.svg)

![elvenforge.storage.schema class diagram - UC08 Gestionar los dominios del repositorio](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.storage.schema.classDiagram/elvenforge.storage.schema.classDiagram.svg)

## Validation Checklist

- [x] One document for this use case, containing all mapped scenarios
- [x] Each scenario has Use Case -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and/or consolidated (embedded SVGs)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming match OpenSpec convention
