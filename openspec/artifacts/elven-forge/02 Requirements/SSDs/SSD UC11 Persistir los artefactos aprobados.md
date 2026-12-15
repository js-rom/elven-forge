# System Sequence Diagram - UC11 Persistir los artefactos aprobados

[Use Case](../use-cases/UC11%20Persistir%20los%20artefactos%20aprobados.md)

## Scenario 1 â€” PERSISTENCIA COMPLETA

```plantuml
@startuml
title SSD - UC11 Persistir los artefactos aprobados - S1 PERSISTENCIA COMPLETA

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: persistStep(step, artifacts)
System -> System: resolveDomain(router)
System -> System: resolvePaths(artifacts, schema)
System -> System: writeArtifacts(paths)
System -> System: recordEvidence(iteration, step)
System -> System: markPersisted(artifacts)
System -> System: verifyBatch(aprobados, persistidos)
System --> Agente: persistenceResult(writtenPaths, batchComplete)

note over System
Cada ruta se resuelve como artifacts_root/path sustituyendo placeholders.
Si el fichero existe se actualiza, no se sobrescribe a ciegas.
end note
@enduml
```

## Scenario 2 â€” domain NO RESUELTO

```plantuml
@startuml
title SSD - UC11 Persistir los artefactos aprobados - S2 domain NO RESUELTO

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: persistStep(step, artifacts)
System -> System: resolveDomain(router)
System --> Agente: domainRejected(domainUnresolved)

note over System
Rechazo sin escribir ningun fichero; el estado no cambia.
end note
@enduml
```

## Scenario 3 â€” RUTA NO RESOLUBLE

```plantuml
@startuml
title SSD - UC11 Persistir los artefactos aprobados - S3 RUTA NO RESOLUBLE

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: persistStep(step, artifacts)
System -> System: resolveDomain(router)
System -> System: resolvePaths(artifacts, schema)
System --> Agente: unresolvableArtifact(artifact, missingPlaceholder)

Agente -> System: persistStep(step, artifacts, explicitFile)
System -> System: resolvePaths(artifacts, schema)
System -> System: writeArtifacts(paths)
System --> Agente: persistenceResult(writtenPaths, batchComplete)

note over System
Un placeholder sin valor deja la ruta no resoluble: se pide fichero explicito,
nunca se inventa una ruta.
end note
@enduml
```

## Scenario 4 â€” LOTE INCOMPLETO

```plantuml
@startuml
title SSD - UC11 Persistir los artefactos aprobados - S4 LOTE INCOMPLETO

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: persistStep(step, artifacts)
System -> System: resolveDomain(router)
System -> System: resolvePaths(artifacts, schema)
System -> System: writeArtifacts(paths)
System --> Agente: writeFailed(failedArtifact)
System -> System: recordEvidence(iteration, step, incompleteBatch)
System -> System: verifyBatch(aprobados, persistidos)
System --> Agente: incompleteBatch(pendingArtifacts)

note over System
El artefacto afectado no se marca persistido; el reintento solo escribe los que faltan.
end note
@enduml
```

## Traceability

- S1 PERSISTENCIA COMPLETA: pasos 1-8 del Main Success Scenario de UC11 (actor: Agente).
- S2 domain NO RESUELTO: extension step 2a (el domain no esta registrado o su configuracion no existe).
- S3 RUTA NO RESOLUBLE: extension step 3a (un placeholder no tiene valor para este paso).
- S4 LOTE INCOMPLETO: extensiones step 4a y 7a (fallo de escritura / algun aprobado quedo sin persistir).
- Notes:
  - Las operaciones `resolveDomain`, `resolvePaths`, `writeArtifacts`, `recordEvidence`, `markPersisted` y `verifyBatch` son responsabilidad del sistema (self-messages), no objetos internos de diseno (I9, I10, I11, I12, I13).
  - `persistStep` y `persistenceResult` son los nombres estables para los Operation Contracts del paso 4.
  - Invariantes relevantes: I9, I10, I11, I12, I13, I14, I15, I16, I17.
