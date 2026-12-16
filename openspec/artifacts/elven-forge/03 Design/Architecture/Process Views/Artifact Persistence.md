# Artifact Persistence Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E1 Architecture Delta](../Deltas/E1%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC11 Persistir los artefactos aprobados (escenarios S1-S4). Es significativo porque la persistencia sin perdida y la resolucion determinista de rutas son drivers criticos (Drv-02, Drv-03) y porque aqui se observaron los defectos de `artifacts_root` y de lotes incompletos.

## Diagram

```plantuml
@startuml
title Process View - Artifact Persistence (UC11)
actor "Navigator / Agent" as U
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "paths : DomainPaths\n(execution.paths)" as DP
participant "schema : SchemaCatalog\n(storage.schema)" as SC
participant "artifact : ArtifactRecord\n(storage.conventions)" as AR
participant "journal : JournalRecord\n(storage.conventions)" as JR
participant "jindex : JournalIndex\n(storage.conventions)" as JI
participant "state : StateDocument\n(storage.conventions)" as ST
participant "index : ArtifactIndex\n(execution.indexing)" as AI

U -> PD : persistStep(step, artifacts)
PD -> DP : resolveDomain(domain)
DP --> PD : domainDir
PD -> DP : artifactsRoot(domainDir)
DP --> PD : root
loop por cada artifact aprobado
  PD -> DP : resolveArtifactPath(domainDir, path)
  DP -> SC : pathTemplate(artifact)
  SC --> DP : template
  DP --> PD : resolvedPath
  PD -> AR : write file and markPersisted()
  AR --> PD : done
end
PD -> JR : create(step, evidence)
JR --> PD : record
PD -> JI : rebuild()
JI --> PD : done
PD -> ST : save()
ST --> PD : saved
PD -> AI : verifyBatch(step, state)
AI --> PD : pendingArtifacts
PD --> U : persistenceResult(writtenPaths, batchComplete)
note over PD
  Dominio no resuelto (S2): rechazo sin escrituras (I9).
  Placeholder sin valor (S3): unresolvableArtifact y explicitFile (I11).
  Lote incompleto (S4): fallo queda approved y solo se reintentan pendientes (I12).
end note
@enduml
```

## Notes

- Participantes y mensajes: clases de `03 Design/Logical View/` (`elvenforge.orchestration.phases`, `elvenforge.execution.paths`, `elvenforge.execution.indexing`, `elvenforge.storage.conventions`, `elvenforge.storage.schema`, `elvenforge.method.contracts`); los DSD de UC11 S1-S4 en `Logical View/` son la fuente.
- Reglas de negocio: un dominio no resuelto se rechaza con `domainRejected` sin escribir (I9); una ruta irresoluble nunca se inventa y exige `explicitFile` (I11); cada artifact pasa a `persisted` solo si su fichero existe y un lote incompleto se reporta con `pendingArtifacts` (I12).
- Memoria y evidencia: la nota de journal es append-only (I13, I14); un artefacto persistido tiene un unico master path por iteracion (I16).
- Decisiones: D01, D03, D05, D07, D08 (ver [Design Decisions](../Design%20Decisions.md)).
