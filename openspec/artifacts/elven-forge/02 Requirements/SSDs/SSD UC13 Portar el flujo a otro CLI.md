# System Sequence Diagram - UC13 Portar el flujo a otro CLI

[Use Case](../use-cases/UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md)

## Scenario 1 - PORTAR EL FLUJO CON ADAPTADOR COMPLETO

```plantuml
@startuml
title SSD - UC13 Portar el flujo a otro CLI - S1 PORTAR EL FLUJO CON ADAPTADOR COMPLETO

actor "Contribuidor" as Con
participant "System" as System

Con -> System: portFlow(cli, surface)
System -> System: describeCliSurface(cli, surface)
System -> System: mapSurfaceToAdapter(cli, surface)
System -> System: verifyAdapterContracts(adapter)
System --> Con: flowPorted(cli, adapter, contractStatus)

note over System
El Adapter expone comandos, skills y subagentes del CLI; la comprobacion
confirma que cada Step se ejecuta con el mismo Contract que en el adaptador
de referencia (I23, I24, I44).
end note
@enduml
```

## Scenario 2 - SUPERFICIE DEL CLI INCOMPLETA

```plantuml
@startuml
title SSD - UC13 Portar el flujo a otro CLI - S2 SUPERFICIE DEL CLI INCOMPLETA

actor "Contribuidor" as Con
participant "System" as System

Con -> System: portFlow(cli, surface)
System -> System: describeCliSurface(cli, surface)
System --> Con: adapterSurfaceIncomplete(cli, findings)

note over System
Falta algun comando, skill o subagente declarado por el CLI: no se registra
el Adapter ni se modifica ningun Step contract (I24, I44).
end note
@enduml
```

## Scenario 3 - CONTRATO DIVERGENTE RESPECTO AL ADAPTADOR DE REFERENCIA

```plantuml
@startuml
title SSD - UC13 Portar el flujo a otro CLI - S3 CONTRATO DIVERGENTE RESPECTO AL ADAPTADOR DE REFERENCIA

actor "Contribuidor" as Con
participant "System" as System

Con -> System: portFlow(cli, surface)
System -> System: mapSurfaceToAdapter(cli, surface)
System -> System: verifyAdapterContracts(adapter)
System --> Con: contractDivergence(adapter, findings)

note over System
Algun Step no se ejecuta con el mismo Contract que en el adaptador de
referencia: se reporta la divergencia y no se cambian contratos de paso
por CLI (I23, I44).
end note
@enduml
```

## Traceability

- S1 PORTAR EL FLUJO CON ADAPTADOR COMPLETO: brief de UC13 (describir que ofrece el CLI, mapearlo a un adaptador y comprobar que los pasos se ejecutan con el mismo contrato que en el adaptador de referencia).
- S2 SUPERFICIE DEL CLI INCOMPLETA: extension cuando la descripcion del CLI no cubre comandos, skills o subagentes necesarios.
- S3 CONTRATO DIVERGENTE RESPECTO AL ADAPTADOR DE REFERENCIA: extension cuando el adaptador destino no reproduce el contrato de pasos del adaptador de referencia.
- Notes:
  - `portFlow(cli, surface)` es el nombre estable para Operation Contracts del paso 4.
  - `describeCliSurface`, `mapSurfaceToAdapter` y `verifyAdapterContracts` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I23, I24, I44.
