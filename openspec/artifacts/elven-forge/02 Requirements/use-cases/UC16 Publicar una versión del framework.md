# UC16 Publicar una versión del framework

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Mantenedor declarar una revision del metodo lista para terceros solo cuando la paridad esta verde y la iteracion esta cerrada con su historial, dejando una etiqueta inmutable y reproducible.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> Bloqueada : publicationBlockedByParity(errors)
Solicitada --> ParidadVerde : paridad verde
ParidadVerde --> Bloqueada : publicationBlockedByIteration(iteration, findings)
ParidadVerde --> IteracionCerrada : iteracion cerrada con historial
IteracionCerrada --> Bloqueada : publicationTagExists(tag)
IteracionCerrada --> Publicada : Publication registrada y tag inmutable
Publicada --> [*] : versionPublished(tag, revision)
Bloqueada --> [*] : sin publicacion ni cambios
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Mantenedor

## Stakeholders and Interests
- **Mantenedor:** publicar una revision coherente con evidencia de cierre.
- **Proyecto consumidor:** partir de una revision estable, etiquetada e inmutable.
- **Agente:** disponer de un metodo reproducible.
- **Auditoria:** que la publicacion no se haga con paridad roja o iteracion abierta.

## Preconditions
- El dominio esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- Existe una `MethodRevision` vigente y la `ParityCheck` es verde (I21, I39).
- La `Iteration` esta cerrada en el `Ledger` con su historial (I8, I45).
- La etiqueta `tag` no existe o no identifica otra revision publicada.

## Success guarantee
- La `Publication` del `tag` queda registrada sobre la `MethodRevision` vigente y devuelve `versionPublished(tag, revision)` (I45, I46).
- La `ParityCheck` exigida estaba verde y la `Iteration` referenciada estaba cerrada con historial (I8, I39, I45).
- La etiqueta identifica una unica revision reproducible; ningun artefacto de dominio se reescribe (I16, I40, I46).
- Paridad no verde, iteracion abierta/sin historial o etiqueta existente rechazan la publicacion sin modificar revisiones ni etiquetas.

## Main Success Scenario
1. El Mantenedor solicita `publishVersion(tag)`.
2. El sistema comprueba que la paridad entre desarrollado y distribuido es verde.
3. El sistema verifica que la iteracion esta cerrada en el `Ledger` con su historial.
4. El sistema comprueba que el tag puede usarse y registra la `Publication` sobre la `MethodRevision` vigente.
5. El sistema etiqueta la revision de forma inmutable y devuelve `versionPublished(tag, revision)`.

## Extensions (or Alternate flows)
- step 2a. La paridad no es verde:
    - step 1. El sistema devuelve `publicationBlockedByParity(errors)`.
    - step 2. No se crea `Publication` ni etiqueta y no se modifica ningun artefacto, iteracion o ledger.
- step 3a. La iteracion no esta cerrada en el ledger o no tiene historial:
    - step 1. El sistema devuelve `publicationBlockedByIteration(iteration, findings)`.
    - step 2. No se declara ninguna revision publicada ni se modifica el ledger.
- step 4a. El tag ya existe:
    - step 1. El sistema devuelve `publicationTagExists(tag)`.
    - step 2. No se reescribe ni mueve la etiqueta ni la publicacion existente (I46).

## Special requirements
- La publicacion exige paridad verde y una iteracion cerrada con su historial (I8, I39, I45).
- Publicar es declarar una revision, no copiar ficheros ni reescribir artefactos de dominio (I16, I45).
- La etiqueta de publicacion es inmutable: una etiqueta existente no se reescribe ni se mueve (I46).
- La revision publicada debe ser reproducible por un proyecto consumidor.

## Technology and Data Variations List
- Revisiones del submodulo git del metodo, tags y manifiestos de version.
- Ledger e historial de iteraciones; resultado de `ParityCheck`.
- Registro de `Publication` asociado a la `MethodRevision`; scripts de biblioteca estandar.

## Frequency of Occurrence
Cuando el Mantenedor decide publicar una revision estable del framework.

## Miscellaneous
- La publicacion no inicia automaticamente la siguiente fase ni cambia el estado de iteraciones cerradas.
- Las etiquetas y publicaciones existentes forman parte de la evidencia auditable y no se modifican.
