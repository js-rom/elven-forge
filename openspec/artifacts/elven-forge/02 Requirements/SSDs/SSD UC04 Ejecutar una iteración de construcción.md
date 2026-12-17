# System Sequence Diagram - UC04 Ejecutar una iteración de construcción

[Use Case](../use-cases/UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md)

## Scenario 1 - FLUJO PLANIFICADO DE CONSTRUCCION (TBD)

```plantuml
@startuml
title SSD - UC04 Ejecutar una iteracion de construccion - S1 FLUJO PLANIFICADO DE CONSTRUCCION (TBD)

actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agente
participant "System" as System

Dev -> System: startConstructionIteration(domain)
System -> System: proposeConstructionStep(iteration)
System --> Dev: currentStep(step, contract) [TBD]

Agente -> System: verifyConstructionStep(step, evidence)
System --> Agente: verificationResult(errors, warnings) [TBD]

Dev -> System: approveStep(token)
System --> Dev: approvalResult(estado, nextStep)

Dev -> System: closeConstructionIteration(domain)
System -> System: verifyIteration(iteration)
System --> Dev: iterationClosed(summary) [TBD]

note over System
Flujo planificado: manifiesto, contratos de paso y verificacion de iteracion
estan pendientes (EP-005, I31). approveStep se reutiliza de UC06.
end note
@enduml
```

## Scenario 2 - CONSTRUCCION NO DISPONIBLE EN V1

```plantuml
@startuml
title SSD - UC04 Ejecutar una iteracion de construccion - S2 CONSTRUCCION NO DISPONIBLE EN V1

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: startConstructionIteration(domain)
System -> System: checkConstructionManifest(phase)
System --> Dev: constructionNotAvailable(phase)

note over System
v1 no declara manifiesto ni contratos de paso de construccion: no se propone
ningun Step ni se puede aprobar un Gate (I31, EP-005).
end note
@enduml
```

## Traceability

- S1 FLUJO PLANIFICADO DE CONSTRUCCION (TBD): flujo del brief de UC04 (proponer paso, implementar y verificar el Agente, aprobar el Desarrollador, verificar y cerrar la iteracion); pasos y contratos TBD por EP-005.
- S2 CONSTRUCCION NO DISPONIBLE EN V1: limitacion vigente declarada en el brief de UC04: no existen manifiestos ni contratos de paso para construccion.
- Notes:
  - `startConstructionIteration`, `verifyConstructionStep` y `closeConstructionIteration` son nombres estables propuestos para los Operation Contracts del paso 4, con postcondiciones TBD mientras EP-005 siga abierto.
  - `approveStep` se reutiliza de UC06 con el mismo nombre.
  - `proposeConstructionStep`, `verifyIteration` y `checkConstructionManifest` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I3, I6, I7, I8, I31.
