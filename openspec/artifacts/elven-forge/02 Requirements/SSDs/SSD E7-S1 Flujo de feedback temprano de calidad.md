# System Sequence Diagram - E7-S1 Flujo de feedback temprano de calidad

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)

## Scenario 1 - MICROCICLO LIMPIO

```plantuml
@startuml
title SSD - E7-S1 Flujo de feedback temprano de calidad - S1 MICROCICLO LIMPIO

actor "Agente (driver)" as Agent
participant "System" as System

Agent -> System: runEarlyQualityCheck(changedPaths)
System -> System: collectChangedLines(scope)
System -> System: readQualityPolicy(policy)
System -> System: analyzeChangedFiles(changedPaths)
System --> Agent: earlyQualityFindings(findings)

note over System
Solo se evaluan ficheros y lineas cambiadas de test y produccion; los
hallazgos legacy en lineas no tocadas no bloquean (I49, I50).
end note
@enduml
```

## Scenario 2 - HALLAZGO NUEVO BLOQUEA EL MICROCICLO

```plantuml
@startuml
title SSD - E7-S1 Flujo de feedback temprano de calidad - S2 HALLAZGO NUEVO BLOQUEA EL MICROCICLO

actor "Agente (driver)" as Agent
participant "System" as System

Agent -> System: runEarlyQualityCheck(changedPaths)
System -> System: collectChangedLines(scope)
System -> System: classifyFindings(findings)
System --> Agent: earlyQualityFindings(findings, blocked=true)
Agent -> System: runEarlyQualityCheck(correctedPaths)

note over System
Un hallazgo nuevo de BUG, VULNERABILITY, SECURITY_HOTSPOT o CODE_SMELL
bloquea el avance hasta corregirlo o allowlistarlo con evidencia (I50, I51).
end note
@enduml
```

## Traceability

- S1 MICROCICLO LIMPIO: alcance S1; flujo de calidad temprana sin hallazgos nuevos bloqueantes.
- S2 HALLAZGO NUEVO BLOQUEA EL MICROCICLO: extension cuando hay un hallazgo nuevo de los cuatro tipos; obliga a corregir y repetir.
- Operations: `runEarlyQualityCheck(changedPaths)`; self-messages `collectChangedLines`, `readQualityPolicy`, `analyzeChangedFiles`, `classifyFindings`.
- Invariants: I49, I50, I51.
