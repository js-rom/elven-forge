# Process Status Query Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E6 Architecture Delta](../Deltas/E6%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC17 Consultar el estado del proceso (S1 consulta del dominio activo, S2 varios dominios activos y S3 dominio activo ambiguo). Es significativo porque permite decidir sin interrumpir el trabajo mediante una vista read-only derivada del estado, los pasos y artefactos, distinguiendo el dominio activo de los demas sin cambiar la seleccion (Drv-22; I25, I30, I47).

## Diagram

```plantuml
@startuml
title Process View - Process Status Query (UC17)
actor "Responsable tecnico" as RT
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "paths : DomainPaths\n(execution.paths)" as DP
participant "state : StateDocument\n(storage.conventions)" as ST
RT -> PD : inspectProcessStatus()
PD -> PD : readProcessState(domain)
alt dominio activo resuelto
  PD -> ST : currentStep()
  ST --> PD : currentStep
  PD -> ST : pendingSteps()
  ST --> PD : pendingSteps
  PD -> ST : approvedSteps()
  ST --> PD : approvedSteps
  PD -> DP : listDomains()
  DP --> PD : registeredDomains
  PD -> PD : listOtherDomains(activeDomain)
  PD --> RT : processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)
else dominio activo ambiguo
  PD -> PD : listActiveDomains()
  PD -> DP : listDomains()
  DP --> PD : registeredDomains
  PD --> RT : activeDomainRequired(registeredDomains)
end
note over PD
  Consulta read-only: no modifica estado, aprobaciones, artefactos ni journal
  y no cambia la seleccion de dominio (I47, AD-023).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` coordina `inspectProcessStatus`, `readProcessState`, `listOtherDomains` y `listActiveDomains`; `DomainPaths` aporta `listDomains`; `StateDocument` aporta `currentStep`, `pendingSteps` y `approvedSteps`.
- Reglas de negocio: la consulta deriva el estado del dominio activo sin persistir copia ni mutar memoria (I47); con varios dominios distingue el activo y lista los demas sin leer estado ajeno (I25, I32); sin dominio resuelto devuelve `activeDomainRequired(registeredDomains)` (I25).
- Decisiones: D25 (AD-023; VP-009, EP-012).
