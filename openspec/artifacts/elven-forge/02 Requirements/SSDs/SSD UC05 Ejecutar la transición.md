# System Sequence Diagram - UC05 Ejecutar la transición

[Use Case](../use-cases/UC05%20Ejecutar%20la%20transici%C3%B3n.md)

## Scenario 1 - TRANSICION NO DISPONIBLE EN V1

```plantuml
@startuml
title SSD - UC05 Ejecutar la transicion - S1 TRANSICION NO DISPONIBLE EN V1

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: startTransition(domain)
System -> System: checkTransitionManifest(phase)
System --> Dev: transitionNotAvailable(phase)

note over System
v1 no declara manifiesto ni contratos de paso de transicion: no se propone
ningun DeliveryStep ni se puede aprobar un Gate (I42, EP-005).
end note
@enduml
```

## Scenario 2 - FLUJO PLANIFICADO DE TRANSICION (TBD)

```plantuml
@startuml
title SSD - UC05 Ejecutar la transicion - S2 FLUJO PLANIFICADO DE TRANSICION (TBD)

actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agente
participant "System" as System

Dev -> System: startTransition(domain)
System -> System: checkTransitionManifest(phase)
System -> System: proposeDeliveryStep(kind)
System --> Dev: currentDeliveryStep(step, contract) [TBD]

Agente -> System: verifyDeliveryStep(step, evidence)
System --> Agente: verificationResult(errors, warnings) [TBD]

Dev -> System: approveStep(token)
System --> Dev: approvalResult(estado, nextStep)

Dev -> System: closeTransition(domain)
System -> System: verifyDelivery(transition)
System --> Dev: deliveryRecorded(record) [TBD]

note over System
Flujo planificado: manifiesto, contratos de paso y verificacion de entrega
estan pendientes (EP-005, I42); cada DeliveryStep exige aprobacion y
evidencia antes de registrar lo entregado (I43). approveStep se reutiliza de UC06.
end note
@enduml
```

## Traceability

- S1 TRANSICION NO DISPONIBLE EN V1: limitacion vigente declarada en el brief de UC05: no existen manifiestos ni contratos de paso para transicion (EP-005).
- S2 FLUJO PLANIFICADO DE TRANSICION (TBD): flujo del brief de UC05 (despliegue, migracion, formacion y estabilizacion, cada uno con aprobacion y evidencia, y constancia de lo entregado); pasos y contratos TBD por EP-005.
- Notes:
  - `startTransition`, `verifyDeliveryStep` y `closeTransition` son nombres estables propuestos para los Operation Contracts del paso 4, con postcondiciones TBD mientras EP-005 siga abierto.
  - `approveStep` se reutiliza de UC06 con el mismo nombre.
  - `checkTransitionManifest`, `proposeDeliveryStep` y `verifyDelivery` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I3, I6, I7, I8, I42, I43.
