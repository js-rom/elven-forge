# UC15 Instalar y actualizar el framework

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Proyecto consumidor incorporar Elven-Forge como submodulo versionado, actualizarlo a nuevas revisiones sin reescribir sus artefactos de dominio y verificar que lo instalado coincide con lo declarado por el metodo.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> RevisionFijada : installFramework(revision)
Solicitada --> Rechazada : revision no disponible o fijacion fallida
RevisionFijada --> InstalacionRegistrada : seed y ejecucion en la misma revision
InstalacionRegistrada --> [*] : frameworkInstalled(revision, method, execution)
InstalacionRegistrada --> Actualizada : updateFramework(revision)
Actualizada --> Rechazada : revision no disponible o fijacion fallida
Actualizada --> Verificada : verifyInstallation() tras actualizar
InstalacionRegistrada --> Verificada : verifyInstallation()
Verificada --> [*] : installationConsistent(revision)
Verificada --> Discrepancia : installationMismatch(installedRevision, declaredRevision)
Discrepancia --> [*]
Rechazada --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Proyecto consumidor

## Stakeholders and Interests
- **Proyecto consumidor:** adoptar y actualizar el metodo con una revision reproducible.
- **Mantenedor:** que la instalacion quede fijada a una revision y no se mezclen versiones.
- **Desarrollador:** conservar sus artefactos y estado existentes al actualizar.
- **Auditoria:** detectar discrepancias entre revision instalada y declarada.

## Preconditions
- Para instalar, el proyecto consumidor no tiene una `Installation` previa o existe una revision del metodo disponible en el repositorio (I40).
- Para actualizar, existe una `Installation` previa del framework en el proyecto.
- Para verificar, existe una `Installation` y el metodo declara su revision.

## Success guarantee
- La `Installation` del proyecto queda fijada a una `MethodRevision` concreta y contiene metodo y ejecucion de la misma revision (I40, I41).
- La actualizacion mueve la revision instalada sin reescribir ni borrar los artefactos de dominio existentes (I40).
- `verifyInstallation()` devuelve `installationConsistent(revision)` si coincide o `installationMismatch(installedRevision, declaredRevision)` sin resolver la discrepancia en silencio (I41).
- Las operaciones no modifican artefactos de dominio, aprobaciones, journal ni ledger.

## Main Success Scenario
1. El Proyecto consumidor solicita `installFramework(revision)`.
2. El sistema fija el submodulo a la revision indicada, copia el seed del metodo y deja metodo y ejecucion en la misma revision.
3. El sistema registra la `Installation` del proyecto y devuelve `frameworkInstalled(revision, method, execution)`.
4. En una actualizacion posterior, el Proyecto consumidor solicita `updateFramework(revision)`; el sistema fija la nueva revision y refresca metodo y ejecucion sin reescribir artefactos de dominio.
5. El Proyecto consumidor solicita `verifyInstallation()`; el sistema compara revision instalada y declarada y devuelve el resultado.

## Extensions (or Alternate flows)
- step 5a. La revision instalada no coincide con la declarada:
    - step 1. El sistema devuelve `installationMismatch(installedRevision, declaredRevision)`.
    - step 2. No modifica `Installation`, `MethodRevision`, artefactos, aprobaciones ni schema y no resuelve el mismatch en silencio.
- step 4a. La actualizacion apunta a una revision no disponible o el submodulo no puede fijarse:
    - step 1. El sistema rechaza la actualizacion sin cambiar la revision instalada ni los artefactos de dominio.

## Special requirements
- La instalacion y la actualizacion se fijan por revision del submodulo; no se mezclan metodo y ejecucion de revisiones distintas (I40).
- Una actualizacion no reescribe ni migra artefactos de dominio existentes; la revision instalada se reporta si no coincide (I41).
- El pin de instalacion vive fuera de los artefactos de dominio y se conserva para verificacion.

## Technology and Data Variations List
- Submodulo git del metodo con revision fijada; seed del metodo y carpeta de ejecucion del proyecto.
- Registro de `Installation` en el proyecto consumidor; scripts de biblioteca estandar.
- Comprobacion de revision mediante git y manifiestos del metodo.

## Frequency of Occurrence
Al incorporar el framework a un proyecto, al actualizar a una nueva revision y al verificar la instalacion.

## Miscellaneous
- Instalar/actualizar es una operacion del proyecto consumidor, no un artefacto de dominio.
- La deteccion de mismatch no repara ni cambia la revision automaticamente.
