# System Sequence Diagram - UC09 Resolver el paso actual

[Use Case](../use-cases/UC09%20Resolver%20el%20paso%20actual.md)

## Scenario 1 - PASO ACTUAL PENDIENTE

```plantuml
@startuml
title SSD - UC09 Resolver el paso actual - S1 PASO ACTUAL PENDIENTE

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: resolveCurrentStep(state)
System -> System: loadStepContract(step)
System --> Agente: currentStep(step, contract)

note over System
Si current_step sigue en pending_steps, se conserva como paso activo y solo
se carga el contrato de ese paso (I6, I30).
end note
@enduml
```

## Scenario 2 - PRIMER PASO PENDIENTE

```plantuml
@startuml
title SSD - UC09 Resolver el paso actual - S2 PRIMER PASO PENDIENTE

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: resolveCurrentStep(state)
System -> System: firstPendingStep(state)
System -> System: loadStepContract(step)
System --> Agente: currentStep(step, contract)

note over System
Si current_step ya no esta en pending_steps, se toma el primer paso pendiente
como activo y se carga unicamente su contrato (I6, I30).
end note
@enduml
```

## Scenario 3 - SIN PASOS PENDIENTES

```plantuml
@startuml
title SSD - UC09 Resolver el paso actual - S3 SIN PASOS PENDIENTES

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: resolveCurrentStep(state)
System --> Agente: noPendingStep(phase)

note over System
Sin pasos en pending_steps no hay paso activo ni contrato que cargar (I30).
end note
@enduml
```

## Traceability

- S1 PASO ACTUAL PENDIENTE: brief de UC09 (consulta el estado; si el paso en curso sigue pendiente, lo conserva y carga solo su contrato).
- S2 PRIMER PASO PENDIENTE: brief de UC09 (si el paso en curso ya no esta pendiente, toma el primero de la lista y carga su contrato).
- S3 SIN PASOS PENDIENTES: extension cuando no quedan pasos pendientes; no hay paso activo ni contrato que cargar.
- Notes:
  - `resolveCurrentStep(state)` es el nombre estable para Operation Contracts del paso 4 y reutiliza el nombre del diseno vigente.
  - `loadStepContract` y `firstPendingStep` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I3, I6, I7, I30.
