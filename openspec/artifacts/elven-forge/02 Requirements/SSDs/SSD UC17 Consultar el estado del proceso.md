# System Sequence Diagram - UC17 Consultar el estado del proceso

[Use Case](../use-cases/UC17%20Consultar%20el%20estado%20del%20proceso.md)

## Scenario 1 - CONSULTA DEL ESTADO DEL DOMINIO ACTIVO

```plantuml
@startuml
title SSD - UC17 Consultar el estado del proceso - S1 CONSULTA DEL ESTADO DEL DOMINIO ACTIVO

actor "Responsable tecnico" as RT
participant "System" as System

RT -> System: inspectProcessStatus()
System -> System: readProcessState(domain)
System --> RT: processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)

note over System
La consulta es read-only: devuelve el estado del dominio activo sin mutar
estado, aprobaciones, artefactos ni journal (I47).
end note
@enduml
```

## Scenario 2 - VARIOS DOMINIOS ACTIVOS

```plantuml
@startuml
title SSD - UC17 Consultar el estado del proceso - S2 VARIOS DOMINIOS ACTIVOS

actor "Responsable tecnico" as RT
participant "System" as System

RT -> System: inspectProcessStatus()
System -> System: readProcessState(domain)
System -> System: listOtherDomains(activeDomain)
System --> RT: processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)

note over System
Con varios dominios, la respuesta distingue el dominio activo de los demas
sin cambiar la seleccion ni escribir en ningun dominio (I47, I25).
end note
@enduml
```

## Scenario 3 - DOMINIO ACTIVO AMBIGUO

```plantuml
@startuml
title SSD - UC17 Consultar el estado del proceso - S3 DOMINIO ACTIVO AMBIGUO

actor "Responsable tecnico" as RT
participant "System" as System

RT -> System: inspectProcessStatus()
System -> System: listActiveDomains()
System --> RT: activeDomainRequired(registeredDomains)

note over System
Sin dominio activo resuelto no se lee estado de ningun dominio; se listan los
dominios registrados y no se muta la seleccion (I47, I25).
end note
@enduml
```

## Traceability

- S1 CONSULTA DEL ESTADO DEL DOMINIO ACTIVO: brief de UC17 (consultar el dominio activo y obtener fase, iteracion, paso en curso y artefactos pendientes).
- S2 VARIOS DOMINIOS ACTIVOS: extension cuando hay varios dominios registrados; la respuesta distingue el activo de los demas.
- S3 DOMINIO ACTIVO AMBIGUO: extension cuando no hay dominio activo resuelto; se devuelve activeDomainRequired sin leer ni mutar estado.
- Notes:
  - `inspectProcessStatus()` es el nombre estable para Operation Contracts del paso 4.
  - `readProcessState`, `listOtherDomains` y `listActiveDomains` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I9, I25, I26, I30, I47.
