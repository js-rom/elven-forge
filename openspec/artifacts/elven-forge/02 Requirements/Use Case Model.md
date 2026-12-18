# Use Case Model

## Coverage and Format

- **Elaboration coverage:** 18/18 use cases `full` (see [Requirements Ranking](../08%20Project%20Management/Requirements%20Ranking.md)). Coverage is implementation/elaboration coverage and is unchanged by E9.
- **Documentary format:** 18/18 use cases are fully dressed after E9. UC06 and UC11 kept their existing fully dressed format; the remaining 16 were converted from their initial short form in E9.
- **Capability boundary:** UC05 keeps the transition v1 boundary (`transitionNotAvailable`; EP-005). UC04 documents the implemented construction flow (AD-029, I56); its historical E3/E6 artifacts keep `TBD EP-005` as documentary debt recorded in the sweep.
- **Per-step sweep:** [E9 UC Artifact Sweep](../08%20Project%20Management/09%20E9%20UC%20Artifact%20Sweep.md) records the 18 use cases across elaboration steps 2-18.

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Desarrollador\n(navigator)" as Dev
actor "Contribuidor" as Con
actor "Mantenedor" as Maint
rectangle "Agente\n(driver)" as Agent <<sistema>>
rectangle "Proyecto\nconsumidor" as Consumer <<sistema>>
actor "Responsable\ntecnico" as Lead
actor "Auditoria" as Audit

rectangle "Elven-Forge" {
  usecase "UC01 Iniciar un proyecto UP" as UC01
  usecase "UC02 Ejecutar la fase de inception" as UC02
  usecase "UC03 Ejecutar una iteracion de elaboracion" as UC03
  usecase "UC04 Ejecutar una iteracion de construccion" as UC04
  usecase "UC05 Ejecutar la transicion" as UC05 <<v1 boundary>>
  usecase "UC06 Aprobar un paso del flujo" as UC06
  usecase "UC07 Recuperar el contexto de trabajo" as UC07
  usecase "UC08 Gestionar los dominios del repositorio" as UC08
  usecase "UC09 Resolver el paso actual" as UC09 <<sub-function>>
  usecase "UC10 Validar un artefacto" as UC10 <<sub-function>>
  usecase "UC11 Persistir los artefactos aprobados" as UC11 <<sub-function>>
  usecase "UC12 Extender el flujo" as UC12
  usecase "UC13 Portar el flujo a otro CLI" as UC13
  usecase "UC14 Verificar la paridad del metodo" as UC14
  usecase "UC15 Instalar y actualizar el framework" as UC15
  usecase "UC16 Publicar una version del framework" as UC16
  usecase "UC17 Consultar el estado del proceso" as UC17
  usecase "UC18 Consultar la evidencia de aprobaciones" as UC18
}

Dev --> UC01
Dev --> UC02
Dev --> UC03
Dev --> UC04
Dev --> UC05
Dev --> UC06
Dev --> UC07
Dev --> UC08
Con --> UC12
Con --> UC13
Con --> UC14
Maint --> UC16
Agent --> UC09
Agent --> UC10
Agent --> UC11
Consumer --> UC15
Lead --> UC17
Audit --> UC18

