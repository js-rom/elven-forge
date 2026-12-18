# Use Case Model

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
  usecase "UC04 Ejecutar una iteracion de construccion" as UC04 <<v1 pendiente>>
  usecase "UC05 Ejecutar la transicion" as UC05 <<v1 pendiente>>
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

- [UC01 Iniciar un proyecto UP](./use-cases/UC01%20Iniciar%20un%20proyecto%20UP.md)
    - System Sequence Diagrams: pending (inception does not produce them for this use case)
    - Operation Contracts: pending
- [UC02 Ejecutar la fase de inception](./use-cases/UC02%20Ejecutar%20la%20fase%20de%20inception.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC03 Ejecutar una iteración de elaboración](./use-cases/UC03%20Ejecutar%20una%20iteraci%C3%B3n%20de%20elaboraci%C3%B3n.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC04 Ejecutar una iteración de construcción](./use-cases/UC04%20Ejecutar%20una%20iteraci%C3%B3n%20de%20construcci%C3%B3n.md) — fully dressed
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC05 Ejecutar la transición](./use-cases/UC05%20Ejecutar%20la%20transici%C3%B3n.md) — v1 pending
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC06 Aprobar un paso del flujo](./use-cases/UC06%20Aprobar%20un%20paso%20del%20flujo.md) — fully dressed
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC07 Recuperar el contexto de trabajo](./use-cases/UC07%20Recuperar%20el%20contexto%20de%20trabajo.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC08 Gestionar los dominios del repositorio](./use-cases/UC08%20Gestionar%20los%20dominios%20del%20repositorio.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC09 Resolver el paso actual](./use-cases/UC09%20Resolver%20el%20paso%20actual.md) — sub-function
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC10 Validar un artefacto](./use-cases/UC10%20Validar%20un%20artefacto.md) — sub-function
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC11 Persistir los artefactos aprobados](./use-cases/UC11%20Persistir%20los%20artefactos%20aprobados.md) — sub-function, fully dressed
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC12 Extender el flujo](./use-cases/UC12%20Extender%20el%20flujo.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC13 Portar el flujo a otro CLI](./use-cases/UC13%20Portar%20el%20flujo%20a%20otro%20CLI.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC14 Verificar la paridad del método](./use-cases/UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC15 Instalar y actualizar el framework](./use-cases/UC15%20Instalar%20y%20actualizar%20el%20framework.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC16 Publicar una versión del framework](./use-cases/UC16%20Publicar%20una%20versi%C3%B3n%20del%20framework.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC17 Consultar el estado del proceso](./use-cases/UC17%20Consultar%20el%20estado%20del%20proceso.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
- [UC18 Consultar la evidencia de aprobaciones](./use-cases/UC18%20Consultar%20la%20evidencia%20de%20aprobaciones.md)
    - System Sequence Diagrams: pending
    - Operation Contracts: pending
