# System Sequence Diagram - UC06 Aprobar un paso del flujo

[Use Case](../use-cases/UC06%20Aprobar%20un%20paso%20del%20flujo.md)

## Scenario 1 â€” APROBACIÃ“N VÃLIDA

```plantuml
@startuml
title SSD - UC06 Aprobar un paso del flujo - S1 APROBACION VALIDA

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: approveStep(token)
System -> System: normalizeToken(token)
System -> System: checkOrder(token, state)
System -> System: recordApproval(phase, step, token, date, hashes)
System -> System: advanceStep(step)
System --> Dev: approvalResult(state, nextStep)

note over System
El token se normaliza a OK <STEP>[.<SUBGATE>] sin renombrar lo escrito.
Aprobar no persiste artefactos; el paso pasa a approved.
end note
@enduml
```

## Scenario 2 â€” TOKEN INVÃLIDO

```plantuml
@startuml
title SSD - UC06 Aprobar un paso del flujo - S2 TOKEN INVALIDO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: approveStep(token)
System -> System: normalizeToken(token)
System --> Dev: invalidToken(expectedToken)

note over System
No hay gate declarado para ese token en la fase; el paso sigue pendiente.
end note
@enduml
```

## Scenario 3 â€” TOKEN FUERA DE ORDEN

```plantuml
@startuml
title SSD - UC06 Aprobar un paso del flujo - S3 TOKEN FUERA DE ORDEN

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: approveStep(token)
System -> System: normalizeToken(token)
System -> System: checkOrder(token, state)
System --> Dev: outOfOrder(expectedStep)

note over System
El token pertenece a un paso posterior al actual; no se registra nada.
end note
@enduml
```

## Scenario 4 â€” PASO YA APROBADO

```plantuml
@startuml
title SSD - UC06 Aprobar un paso del flujo - S4 PASO YA APROBADO

actor "Desarrollador (navigator)" as Dev
participant "System" as System

Dev -> System: approveStep(token)
System -> System: normalizeToken(token)
System -> System: checkOrder(token, state)
System --> Dev: alreadyApproved(step)

note over System
No se duplica la entrada de aprobacion para el mismo paso y fase.
end note
@enduml
```

## Traceability

- S1 APROBACION VALIDA: pasos 4-9 del Main Success Scenario de UC06; los pasos 1-3 (revision y refinado entre Agente y Desarrollador) son conversacion fuera del sistema y anteceden a la operacion.
- S2 TOKEN INVALIDO: extension step 4a (el token no corresponde a ningun gate de la fase).
- S3 TOKEN FUERA DE ORDEN: extension step 4b (el token pertenece a un paso posterior).
- S4 PASO YA APROBADO: extension step 6a (el paso ya estaba aprobado).
- Notes:
  - `approveStep`, `normalizeToken`, `checkOrder`, `recordApproval` y `advanceStep` son los nombres estables para Operation Contracts y DSD (I1, I2, I3, I4, I5).
  - `approvalResult`, `invalidToken`, `outOfOrder` y `alreadyApproved` son las respuestas del sistema.
  - Invariantes relevantes: I1, I2, I3, I4, I5, I13.
