# Artifact Validation Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E1 Architecture Delta](../Deltas/E1%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC10 Validar un artefacto (S1-S2). Es significativo porque la validacion declarativa, la separacion de errores y avisos y la localizacion del artefacto desde el estado protegen la calidad del metodo (Drv-02, Drv-07, Drv-09).

## Diagram

```plantuml
@startuml
title Process View - Artifact Validation (UC10)
actor "Agente (driver)" as A
participant "engine : CheckEngine\n(execution.validation)" as CE
participant "manifest : FlowManifest\n(method.flows)" as FM
participant "paths : DomainPaths\n(execution.paths)" as DP
participant "schema : SchemaCatalog\n(storage.schema)" as SC

A -> CE : validateArtifact(step, artifact)
CE -> DP : locateArtifact(step, artifact)
DP -> SC : pathTemplate(artifact)
SC --> DP : template
DP --> CE : artifactPath
CE -> FM : declaredChecks(step, artifact)
FM --> CE : CheckSpec list
CE -> CE : applyChecks(artifact, checks)
CE --> A : validationResult(errors, warnings)
note over CE
  Ningun Check declarado se salta en silencio (I19).
  Un check incumplido es error, nunca warning (I18).
  La operacion no modifica state, Step ni Iteration.
end note
@enduml
```

## Notes

- Participantes y mensajes: `CheckEngine` localiza el artefacto con `DomainPaths` y `SchemaCatalog`, evalua los `CheckSpec` declarados en `FlowManifest` y devuelve `validationResult(errors, warnings)`; el artefacto no se localiza por ruta hardcodeada.
- Reglas de negocio: errores y avisos se separan; un check declarado incumplido produce error (I18); todo check declarado se evalua (I19); las rubricas son advisory salvo indicacion explicita (I20, I24).
- Sin mutacion: validar no cambia el `Artifact`, el `Step` ni la `Iteration`; la repeticion sobre el artefacto corregido vuelve a evaluar los mismos checks.
- Decisiones: D03, D06, D11 (ver [Design Decisions](../Design%20Decisions.md)).
