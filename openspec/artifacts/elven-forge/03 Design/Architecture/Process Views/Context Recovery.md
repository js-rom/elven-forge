# Context Recovery Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E3 Architecture Delta](../Deltas/E3%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC07 Recuperar el contexto de trabajo (S1 recuperacion, S2 dominio ambiguo, S3 pin desconocido y S4 indice de journal ausente). Es significativo porque la recuperacion decide si el trabajo sobrevive a una compactacion o nueva sesion sin mutar la memoria del dominio (Drv-14; I32-I35).

## Diagram

```plantuml
@startuml
title Process View - Context Recovery (UC07)
actor "Desarrollador (navigator)" as Dev
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "paths : DomainPaths\n(execution.paths)" as DP
participant "pin : SessionPin\n(execution.paths)" as SP
participant "state : StateDocument\n(storage.conventions)" as ST
participant "jindex : JournalIndex\n(storage.conventions)" as JI
participant "index : ArtifactIndex\n(execution.indexing)" as AI
alt recuperacion con dominio explicito
  Dev -> PD : recoverContext(domain)
  PD -> DP : resolveActiveDomain(domain)
  DP --> PD : domainDir
  PD -> ST : currentStep()
  ST --> PD : currentStep
  PD -> ST : pendingSteps()
  ST --> PD : pendingSteps
  PD -> ST : approvedSteps()
  ST --> PD : approvedSteps
  PD -> ST : approvals()
  ST --> PD : lastApprovals
  alt indice del journal ausente
    PD -> JI : rebuild()
    JI --> PD : done
  end
  PD -> JI : entries()
  JI --> PD : lastEntries
  PD --> Dev : workContext(domain, phase, iteration, activeStep, pendingSteps, approvedSteps, lastApprovals, lastEntries)
else dominio activo ambiguo sin seleccion
  Dev -> PD : recoverContext()
  PD -> DP : resolveActiveDomain()
  DP --> PD : activeDomainRequired(registeredDomains)
  PD --> Dev : activeDomainRequired(registeredDomains)
else pin de sesion desconocido
  Dev -> PD : recoverContext(sessionId)
  PD -> DP : resolveActiveDomain(sessionId)
  DP -> SP : current()
  SP --> DP : binding
  DP --> PD : unknownSessionBinding(sessionId)
  PD --> Dev : unknownSessionBinding(sessionId)
end
note over PD
  Recuperacion read-only: no modifica estado, aprobaciones, artefactos ni journal (I32-I35).
  El dominio se resuelve antes de leer memoria; ArtifactIndex es opcional.
end note
note over AI
  Indice derivado opcional; no se exige para recuperar (I35).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver.recoverContext` coordina la recuperacion; `DomainPaths` resuelve el dominio activo con `SessionPin`; `StateDocument` aporta la memoria de trabajo; `JournalIndex` reconstruye o lee las entradas; `ArtifactIndex` es opcional y no se modifica.
- Reglas de negocio: la recuperacion resuelve el dominio antes de leer memoria y falla sin leer otro dominio si hay ambiguedad o pin desconocido (I25, I32); no muta estado, aprobaciones, artefactos ni journal (I33); devuelve paso activo, pendientes/aprobados, ultimas aprobaciones y dos ultimas entradas (I30, I34); la ausencia de indice derivado no bloquea (I14, I35).
- Decisiones: D08, D13, D17 (AD-005, AD-009, AD-011, AD-015, VP-006); EP-009 difiere el helper ejecutable.
