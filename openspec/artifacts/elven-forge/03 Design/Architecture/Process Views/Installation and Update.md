# Installation and Update Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E4 Architecture Delta](../Deltas/E4%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC15 Instalar y actualizar el framework (S1 instalacion del metodo, S2 actualizacion del metodo, S3 instalacion consistente y S4 discrepancia instalado/declarado). Es significativo porque fija el metodo a una `MethodRevision` reproducible sin reescribir los artefactos del dominio y reporta cualquier discrepancia sin resolverla en silencio (Drv-18; I40, I41).

## Diagram

```plantuml
@startuml
title Process View - Installation and Update (UC15)
actor "Proyecto consumidor" as Consumer
participant "install : Installation\n(execution.paths)" as IN
participant "paths : DomainPaths\n(execution.paths)" as DP
participant "schema : SchemaCatalog\n(storage.schema)" as SC
Consumer -> IN : installFramework(revision)
IN -> DP : resolve installation path
IN -> IN : pinSubmoduleRevision(revision)
IN -> SC : copyMethodSeed(revision)
IN --> Consumer : frameworkInstalled(revision, method, execution)
Consumer -> IN : updateFramework(revision)
IN -> IN : pinSubmoduleRevision(revision)
IN -> SC : refreshMethodAndExecution(revision)
IN --> Consumer : frameworkUpdated(revision)
Consumer -> IN : verifyInstallation()
IN -> IN : compareInstalledAndDeclaredRevision()
alt installedRevision == declaredRevision
  IN --> Consumer : installationConsistent(revision)
else instalado y declarado difieren
  IN --> Consumer : installationMismatch(installedRevision, declaredRevision)
end
note over IN
  Install y update preservan los artefactos de dominio existentes; verify reporta
  el mismatch sin resolverlo en silencio (I40, I41, AD-019, EP-010).
end note
@enduml
```

## Notes

- Participantes y mensajes: `Installation` coordina `installFramework`, `updateFramework` y `verifyInstallation`; `DomainPaths` resuelve la ruta de instalacion; `SchemaCatalog` aporta la semilla/esquema de la revision; `pinSubmoduleRevision`, `copyMethodSeed`, `refreshMethodAndExecution` y `compareInstalledAndDeclaredRevision` representan las acciones de fijacion y comparacion.
- Reglas de negocio: install fija una `MethodRevision` y deja metodo y ejecucion en la misma revision sin alterar artefactos de dominio existentes (I21, I40); update mueve la revision sin reescribir artefactos (I40); verify compara `installedRevision` con `declaredRevision` y devuelve `installationConsistent(revision)` o `installationMismatch(installedRevision, declaredRevision)` sin fallback ni reparacion silenciosa (I41).
- Decisiones: D06, D21 (AD-008, AD-019); UC15 es slice sin DSD/UCR y EP-010 difiere la automatizacion de install/update y la gobernanza de versiones.
