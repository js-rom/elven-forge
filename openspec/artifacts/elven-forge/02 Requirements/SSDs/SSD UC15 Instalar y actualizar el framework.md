# System Sequence Diagram - UC15 Instalar y actualizar el framework

[Use Case](../use-cases/UC15%20Instalar%20y%20actualizar%20el%20framework.md)

## Scenario 1 - INSTALACION DEL METODO

```plantuml
@startuml
title SSD - UC15 Instalar y actualizar el framework - S1 INSTALACION DEL METODO

actor "Proyecto consumidor" as Consumer
participant "System" as System

Consumer -> System: installFramework(revision)
System -> System: pinSubmoduleRevision(revision)
System -> System: copyMethodSeed(revision)
System --> Consumer: frameworkInstalled(revision, method, execution)

note over System
Instala metodo y ejecucion en la misma revision; no altera los artefactos de
dominio existentes (I21, I40).
end note
@enduml
```

## Scenario 2 - ACTUALIZACION DEL METODO

```plantuml
@startuml
title SSD - UC15 Instalar y actualizar el framework - S2 ACTUALIZACION DEL METODO

actor "Proyecto consumidor" as Consumer
participant "System" as System

Consumer -> System: updateFramework(revision)
System -> System: pinSubmoduleRevision(revision)
System -> System: refreshMethodAndExecution(revision)
System --> Consumer: frameworkUpdated(revision)

note over System
La actualizacion recibe los cambios del proceso sin reescribir los artefactos
del dominio (I40).
end note
@enduml
```

## Scenario 3 - INSTALACION CONSISTENTE

```plantuml
@startuml
title SSD - UC15 Instalar y actualizar el framework - S3 INSTALACION CONSISTENTE

actor "Proyecto consumidor" as Consumer
participant "System" as System

Consumer -> System: verifyInstallation()
System -> System: compareInstalledAndDeclaredRevision()
System --> Consumer: installationConsistent(revision)

note over System
La revision instalada coincide con la que declara el metodo (I41).
end note
@enduml
```

## Scenario 4 - DISCREPANCIA INSTALADO DECLARADO

```plantuml
@startuml
title SSD - UC15 Instalar y actualizar el framework - S4 DISCREPANCIA INSTALADO DECLARADO

actor "Proyecto consumidor" as Consumer
participant "System" as System

Consumer -> System: verifyInstallation()
System -> System: compareInstalledAndDeclaredRevision()
System --> Consumer: installationMismatch(installedRevision, declaredRevision)

note over System
La discrepancia se reporta sin resolverla en silencio a otra revision (I41).
end note
@enduml
```

## Traceability

- S1 INSTALACION DEL METODO: brief de UC15 (incorporar el metodo como submodulo versionado y heredar metodo y ejecucion en la misma revision).
- S2 ACTUALIZACION DEL METODO: brief de UC15 (actualizar el submodulo recibiendo cambios sin reescribir artefactos).
- S3 INSTALACION CONSISTENTE: brief de UC15 (comprobar que lo instalado coincide con lo que el metodo declara).
- S4 DISCREPANCIA INSTALADO DECLARADO: extension de la comprobacion cuando instalado y declarado no coinciden.
- Notes:
  - `installFramework(revision)`, `updateFramework(revision)` y `verifyInstallation()` son los nombres estables para Operation Contracts del paso 4.
  - `pinSubmoduleRevision`, `copyMethodSeed`, `refreshMethodAndExecution` y `compareInstalledAndDeclaredRevision` son self-messages del sistema, no objetos internos de diseno.
  - Invariantes relevantes: I21, I24, I40, I41.
