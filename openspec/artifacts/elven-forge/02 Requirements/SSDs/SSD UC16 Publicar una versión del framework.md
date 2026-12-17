# System Sequence Diagram - UC16 Publicar una versión del framework

[Use Case](../use-cases/UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md)

## Scenario 1 - PUBLICACION DE UNA REVISION

```plantuml
@startuml
title SSD - UC16 Publicar una version del framework - S1 PUBLICACION DE UNA REVISION

actor "Mantenedor" as Maint
participant "System" as System

Maint -> System: publishVersion(tag)
System -> System: checkParity()
System -> System: verifyIterationClosed(iteration)
System -> System: tagRevision(tag, revision)
System --> Maint: versionPublished(tag, revision)

note over System
La paridad desarrollado/distribuido es verde y la iteracion esta cerrada con su
ledger e historial: se deja una revision etiquetada y reproducible (I21, I39,
I45, I46).
end note
@enduml
```

## Scenario 2 - PARIDAD NO VERDE

```plantuml
@startuml
title SSD - UC16 Publicar una version del framework - S2 PARIDAD NO VERDE

actor "Mantenedor" as Maint
participant "System" as System

Maint -> System: publishVersion(tag)
System -> System: checkParity()
System --> Maint: publicationBlockedByParity(errors)

note over System
Hay ficheros ausentes o contenido distinto entre desarrollo y distribucion:
no se crea Publication ni tag de revision (I39, I45).
end note
@enduml
```

## Scenario 3 - ITERACION ABIERTA O SIN HISTORIAL

```plantuml
@startuml
title SSD - UC16 Publicar una version del framework - S3 ITERACION ABIERTA O SIN HISTORIAL

actor "Mantenedor" as Maint
participant "System" as System

Maint -> System: publishVersion(tag)
System -> System: verifyIterationClosed(iteration)
System --> Maint: publicationBlockedByIteration(iteration, findings)

note over System
La iteracion no esta cerrada en el Ledger con su historial: no se declara la
revision como publicada ni se crea tag (I8, I45).
end note
@enduml
```

## Scenario 4 - ETIQUETA YA EXISTENTE

```plantuml
@startuml
title SSD - UC16 Publicar una version del framework - S4 ETIQUETA YA EXISTENTE

actor "Mantenedor" as Maint
participant "System" as System

Maint -> System: publishVersion(tag)
System -> System: tagRevision(tag, revision)
System --> Maint: publicationTagExists(tag)

note over System
La etiqueta ya identifica una revision publicada: no se reescribe ni se mueve
el tag existente (I46).
end note
@enduml
```

## Traceability

- S1 PUBLICACION DE UNA REVISION: brief de UC16 (paridad desarrollado/distribuido verde, cierre de iteracion con historial y revision etiquetada reproducible).
- S2 PARIDAD NO VERDE: extension cuando la paridad entre lo desarrollado y lo distribuido no esta verde.
- S3 ITERACION ABIERTA O SIN HISTORIAL: extension cuando la iteracion no esta cerrada o carece del historial/ledger requerido.
- S4 ETIQUETA YA EXISTENTE: extension cuando la etiqueta ya existe y no debe reescribirse.
- Notes:
  - `publishVersion(tag)` es el nombre estable para Operation Contracts del paso 4.
  - `checkParity`, `verifyIterationClosed` y `tagRevision` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I8, I21, I39, I45, I46.
