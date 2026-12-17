# System Sequence Diagram - UC14 Verificar la paridad del método

[Use Case](../use-cases/UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md)

## Scenario 1 - PARIDAD VERDE

```plantuml
@startuml
title SSD - UC14 Verificar la paridad del metodo - S1 PARIDAD VERDE

actor "Contribuidor" as Con
participant "System" as System

Con -> System: checkParity()
System -> System: compareSchemaMirror()
System -> System: compareFlowParity()
System --> Con: parityResult(ok=true, errors=[], warnings=[])

note over System
Copia host y seed del Schema identicas salvo EOL/BOM; FlowMap, FlowManifest,
contratos y gates alineados (I21, I22, I36, I38, I39).
end note
@enduml
```

## Scenario 2 - PARIDAD FALLIDA POR AUSENCIA O CONTENIDO

```plantuml
@startuml
title SSD - UC14 Verificar la paridad del metodo - S2 PARIDAD FALLIDA POR AUSENCIA O CONTENIDO

actor "Contribuidor" as Con
participant "System" as System

Con -> System: checkParity()
System -> System: compareSchemaMirror()
System -> System: compareFlowParity()
System --> Con: parityFailed(errors)

note over System
Fichero ausente o contenido distinto en schema/mirror o flujo: hallazgos por
ruta y tipo; sin paridad verde el cambio no se da por terminado (I38, I39).
end note
@enduml
```

## Scenario 3 - PARIDAD CON AVISOS DE FORMATO

```plantuml
@startuml
title SSD - UC14 Verificar la paridad del metodo - S3 PARIDAD CON AVISOS DE FORMATO

actor "Contribuidor" as Con
participant "System" as System

Con -> System: checkParity()
System -> System: compareSchemaMirror()
System -> System: compareFlowParity()
System --> Con: parityPassedWithWarnings(warnings)

note over System
Solo difieren fin de linea o BOM: son avisos de formato y no bloquean la
paridad (I21, I38).
end note
@enduml
```

## Traceability

- S1 PARIDAD VERDE: brief de UC14 (comparar copia del proyecto con la del submodulo y confirmar paridad).
- S2 PARIDAD FALLIDA POR AUSENCIA O CONTENIDO: extension cuando faltan ficheros o el contenido difiere en schema/mirror o flujo.
- S3 PARIDAD CON AVISOS DE FORMATO: extension cuando solo hay diferencias de EOL/BOM; se reportan como avisos.
- Notes:
  - `checkParity()` es el nombre estable para Operation Contracts del paso 4.
  - `compareSchemaMirror` y `compareFlowParity` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I15, I21, I22, I36, I38, I39.
