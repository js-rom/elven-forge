# System Sequence Diagram - UC12 Extender el flujo

[Use Case](../use-cases/UC12%20Extender%20el%20flujo.md)

## Scenario 1 - ALTA DE PASO CON CONTRATO

```plantuml
@startuml
title SSD - UC12 Extender el flujo - S1 ALTA DE PASO CON CONTRATO

actor "Contribuidor" as Con
participant "System" as System

Con -> System: extendFlow(phase, extension)
System -> System: validateFlowExtension(phase, extension)
System -> System: validateStepContract(step, contract)
System -> System: checkFlowParity(phase)
System --> Con: flowExtended(phase, parityStatus)

note over System
La extension declara el Step y su contrato en FlowMap y FlowManifest/Gates;
los step ids y artifact ids coinciden con el Schema activo (I22, I36, I37).
end note
@enduml
```

## Scenario 2 - ALTA DE SKILL O RUBRICA

```plantuml
@startuml
title SSD - UC12 Extender el flujo - S2 ALTA DE SKILL O RUBRICA

actor "Contribuidor" as Con
participant "System" as System

Con -> System: extendFlow(phase, extension)
System -> System: validateFlowExtension(phase, extension)
System -> System: validateSkillOrRubric(extension)
System -> System: checkFlowParity(phase)
System --> Con: flowExtended(phase, parityStatus)

note over System
Una Skill o Rubrica nueva declara su identidad y se alinea con el Schema y el
flujo; el metodo sigue siendo coherente y ejecutable (I20, I24, I36).
end note
@enduml
```

## Scenario 3 - MAPA Y MANIFIESTO DESALINEADOS

```plantuml
@startuml
title SSD - UC12 Extender el flujo - S3 MAPA Y MANIFIESTO DESALINEADOS

actor "Contribuidor" as Con
participant "System" as System

Con -> System: extendFlow(phase, extension)
System -> System: validateFlowExtension(phase, extension)
System -> System: compareFlowMapAndManifest(phase)
System --> Con: flowParityMismatch(findings)

note over System
Los step ids o gates del FlowMap y del FlowManifest no coinciden: la extension
se rechaza y el flujo no queda ejecutable a medias (I36).
end note
@enduml
```

## Scenario 4 - CONTRATO DE PASO INCOMPLETO

```plantuml
@startuml
title SSD - UC12 Extender el flujo - S4 CONTRATO DE PASO INCOMPLETO

actor "Contribuidor" as Con
participant "System" as System

Con -> System: extendFlow(phase, extension)
System -> System: validateFlowExtension(phase, extension)
System -> System: validateStepContract(step, contract)
System --> Con: invalidStepContract(step, findings)

note over System
Falta una seccion obligatoria del contrato o un artifact id producido no existe
en el Schema activo: no se persiste la extension (I37).
end note
@enduml
```

## Traceability

- S1 ALTA DE PASO CON CONTRATO: brief de UC12 (anadir un paso con su contrato, ajustar manifiesto y gates, comprobar identificadores).
- S2 ALTA DE SKILL O RUBRICA: brief de UC12 (anadir una skill o una rubrica al metodo).
- S3 MAPA Y MANIFIESTO DESALINEADOS: extension cuando el mapa legible y el manifiesto de maquina no declaran los mismos step ids o gates.
- S4 CONTRATO DE PASO INCOMPLETO: extension cuando el contrato no tiene las secciones obligatorias o produce un artifact id ausente del Schema.
- Notes:
  - `extendFlow(phase, extension)` es el nombre estable para Operation Contracts del paso 4.
  - `validateFlowExtension`, `validateStepContract`, `validateSkillOrRubric`, `checkFlowParity` y `compareFlowMapAndManifest` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I6, I19, I20, I22, I24, I36, I37.
