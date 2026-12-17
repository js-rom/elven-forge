# Version Publication Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E5 Architecture Delta](../Deltas/E5%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC16 Publicar una version del framework (S1 publicacion de una revision, S2 paridad no verde, S3 iteracion abierta o sin historial y S4 etiqueta ya existente). Es significativo porque publicar declara una revision coherente y reproducible para proyectos consumidores, no una copia de ficheros (Drv-21; I45, I46).

## Diagram

```plantuml
@startuml
title Process View - Version Publication (UC16)
actor "Mantenedor" as Maint
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "parity : ParityChecker\n(execution.parity)" as PC
participant "ledger : LedgerDocument\n(storage.conventions)" as LG
Maint -> PD : publishVersion(tag)
PD -> PC : checkParity()
alt paridad no verde
  PC --> PD : parityFailed(errors)
  PD --> Maint : publicationBlockedByParity(errors)
else paridad verde
  PD -> LG : recordFor(iteration)
  LG --> PD : iterationRecord
  PD -> PD : verifyIterationClosed(iteration)
  alt iteracion abierta o sin historial
    PD --> Maint : publicationBlockedByIteration(iteration, findings)
  else iteracion cerrada con historial
    PD -> PD : tagRevision(tag, revision)
    alt etiqueta ya existente
      PD --> Maint : publicationTagExists(tag)
    else etiqueta nueva
      PD --> Maint : versionPublished(tag, revision)
    end
  end
end
note over PD
  La publicacion exige paridad verde, iteracion cerrada en Ledger con historial
  y tag inmutable; rechazos no crean ni reescriben tags ni artefactos (I8, I39,
  I45, I46, VP-008, AD-022).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver` coordina `publishVersion`, `verifyIterationClosed` y `tagRevision`; `ParityChecker` aporta `checkParity`; `LedgerDocument` aporta `recordFor(iteration)` como evidencia de cierre; `Publication` se registra sobre `MethodRevision`/`Installation`.
- Reglas de negocio: la paridad debe estar verde (I39) y la iteracion cerrada en el ledger con historial (I8, I45); la etiqueta identifica una unica `MethodRevision` reproducible y no se reescribe (I46); los rechazos no crean ni reescriben tags ni modifican artefactos, iteraciones o ledger.
- Decisiones: D20, D24 (AD-018, AD-022); VP-008 registra la variabilidad de tag/evidencia y EP-010 difiere automatizacion y gobernanza de release.
