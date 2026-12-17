# System Sequence Diagram - E7-S2 Puente MCP Connected Mode

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)

## Scenario 1 - ANALISIS LOCAL DISPONIBLE

```plantuml
@startuml
title SSD - E7-S2 Puente MCP Connected Mode - S1 ANALISIS LOCAL DISPONIBLE

actor "Agente (driver)" as Agent
participant "System" as System

Agent -> System: requestLocalAnalysis(filePaths)
System -> System: resolveIdeBinding(workspace)
System -> System: analyzeFileList(filePaths)
System --> Agent: localQualityFindings(findings)

note over System
El puente usa SonarQube MCP Server en stdio y SonarQube for IDE en Connected
Mode; la peticion es read-only y devuelve reglas, severidad y rango (I51).
end note
@enduml
```

## Scenario 2 - PUENTE NO DISPONIBLE

```plantuml
@startuml
title SSD - E7-S2 Puente MCP Connected Mode - S2 PUENTE NO DISPONIBLE

actor "Agente (driver)" as Agent
participant "System" as System

Agent -> System: requestLocalAnalysis(filePaths)
System -> System: resolveIdeBinding(workspace)
System --> Agent: bridgeUnavailable(reason)

note over System
Si la extension o el puerto no estan disponibles no se registra un PASS; se
devuelve bridgeUnavailable y el gate final de servidor sigue siendo obligatorio
(I51).
end note
@enduml
```

## Traceability

- S1 ANALISIS LOCAL DISPONIBLE: alcance S2; el MCP oficial devuelve hallazgos locales estructurados.
- S2 PUENTE NO DISPONIBLE: extension si no hay binding/puerto activo; fallback explicito sin falso PASS.
- Operations: `requestLocalAnalysis(filePaths)`; self-messages `resolveIdeBinding`, `analyzeFileList`.
- Invariants: I51.
