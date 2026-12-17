# System Sequence Diagram - UC07 Recuperar el contexto de trabajo

[Use Case](../use-cases/UC07%20Recuperar%20el%20contexto%20de%20trabajo.md)

## Scenario 1 - RECUPERACION DEL CONTEXTO

```plantuml
@startuml
title SSD - UC07 Recuperar el contexto de trabajo - S1 RECUPERACION DEL CONTEXTO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: recoverContext(domain)
System -> System: resolveActiveDomain(domain)
System -> System: readDomainState(domain)
System -> System: readLatestJournalEntries(iteration, 2)
System --> Dev: workContext(domain, phase, iteration, activeStep, pendingSteps, approvedSteps, lastApprovals, lastEntries)

note over System
La recuperacion lee el router, resuelve el dominio activo y devuelve donde se
quedo el trabajo y que toca ahora sin modificar estado, artefactos ni journal
(I32, I33, I34). El mismo evento sirve tras compactacion del Agente.
end note
@enduml
```

## Scenario 2 - RECUPERACION CON DOMINIO AMBIGUO

```plantuml
@startuml
title SSD - UC07 Recuperar el contexto de trabajo - S2 RECUPERACION CON DOMINIO AMBIGUO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: recoverContext()
System -> System: resolveActiveDomain()
System --> Dev: activeDomainRequired(registeredDomains)

note over System
Con varios dominios activos y sin seleccion no se elige dominio ni se lee
estado o journal (I25, I32).
end note
@enduml
```

## Scenario 3 - RECUPERACION CON PIN DESCONOCIDO

```plantuml
@startuml
title SSD - UC07 Recuperar el contexto de trabajo - S3 RECUPERACION CON PIN DESCONOCIDO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: recoverContext(sessionId)
System -> System: readSessionBinding(sessionId)
System --> Dev: unknownSessionBinding(sessionId)

note over System
Un pin de sesion a un dominio no registrado falla sin fallback y no se lee
memoria de otro dominio (I25, I32).
end note
@enduml
```

## Scenario 4 - RECUPERACION CON INDICE DE JOURNAL AUSENTE

```plantuml
@startuml
title SSD - UC07 Recuperar el contexto de trabajo - S4 RECUPERACION CON INDICE DE JOURNAL AUSENTE

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: recoverContext(domain)
System -> System: resolveActiveDomain(domain)
System -> System: readDomainState(domain)
System -> System: rebuildJournalIndex(iteration)
System -> System: readLatestJournalEntries(iteration, 2)
System --> Dev: workContext(domain, phase, iteration, activeStep, pendingSteps, approvedSteps, lastApprovals, lastEntries)

note over System
Si falta journal/{iteration}/index.json, se reconstruye o se lee el directorio
del journal; el ArtifactIndex ausente no bloquea y se regenera solo si un
paso lo necesita (I35).
end note
@enduml
```

## Traceability

- S1 RECUPERACION DEL CONTEXTO: pasos del brief de UC07 (leer router, identificar dominio activo, tomar estado y ultimas entradas del journal, devolver donde se quedo y que toca ahora).
- S2 RECUPERACION CON DOMINIO AMBIGUO: extension cuando hay varios dominios activos sin seleccion; no se elige dominio ni se lee memoria.
- S3 RECUPERACION CON PIN DESCONOCIDO: extension cuando el pin de sesion apunta a un dominio no registrado; falla sin fallback.
- S4 RECUPERACION CON INDICE DE JOURNAL AUSENTE: extension cuando falta el indice del journal; se reconstruye o se lee el directorio y la recuperacion continua.
- Notes:
  - `recoverContext(domain)`, `recoverContext()` y `recoverContext(sessionId)` son nombres estables para los Operation Contracts del paso 4.
  - `resolveActiveDomain`, `readDomainState`, `readLatestJournalEntries`, `readSessionBinding` y `rebuildJournalIndex` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I9, I13, I14, I25, I26, I30, I32, I33, I34, I35.
