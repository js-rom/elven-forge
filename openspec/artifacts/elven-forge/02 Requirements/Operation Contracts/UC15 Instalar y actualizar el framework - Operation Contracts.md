# UC15 Instalar y actualizar el framework - Operation Contracts

- [Use Case](../use-cases/UC15%20Instalar%20y%20actualizar%20el%20framework.md)
- [SSD](../SSDs/SSD%20UC15%20Instalar%20y%20actualizar%20el%20framework.md)

Contratos de `installFramework(revision)`, `updateFramework(revision)` y `verifyInstallation()`: instalacion del metodo como submodulo versionado, actualizacion sin reescribir artefactos y comprobacion de revision instalada frente a la declarada (I40, I41).

## Scenario 1 - INSTALACION DEL METODO

- Use case: `UC15 Instalar y actualizar el framework`
- Scenario: `Main Success Scenario (instalacion del metodo)`

## Operation Contract: installFramework(revision)

### Operation

- `installFramework(revision)`

### Cross References

- Use case step(s): `1, 2` (incorporar el metodo como submodulo versionado y heredar metodo y ejecucion en la misma revision)
- SSD message(s): `Scenario 1 / Proyecto consumidor -> System: installFramework(revision)`

### Preconditions (optional)

- El proyecto consumidor no tiene una `Installation` previa o la revision solicitada esta disponible en el repositorio del metodo (I40).
- `revision` identifica una `MethodRevision` valida con `Schema`, `SeedMirror`, `Skill` y `Adapter` coherentes (I21, I24).

### Postconditions

- Se creo una `Installation` del proyecto consumidor fijada a la `MethodRevision` indicada; `Installation.installedRevision` coincide con `MethodRevision.id` (I40, I41).
- La `Installation` incluye metodo y ejecucion de la misma revision; el `SeedMirror` y el esquema activo quedan disponibles sin reescribir los `Artifact` de dominio existentes (I21, I40).
- La operacion devolvio `frameworkInstalled(revision, method, execution)`; no se creo ni modifico ningun `Artifact`, `Approval` ni `JournalEntry` del dominio.

## Scenario 2 - ACTUALIZACION DEL METODO

- Use case: `UC15 Instalar y actualizar el framework`
- Scenario: `Alternate Flow (actualizacion del metodo)`

## Operation Contract: updateFramework(revision)

### Operation

- `updateFramework(revision)`

### Cross References

- Use case step(s): `3` (actualizar el submodulo recibiendo cambios sin reescribir artefactos)
- SSD message(s): `Scenario 2 / Proyecto consumidor -> System: updateFramework(revision)`

### Preconditions (optional)

- Existe una `Installation` previa del framework en el proyecto consumidor (I40).
- `revision` identifica una `MethodRevision` valida y accesible (I41).

### Postconditions

- La `Installation` existente paso a fijar la nueva `MethodRevision`; `installedRevision` se actualizo a `revision` (I40).
- El metodo y la ejecucion se actualizaron en la misma revision; los `Artifact` de dominio existentes conservaron su contenido y estado sin reescritura (I40).
- La operacion devolvio `frameworkUpdated(revision)`; no se modifico `Approval`, `JournalEntry` ni `Ledger` del dominio.

## Scenario 3 - INSTALACION CONSISTENTE

- Use case: `UC15 Instalar y actualizar el framework`
- Scenario: `Main Success Scenario (instalacion consistente)`

## Operation Contract: verifyInstallation()

### Operation

- `verifyInstallation()`

### Cross References

- Use case step(s): `4` (comprobar que lo instalado coincide con lo que el metodo declara)
- SSD message(s): `Scenario 3 / Proyecto consumidor -> System: verifyInstallation()`

### Preconditions (optional)

- Existe una `Installation` con `installedRevision` y una revision declarada por el metodo (I41).

### Postconditions

- `compareInstalledAndDeclaredRevision()` comparo la revision instalada con la declarada y encontro coincidencia (I41).
- La operacion devolvio `installationConsistent(revision)`; ningun `Artifact`, `Approval`, `Schema` ni `Installation` fue modificado.

## Scenario 4 - DISCREPANCIA INSTALADO DECLARADO

- Use case: `UC15 Instalar y actualizar el framework`
- Scenario: `Extension 1 (discrepancia instalado declarado)`

## Operation Contract: verifyInstallation()

### Operation

- `verifyInstallation()`

### Cross References

- Use case step(s): `4a` (la revision instalada no coincide con la declarada por el metodo)
- SSD message(s): `Scenario 4 / Proyecto consumidor -> System: verifyInstallation()`

### Preconditions (optional)

- Existe una `Installation` y su `installedRevision` no coincide con la revision declarada por el metodo (I41).

### Postconditions

- La operacion devolvio `installationMismatch(installedRevision, declaredRevision)` con ambas revisiones (I41).
- No se modifico `Installation`, `MethodRevision`, `Artifact`, `Approval` ni `Schema`; la discrepancia no se resolvio en silencio a otra revision (I41).

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (create/update/reject without changes)
- [x] Traceability to Use Case and SSD is explicit
