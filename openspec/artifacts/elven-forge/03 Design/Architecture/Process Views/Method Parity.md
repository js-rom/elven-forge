# Method Parity Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E4 Architecture Delta](../Deltas/E4%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC14 Verificar la paridad del metodo (S1 paridad verde, S2 paridad fallida por ausencia o contenido y S3 paridad con avisos de formato). Es significativo porque la paridad read-only demuestra que la copia host y la semilla del submodulo son la misma hasta formato y que el flujo declarado esta alineado (Drv-17; I38, I39).

## Diagram

```plantuml
@startuml
title Process View - Method Parity (UC14)
actor "Contribuidor" as Con
participant "parity : ParityChecker\n(execution.parity)" as PC
participant "paths : DomainPaths\n(execution.paths)" as DP
Con -> PC : checkParity()
PC -> DP : seedMirrorPath(schema)
DP --> PC : seedPath
PC -> PC : compareSchemaMirror()
PC -> PC : compareFlowParity()
alt coincidencia hasta EOL/BOM
  PC --> Con : parityResult(ok=true, errors=[], warnings=[])
else fichero ausente o contenido distinto
  PC --> Con : parityFailed(errors)
else solo diferencias EOL/BOM
  PC --> Con : parityPassedWithWarnings(warnings)
end
note over PC
  ParityChecker lee host, seed, FlowMap, FlowManifest, contratos y Schema;
  no escribe artefactos, estado ni aprobaciones (I21, I38, I39, AD-018, VP-007).
end note
@enduml
```

## Notes

- Participantes y mensajes: `ParityChecker.checkParity` coordina la comprobacion; `DomainPaths.seedMirrorPath` resuelve la ruta de la semilla espejo; `compareSchemaMirror` y `compareFlowParity` son comparaciones read-only internas del checker.
- Reglas de negocio: la copia host y la semilla espejo deben ser identicas salvo EOL/BOM (I21); `FlowMap`, `FlowManifest`, contratos, gates y artifact ids deben estar alineados (I22, I36); los hallazgos se reportan por ruta y tipo y separan errores de ausencia/contenido de avisos de formato (I38, I39, VP-007); sin paridad verde el cambio de metodo no se da por terminado; la comprobacion no escribe nada.
- Decisiones: D12, D20 (AD-006, AD-018, VP-007).
