# System Sequence Diagram - UC02 Ejecutar la fase de inception

[Use Case](../use-cases/UC02%20Ejecutar%20la%20fase%20de%20inception.md)

## Scenario 1 - FLUJO PRINCIPAL DE INCEPTION

```plantuml
@startuml
title SSD - UC02 Ejecutar la fase de inception - S1 FLUJO PRINCIPAL DE INCEPTION

actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agente
participant "System" as System

Dev -> System: startInception(domain)
System -> System: resolveCurrentStep(state)
System --> Dev: currentStep(step, contract)

loop por cada paso de inception
  Agente -> System: validateArtifact(step, artifact)
  System --> Agente: validationResult(errors, warnings)
  Dev -> System: approveStep(token)
  System -> System: recordApproval(phase, step, token, date, hashes)
end

Agente -> System: persistBatch(artifacts)
System -> System: writeArtifacts(resolvedPaths)
System -> System: verifyBatch(approvedArtifacts, persistedArtifacts)
System --> Agente: batchPersisted(writtenPaths, batchComplete)

Dev -> System: closeInception(domain)
System -> System: recordHandoff(iteration)
System --> Dev: inceptionClosed(handoffContract)

note over System
Validar, aprobar y persistir reutilizan UC10, UC06 y el lote de artefactos.
La fase cierra solo cuando todo el lote aprobado esta persistido (I28).
end note
@enduml
```

## Scenario 2 - GATE RECHAZADO

```plantuml
@startuml
title SSD - UC02 Ejecutar la fase de inception - S2 GATE RECHAZADO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: approveStep(token)
System -> System: normalizeToken(token)
System --> Dev: invalidToken(expectedToken)

note over System
El token no corresponde al paso actual de inception: no se registra aprobacion
y el bucle continua esperando el token correcto.
end note
@enduml
```

## Scenario 3 - CHECK INCUMPLIDO

```plantuml
@startuml
title SSD - UC02 Ejecutar la fase de inception - S3 CHECK INCUMPLIDO

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: validateArtifact(step, artifact)
System -> System: applyChecks(artifact, checks)
System --> Agente: validationResult(errors, warnings)

Agente -> System: validateArtifact(step, correctedArtifact)
System --> Agente: validationResult(noErrors, warnings)

note over System
Un check declarado incumplido devuelve error; el artefacto corregido se revalida
antes de pedir el gate del paso (I18, I19).
end note
@enduml
```

## Scenario 4 - LOTE DE PERSISTENCIA INCOMPLETO

```plantuml
@startuml
title SSD - UC02 Ejecutar la fase de inception - S4 LOTE DE PERSISTENCIA INCOMPLETO

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: persistBatch(artifacts)
System -> System: writeArtifacts(resolvedPaths)
System --> Agente: writeFailed(failedArtifact)
System -> System: verifyBatch(approvedArtifacts, persistedArtifacts)
System --> Agente: incompleteBatch(pendingArtifacts)

note over System
Si un artefacto del lote no queda escrito, no se marca persistido y el cierre
de la fase se bloquea hasta reintentar los pendientes (I12, I28).
end note
@enduml
```

## Traceability

- S1 FLUJO PRINCIPAL DE INCEPTION: pasos del brief de UC02 (arrancar la fase, proponer y aprobar cada paso, persistir el lote, cerrar con relevo a elaboracion).
- S2 GATE RECHAZADO: extension del paso de aprobacion cuando el token no es valido o no corresponde al paso actual.
- S3 CHECK INCUMPLIDO: extension de la validacion previa al gate cuando un check declarado falla y el artefacto se corrige.
- S4 LOTE DE PERSISTENCIA INCOMPLETO: extension del cierre cuando el lote aprobado no queda completamente persistido.
- Notes:
  - `startInception`, `persistBatch` y `closeInception` son los nombres estables para los Operation Contracts del paso 4; `validateArtifact` y `approveStep` se reutilizan de UC10 y UC06 con el mismo nombre.
  - `resolveCurrentStep`, `recordApproval`, `writeArtifacts`, `verifyBatch` y `recordHandoff` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I1, I2, I3, I4, I5, I12, I13, I14, I18, I19, I28, I29.
