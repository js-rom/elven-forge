# System Sequence Diagram - E7-S3 Politica estricta de calidad

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)

## Scenario 1 - HALLAZGO NUEVO BLOQUEA

```plantuml
@startuml
title SSD - E7-S3 Politica estricta de calidad - S1 HALLAZGO NUEVO BLOQUEA

actor "Agente (driver)" as Agent
participant "System" as System

Agent -> System: evaluateQualityPolicy(scope, findings)
System -> System: loadAllowlist(scope)
System -> System: classifyFindingTypes(findings)
System --> Agent: qualityVerdict(blockedFindings, verdict)

note over System
Bajo politica blocking, cualquier hallazgo nuevo no allowlistado de BUG,
VULNERABILITY, SECURITY_HOTSPOT o CODE_SMELL bloquea con independencia de la
severidad (I50).
end note
@enduml
```

## Scenario 2 - ALLOWLIST EXACTA NO BLOQUEA

```plantuml
@startuml
title SSD - E7-S3 Politica estricta de calidad - S2 ALLOWLIST EXACTA NO BLOQUEA

actor "Agente (driver)" as Agent
participant "System" as System

Agent -> System: evaluateQualityPolicy(scope, findings)
System -> System: loadAllowlist(scope)
System -> System: matchExactLocation(finding, allowlist)
System --> Agent: qualityVerdict(blockedFindings, verdict)

note over System
Una entrada de allowlist solo justifica su rule#component:line exacta y debe
incluir razon, aprobador y fecha; no es una exencion global (I50).
end note
@enduml
```

## Traceability

- S1 HALLAZGO NUEVO BLOQUEA: alcance S3; todo hallazgo nuevo de los cuatro tipos bloquea bajo politica blocking.
- S2 ALLOWLIST EXACTA NO BLOQUEA: excepcion puntual con evidencia; si cambia la linea la entrada deja de aplicar.
- Operations: `evaluateQualityPolicy(scope, findings)`; self-messages `loadAllowlist`, `classifyFindingTypes`, `matchExactLocation`.
- Invariants: I50.
