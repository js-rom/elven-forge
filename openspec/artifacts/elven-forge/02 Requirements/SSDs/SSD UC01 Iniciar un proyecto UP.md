# System Sequence Diagram - UC01 Iniciar un proyecto UP

[Use Case](../use-cases/UC01%20Iniciar%20un%20proyecto%20UP.md)

## Scenario 1 - INICIO DE PROYECTO

```plantuml
@startuml
title SSD - UC01 Iniciar un proyecto UP - S1 INICIO DE PROYECTO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: startProject(idea, context)
System -> System: detectStack(repository)
System -> System: copyMethodSeed(stack)
System -> System: registerDomain(router, domain)
System -> System: initializeDomainState(domain, iteration)
System -> System: resolveFirstStep(state)
System --> Dev: projectInitialized(domain, stack, currentStep)

note over System
El seed del metodo y el estado inicial se crean antes de ofrecer el primer paso (I29).
El dominio queda registrado en el router con su config_path (I26).
end note
@enduml
```

## Scenario 2 - DOMINIO YA REGISTRADO

```plantuml
@startuml
title SSD - UC01 Iniciar un proyecto UP - S2 DOMINIO YA REGISTRADO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: startProject(idea, context)
System -> System: detectStack(repository)
System -> System: checkDomainEntry(router, domain)
System --> Dev: domainAlreadyRegistered(domain)

note over System
El router admite una sola entrada por dominio; no se sobrescribe el seed
ni el estado de un dominio ya registrado (I26).
end note
@enduml
```

## Scenario 3 - STACK NO DETECTADO

```plantuml
@startuml
title SSD - UC01 Iniciar un proyecto UP - S3 STACK NO DETECTADO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: startProject(idea, context)
System -> System: detectStack(repository)
System --> Dev: stackUndetected(repository)

note over System
Sin stack identificable no se copia el seed ni se registra el dominio;
el proyecto no arranca hasta disponer de esa informacion.
end note
@enduml
```

## Traceability

- S1 INICIO DE PROYECTO: pasos del brief de UC01 (indicar idea y contexto, detectar stack, copiar seed, registrar dominio, dejar estado inicializado y primer paso a la vista).
- S2 DOMINIO YA REGISTRADO: extension del alta cuando el dominio ya tiene entrada en el router.
- S3 STACK NO DETECTADO: extension de la deteccion cuando el repositorio no permite identificar el stack.
- Notes:
  - `startProject` es el nombre estable para el Operation Contract del paso 4.
  - `detectStack`, `copyMethodSeed`, `registerDomain`, `initializeDomainState`, `resolveFirstStep` y `checkDomainEntry` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I9, I15, I26, I27, I29.
