# Project Bootstrap Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E2 Architecture Delta](../Deltas/E2%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC01 Iniciar un proyecto UP (S1-S3). Es significativo porque la primera ejecucion registra el dominio, copia el seed e inicializa el estado antes de ofrecer el primer paso, sin dejar proyectos a medias (Drv-12, F-05, R-06).

## Diagram

```plantuml
@startuml
title Process View - Project Bootstrap (UC01)
actor "Desarrollador" as Dev
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "paths : DomainPaths\n(execution.paths)" as DP
participant "schema : SchemaCatalog\n(storage.schema)" as SC
participant "state : StateDocument\n(storage.conventions)" as ST
participant "journal : JournalRecord\n(storage.conventions)" as JR

Dev -> PD : startProject(idea, context)
PD -> DP : checkDomainEntry(router, domain)
alt dominio ya registrado
  DP --> PD : domainAlreadyRegistered(domain)
  PD --> Dev : domainAlreadyRegistered(domain)
else dominio nuevo
  PD -> DP : detectStack(repository)
  alt stack no detectado
    DP --> PD : stackUndetected(repository)
    PD --> Dev : stackUndetected(repository)
  else stack detectado
    PD -> SC : seedFor(stack)
    SC --> PD : seed
    PD -> DP : registerDomain(domain, configPath)
    DP --> PD : domainRegistered
    PD -> ST : startIteration(phase)
    ST --> PD : iterationId
    PD -> JR : create(step, evidence)
    PD --> Dev : projectInitialized(domain, stack, currentStep)
  end
end
note over PD
  Dominio unico en el router y estado inicial antes del primer paso (I26, I27, I29).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` coordina el bootstrap; `DomainPaths` comprueba la entrada del dominio, detecta el stack y registra el dominio; `SchemaCatalog` aporta el seed; `StateDocument` y `JournalRecord` conservan el estado inicial y la evidencia.
- Reglas de negocio: el router admite una entrada por dominio registrado (I26); el dominio declara schema activo (I27); el dominio y su estado inicial existen antes de ofrecer el primer paso (I29); duplicado o stack no detectado rechazan sin escrituras parciales.
- Decisiones: D01, D13, D15 (AD-001, AD-011, AD-013).
