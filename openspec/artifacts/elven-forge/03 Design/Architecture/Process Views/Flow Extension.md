# Flow Extension Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E4 Architecture Delta](../Deltas/E4%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC12 Extender el flujo (S1 alta de paso con contrato, S2 alta de skill o rubrica, S3 mapa y manifiesto desalineados y S4 contrato de paso incompleto). Es significativo porque la extension declarativa mantiene alineados `FlowMap`, `FlowManifest`, gates, contratos y Schema sin cambios de codigo ni estado parcial (Drv-16; I36, I37).

## Diagram

```plantuml
@startuml
title Process View - Flow Extension (UC12)
actor "Contribuidor" as Con
participant "driver : PhaseDriver\n(orchestration.phases)" as PD
participant "manifest : FlowManifest\n(method.flows)" as FM
participant "schema : SchemaCatalog\n(storage.schema)" as SC
participant "parity : ParityChecker\n(execution.parity)" as PC
Con -> PD : extendFlow(phase, extension)
alt mapa y manifiesto desalineados
  PD -> FM : compareMapAndManifest(phase)
  FM --> PD : findings
  PD --> Con : flowParityMismatch(findings)
else extension validada
  PD -> FM : validateExtension(phase, extension)
  FM --> PD : extensionValid
  alt contrato de paso incompleto
    PD -> SC : templateFor(artifact)
    SC --> PD : template
    PD -> PD : validateStepContract(step, contract)
    PD --> Con : invalidStepContract(step, findings)
  else alta de paso con contrato
    PD -> SC : templateFor(artifact)
    SC --> PD : template
    PD -> PD : validateStepContract(step, contract)
    PD -> PC : checkFlowParity(phase)
    PC --> PD : parityStatus
    PD --> Con : flowExtended(phase, parityStatus)
  else alta de skill o rubrica
    PD -> PD : validateSkillOrRubric(extension)
    PD -> PC : checkFlowParity(phase)
    PC --> PD : parityStatus
    PD --> Con : flowExtended(phase, parityStatus)
  end
end
note over PD
  Una extension invalida o desalineada se rechaza sin crear Step ni modificar
  FlowMap, FlowManifest, gates, artefactos, aprobaciones o journal (I36, I37, AD-017).
end note
@enduml
```

## Notes

- Participantes y mensajes: `PhaseDriver.extendFlow` coordina la extension; `FlowManifest` valida la extension contra el manifiesto y compara mapa/manifiesto; `SchemaCatalog` aporta la plantilla/artifact ids producidos; `ParityChecker.checkFlowParity` confirma la paridad del flujo; `validateStepContract` y `validateSkillOrRubric` son comprobaciones propias del driver.
- Reglas de negocio: la extension declara contrato, `FlowMap` y `FlowManifest`/gates con los mismos step ids y gates; el contrato debe tener las secciones obligatorias y artifact ids existentes en el Schema activo (I6, I19, I22, I36, I37); un rechazo no crea el Step ni modifica flujos, artefactos, aprobaciones ni journal; una extension valida devuelve `flowExtended(phase, parityStatus)` con paridad verde.
- Decisiones: D06, D19 (AD-008, AD-017); EP-010 difiere el scaffolding de extensiones.
