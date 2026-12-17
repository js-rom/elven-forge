# CLI Porting Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E5 Architecture Delta](../Deltas/E5%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC13 Portar el flujo a otro CLI (S1 portar el flujo con adaptador completo, S2 superficie del CLI incompleta y S3 contrato divergente respecto al adaptador de referencia). Es significativo porque el metodo debe dejar de depender de un CLI concreto sin cambiar los contratos de paso por herramienta (Drv-20; I23, I24, I44).

## Diagram

```plantuml
@startuml
title Process View - CLI Porting (UC13)
actor "Contribuidor" as Con
participant "surface : AdapterSurface\n(adapters)" as AS
Con -> AS : portFlow(cli, surface)
AS -> AS : describeCliSurface(cli, surface)
alt superficie del CLI incompleta
  AS --> Con : adapterSurfaceIncomplete(cli, findings)
else superficie completa
  AS -> AS : mapSurfaceToAdapter(cli, surface)
  AS -> AS : verifyAdapterContracts(adapter)
  alt contrato divergente respecto al adaptador de referencia
    AS --> Con : contractDivergence(adapter, findings)
  else contrato conforme
    AS --> Con : flowPorted(cli, adapter, contractStatus)
  end
end
note over AS
  AdapterSurface mapea comandos, skills y subagentes y compara contratos contra
  el adaptador de referencia; no cambia step contracts por CLI (I23, I24, I44, AD-021).
end note
@enduml
```

## Notes

- Participantes y mensajes: `AdapterSurface` coordina `portFlow`, `describeCliSurface`, `mapSurfaceToAdapter` y `verifyAdapterContracts`; compara contra `ContractDocument`, `FlowManifest` y `FlowMap` del adaptador de referencia.
- Reglas de negocio: cada `Adapter` expone comandos, skills y subagentes sin cambiar contratos de paso (I23, I24); `PortabilityCheck` solo pasa cuando cada `Step` ejecuta el mismo `Contract` que el adaptador de referencia (I44); superficie incompleta o contrato divergente se rechazan sin registrar el adaptador ni modificar artefactos.
- Decisiones: D10, D23 (AD-007, AD-021); EP-011 difiere descriptor CLI y checker de conformidad.