UC01 ..> UC08 : <<include>>
UC02 ..> UC06 : <<include>>
UC03 ..> UC06 : <<include>>
UC02 ..> UC09 : <<include>>
UC03 ..> UC09 : <<include>>
UC02 ..> UC10 : <<include>>
UC03 ..> UC10 : <<include>>
UC03 ..> UC11 : <<include>>
@enduml
```

## Use cases

- [UC01 Iniciar un proyecto UP](./use-cases/UC01%20Iniciar%20un%20proyecto%20UP.md) — fully dressed
    - System Sequence Diagrams: [SSD UC01 Iniciar un proyecto UP](./SSDs/SSD%20UC01%20Iniciar%20un%20proyecto%20UP.md)
    - Operation Contracts: [UC01 Iniciar un proyecto UP - Operation Contracts](./Operation%20Contracts/UC01%20Iniciar%20un%20proyecto%20UP%20-%20Operation%20Contracts.md)
- [UC02 Ejecutar la fase de inception](./use-cases/UC02%20Ejecutar%20la%20fase%20de%20inception.md) — fully dressed
    - System Sequence Diagrams: [SSD UC02 Ejecutar la fase de inception](./SSDs/SSD%20UC02%20Ejecutar%20la%20fase%20de%20inception.md)
    - Operation Contracts: [UC02 Ejecutar la fase de inception - Operation Contracts](./Operation%20Contracts/UC02%20Ejecutar%20la%20fase%20de%20inception%20-%20Operation%20Contracts.md)
- [UC03 Ejecutar una iteración de elaboración](./use-cases/UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md) — fully dressed
    - System Sequence Diagrams: [SSD UC03 Ejecutar una iteración de elaboración](./SSDs/SSD%20UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md)
    - Operation Contracts: [UC03 Ejecutar una iteración de elaboración - Operation Contracts](./Operation%20Contracts/UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n%20-%20Operation%20Contracts.md)
- [UC04 Ejecutar una iteración de construcción](./use-cases/UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md) — fully dressed (construction flow implemented, AD-029)
    - System Sequence Diagrams: [SSD UC04 Ejecutar una iteración de construcción](./SSDs/SSD%20UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md)
    - Operation Contracts: [UC04 Ejecutar una iteración de construcción - Operation Contracts](./Operation%20Contracts/UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n%20-%20Operation%20Contracts.md)
- [UC05 Ejecutar la transición](./use-cases/UC05%20Ejecutar%20la%20transici%C3%B3n.md) — fully dressed (v1 boundary: transitionNotAvailable, EP-005)
    - System Sequence Diagrams: [SSD UC05 Ejecutar la transición](./SSDs/SSD%20UC05%20Ejecutar%20la%20transici%C3%B3n.md)
    - Operation Contracts: [UC05 Ejecutar la transición - Operation Contracts](./Operation%20Contracts/UC05%20Ejecutar%20la%20transici%C3%B3n%20-%20Operation%20Contracts.md)
- [UC06 Aprobar un paso del flujo](./use-cases/UC06%20Aprobar%20un%20paso%20del%20flujo.md) — fully dressed
    - System Sequence Diagrams: [SSD UC06 Aprobar un paso del flujo](./SSDs/SSD%20UC06%20Aprobar%20un%20paso%20del%20flujo.md)
    - Operation Contracts: [UC06 Aprobar un paso del flujo - Operation Contracts](./Operation%20Contracts/UC06%20Aprobar%20un%20paso%20del%20flujo%20-%20Operation%20Contracts.md)
- [UC07 Recuperar el contexto de trabajo](./use-cases/UC07%20Recuperar%20el%20contexto%20de%20trabajo.md) — fully dressed
    - System Sequence Diagrams: [SSD UC07 Recuperar el contexto de trabajo](./SSDs/SSD%20UC07%20Recuperar%20el%20contexto%20de%20trabajo.md)
    - Operation Contracts: [UC07 Recuperar el contexto de trabajo - Operation Contracts](./Operation%20Contracts/UC07%20Recuperar%20el%20contexto%20de%20trabajo%20-%20Operation%20Contracts.md)
- [UC08 Gestionar los dominios del repositorio](./use-cases/UC08%20Gestionar%20los%20dominios%20del%20repositorio.md) — fully dressed
    - System Sequence Diagrams: [SSD UC08 Gestionar los dominios del repositorio](./SSDs/SSD%20UC08%20Gestionar%20los%20dominios%20del%20repositorio.md)
    - Operation Contracts: [UC08 Gestionar los dominios del repositorio - Operation Contracts](./Operation%20Contracts/UC08%20Gestionar%20los%20dominios%20del%20repositorio%20-%20Operation%20Contracts.md)
- [UC09 Resolver el paso actual](./use-cases/UC09%20Resolver%20el%20paso%20actual.md) — sub-function, fully dressed
    - System Sequence Diagrams: [SSD UC09 Resolver el paso actual](./SSDs/SSD%20UC09%20Resolver%20el%20paso%20actual.md)
    - Operation Contracts: [UC09 Resolver el paso actual - Operation Contracts](./Operation%20Contracts/UC09%20Resolver%20el%20paso%20actual%20-%20Operation%20Contracts.md)
- [UC10 Validar un artefacto](./use-cases/UC10%20Validar%20un%20artefacto.md) — sub-function, fully dressed
    - System Sequence Diagrams: [SSD UC10 Validar un artefacto](./SSDs/SSD%20UC10%20Validar%20un%20artefacto.md)
    - Operation Contracts: [UC10 Validar un artefacto - Operation Contracts](./Operation%20Contracts/UC10%20Validar%20un%20artefacto%20-%20Operation%20Contracts.md)
- [UC11 Persistir los artefactos aprobados](./use-cases/UC11%20Persistir%20los%20artefactos%20aprobados.md) — sub-function, fully dressed
    - System Sequence Diagrams: [SSD UC11 Persistir los artefactos aprobados](./SSDs/SSD%20UC11%20Persistir%20los%20artefactos%20aprobados.md)
    - Operation Contracts: [UC11 Persistir los artefactos aprobados - Operation Contracts](./Operation%20Contracts/UC11%20Persistir%20los%20artefactos%20aprobados%20-%20Operation%20Contracts.md)
- [UC12 Extender el flujo](./use-cases/UC12%20Extender%20el%20flujo.md) — fully dressed
    - System Sequence Diagrams: [SSD UC12 Extender el flujo](./SSDs/SSD%20UC12%20Extender%20el%20flujo.md)
    - Operation Contracts: [UC12 Extender el flujo - Operation Contracts](./Operation%20Contracts/UC12%20Extender%20el%20flujo%20-%20Operation%20Contracts.md)
- [UC13 Portar el flujo a otro CLI](./use-cases/UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md) — fully dressed
    - System Sequence Diagrams: [SSD UC13 Portar el flujo a otro CLI](./SSDs/SSD%20UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md)
    - Operation Contracts: [UC13 Portar el flujo a otro CLI - Operation Contracts](./Operation%20Contracts/UC13%20Portar%20el%20flujo%20a%20otro%20CLI%20-%20Operation%20Contracts.md)
- [UC14 Verificar la paridad del método](./use-cases/UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md) — fully dressed
    - System Sequence Diagrams: [SSD UC14 Verificar la paridad del método](./SSDs/SSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md)
    - Operation Contracts: [UC14 Verificar la paridad del método - Operation Contracts](./Operation%20Contracts/UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo%20-%20Operation%20Contracts.md)
- [UC15 Instalar y actualizar el framework](./use-cases/UC15%20Instalar%20y%20actualizar%20el%20framework.md) — fully dressed
    - System Sequence Diagrams: [SSD UC15 Instalar y actualizar el framework](./SSDs/SSD%20UC15%20Instalar%20y%20actualizar%20el%20framework.md)
    - Operation Contracts: [UC15 Instalar y actualizar el framework - Operation Contracts](./Operation%20Contracts/UC15%20Instalar%20y%20actualizar%20el%20framework%20-%20Operation%20Contracts.md)
- [UC16 Publicar una versión del framework](./use-cases/UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md) — fully dressed
    - System Sequence Diagrams: [SSD UC16 Publicar una versión del framework](./SSDs/SSD%20UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md)
    - Operation Contracts: [UC16 Publicar una versión del framework - Operation Contracts](./Operation%20Contracts/UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework%20-%20Operation%20Contracts.md)
- [UC17 Consultar el estado del proceso](./use-cases/UC17%20Consultar%20el%20estado%20del%20proceso.md) — fully dressed
    - System Sequence Diagrams: [SSD UC17 Consultar el estado del proceso](./SSDs/SSD%20UC17%20Consultar%20el%20estado%20del%20proceso.md)
    - Operation Contracts: [UC17 Consultar el estado del proceso - Operation Contracts](./Operation%20Contracts/UC17%20Consultar%20el%20estado%20del%20proceso%20-%20Operation%20Contracts.md)
- [UC18 Consultar la evidencia de aprobaciones](./use-cases/UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md) — fully dressed
    - System Sequence Diagrams: [SSD UC18 Consultar la evidencia de aprobaciones](./SSDs/SSD%20UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md)
    - Operation Contracts: [UC18 Consultar la evidencia de aprobaciones - Operation Contracts](./Operation%20Contracts/UC18%20Consultar%20la%20evidencia%20de%20aprobaciones%20-%20Operation%20Contracts.md)
