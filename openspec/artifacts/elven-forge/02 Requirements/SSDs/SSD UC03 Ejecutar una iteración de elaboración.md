# System Sequence Diagram - UC03 Ejecutar una iteraciÃ³n de elaboraciÃ³n

[Use Case](../use-cases/UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md)

## Scenario 1 â€” FLUJO PRINCIPAL DE LA ITERACIÃ“N

```plantuml
@startuml
title SSD - UC03 Ejecutar una iteracion de elaboracion - S1 FLUJO PRINCIPAL

actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agente
participant "System" as System

Dev -> System: startIteration(domain)
System -> System: resolveCurrentStep(state)
System --> Dev: currentStep(step, contract)

loop por cada paso del alcance de la iteracion
  Agente -> System: validateArtifact(step, artifact)
  System --> Agente: validationResult(errors, warnings)
  Dev -> System: approveStep(token)
  System -> System: recordApproval(phase, step, token, date, hashes)
  System -> System: persistStep(step, artifacts)
  System --> Dev: stepPersisted(step)
end

Dev -> System: closeIteration(domain)
System -> System: recordHistoryAndAudit(iteration)
System --> Dev: iterationSummary(approvedSteps, evidence)

note over System
El bucle se repite hasta cubrir el alcance de la iteracion.
La validacion, la aprobacion y la persistencia se delegan en UC10, UC06 y UC11.
end note
@enduml
```

## Traceability

- S1 FLUJO PRINCIPAL: pasos 1-6 del brief de UC03: iniciar, resolver el paso, validar, aprobar, persistir y cerrar con historial y auditoria.
- Notes:
  - `startIteration`, `resolveCurrentStep`, `closeIteration` y `recordHistoryAndAudit` son operaciones propias de UC03.
  - `validateArtifact` (UC10), `approveStep` (UC06) y `persistStep` (UC11) se reutilizan por include: mismo nombre de operacion en los cuatro SSDs.
  - Invariantes relevantes: I3, I6, I7, I8, I13, I14, I16, I17, I19, I22.
