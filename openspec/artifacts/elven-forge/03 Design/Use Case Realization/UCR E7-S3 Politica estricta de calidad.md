# Use Case Realization - E7-S3 Politica estricta de calidad

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Iteration draft | 2026-12-17 | E7 support realization for E7-S3. | js-rom |

## Goal

Esta realizacion materializa la politica de soporte E7-S3: QualityGateEngine.evaluateQualityPolicy bloquea todo hallazgo nuevo no allowlistado de BUG, VULNERABILITY, SECURITY_HOTSPOT o CODE_SMELL con independencia de severidad, excluye deuda legacy en lineas no tocadas y solo acepta allowlist en rule#component:line exacta con evidencia.

## Inputs and References

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [SSD](../../02%20Requirements/SSDs/SSD%20E7-S3%20Politica%20estricta%20de%20calidad.md)
- [Operation Contracts](../../02%20Requirements/Operation%20Contracts/E7-S3%20Politica%20estricta%20de%20calidad%20-%20Operation%20Contracts.md)
- [Supplementary Specification](../../02%20Requirements/supplementary-specification.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)
- [Domain Semantics](../../01%20Business%20Modeling/Domain%20Semantics.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Domain-to-Design Transition Map (E7)](../Logical%20View/07%20E7%20domain-to-design-transition.md)
- Glossary is not a persisted artifact; terms follow the Domain Model and Domain Semantics.
- Design Sequence Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [DSD E7-S3 Politica estricta de calidad - S1](../Logical%20View/DSD%20E7-S3%20Politica%20estricta%20de%20calidad%20-%20S1.sequenceDiagram.plantuml)
  - [DSD E7-S3 Politica estricta de calidad - S2](../Logical%20View/DSD%20E7-S3%20Politica%20estricta%20de%20calidad%20-%20S2.sequenceDiagram.plantuml)
- Design Class Diagrams (9B) - plain text links to the original `.plantuml` files:
  - [elvenforge.execution.validation.classDiagram](../Logical%20View/elvenforge.execution.validation.classDiagram.plantuml)

## Scenario Mapping

| Use Case Steps | Scenario | SSD Reference | Operation Contract(s) | Key Postconditions | Design References (9A/9B) | Supplementary and Glossary Notes | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| brief | S1 - HALLAZGO NUEVO BLOQUEA | SSD E7-S3 S1 | `evaluateQualityPolicy(scope, findings)` | E7-S3-S1-P1..P3 | DSD S1 | R-08 Strict new-code blocking policy, U-10; I49, I50; AD-027; scripts/quality_report.py; test_gates.py | reviewed |
| brief | S2 - ALLOWLIST EXACTA NO BLOQUEA | SSD E7-S3 S2 | `evaluateQualityPolicy(scope, findings)` | E7-S3-S2-P1..P3 | DSD S2 | R-08 Strict new-code blocking policy, U-10; I49, I50; AD-027; scripts/quality_report.py; test_gates.py | reviewed |

## Scenario Realizations

### Scenario S1: HALLAZGO NUEVO BLOQUEA

#### Requirement Traceability

- Use case steps: `brief` (support feature)
- SSD: `SSD E7-S3 S1`
- Operation contracts: `evaluateQualityPolicy(scope, findings)`

#### Design Sequence Diagram

![DSD E7-S3 Politica estricta de calidad - S1](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20E7-S3%20Politica%20estricta%20de%20calidad%20-%20S1.sequenceDiagram/DSD_E7_S3_S1.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.validation class diagram - S1 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `E7-S3-S1-P1` satisfied by `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation`
- [x] `E7-S3-S1-P2` satisfied by `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation`
- [x] `E7-S3-S1-P3` satisfied by `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: R-08 Strict new-code blocking policy, U-10; I49, I50; AD-027; scripts/quality_report.py; test_gates.py
- Glossary terms used: QualityFinding, QualityPolicy, QualityGate, QualityAllowlistEntry, blocking, allowlist
- Design rationale from 9A/9B: `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation`

### Scenario S2: ALLOWLIST EXACTA NO BLOQUEA

#### Requirement Traceability

- Use case steps: `brief` (support feature)
- SSD: `SSD E7-S3 S2`
- Operation contracts: `evaluateQualityPolicy(scope, findings)`

#### Design Sequence Diagram

![DSD E7-S3 Politica estricta de calidad - S2](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/DSD%20E7-S3%20Politica%20estricta%20de%20calidad%20-%20S2.sequenceDiagram/DSD_E7_S3_S2.svg)

#### Design Class Diagram (Scenario Slice)

![elvenforge.execution.validation class diagram - S2 slice](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

#### Operation Contract Postcondition Satisfaction

- [x] `E7-S3-S2-P1` satisfied by `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation`
- [x] `E7-S3-S2-P2` satisfied by `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation`
- [x] `E7-S3-S2-P3` satisfied by `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation`

#### Supplementary Specification and Glossary Alignment

- Constraints applied: R-08 Strict new-code blocking policy, U-10; I49, I50; AD-027; scripts/quality_report.py; test_gates.py
- Glossary terms used: QualityFinding, QualityPolicy, QualityGate, QualityAllowlistEntry, blocking, allowlist
- Design rationale from 9A/9B: `QualityGateEngine.evaluateQualityPolicy` + `loadAllowlist` + `classifyFindingTypes` + `matchExactLocation`

## Consolidated Design Class View (Use Case Level)

![elvenforge.execution.validation class diagram - E7-S3 Politica estricta de calidad](../../../../../out/openspec/artifacts/elven-forge/03%20Design/Logical%20View/elvenforge.execution.validation.classDiagram/elvenforge.execution.validation.classDiagram.svg)

## Validation Checklist

- [x] One document for this support feature, containing all mapped scenarios
- [x] Each scenario has Feature -> SSD -> Operation Contract traceability
- [x] Each scenario includes a design sequence diagram (embedded SVG)
- [x] Class design is explicit per scenario and consolidated (embedded SVG)
- [x] Postconditions are explicitly satisfied against the 9A matrix
- [x] Supplementary constraints are reflected
- [x] Glossary terminology is consistent (Glossary artifact pending; terms follow Domain Model)
- [x] Path and naming follow the support realization convention
