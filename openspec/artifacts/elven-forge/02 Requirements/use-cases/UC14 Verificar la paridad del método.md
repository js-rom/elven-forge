# UC14 Verificar la paridad del método

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Contribuidor comprobar que lo que se distribuye en el metodo coincide con lo que se usa en el proyecto, separando los errores de ausencia o contenido de los avisos de formato.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> SchemaComparado : schema del proyecto vs SeedMirror
SchemaComparado --> FlujoComparado : FlowMap, FlowManifest y contratos
FlujoComparado --> ParidadFallida : ausencia, contenido o flujo desalineado
FlujoComparado --> SoloAvisos : solo diferencias EOL o BOM
FlujoComparado --> ParidadVerde : sin errores ni avisos
ParidadFallida --> [*] : parityFailed(errors)
SoloAvisos --> [*] : parityPassedWithWarnings(warnings)
ParidadVerde --> [*] : parityResult(ok=true)
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Contribuidor

## Stakeholders and Interests
- **Contribuidor:** saber si el cambio del metodo puede considerarse terminado.
- **Mantenedor:** que la copia seed y la copia active no diverjan.
- **Agente:** disponer de un metodo consistente y reproducible.
- **Auditoria:** que la paridad y sus hallazgos queden clasificados por ruta y tipo.

## Preconditions
- Existen el `Schema` del proyecto, el `SeedMirror` del submodulo y los flujos declarados por `FlowMap`, `FlowManifest` y contratos (I15, I21, I36).
- Los ficheros pueden leerse para comparar contenido y formato.

## Success guarantee
- La comparacion cubre el schema mirror y la paridad de flujo, clasificando hallazgos por ruta y tipo (I38, I39).
- Ausencia, diferencia de contenido o desalineacion de flujo producen errores; solo EOL/BOM producen avisos de formato (I38).
- La paridad es verde solo sin errores; los avisos de formato no bloquean.
- La operacion es read-only y no modifica schema, seed mirror, flujos, artefactos ni aprobaciones (I39).

## Main Success Scenario
1. El Contribuidor solicita `checkParity()`.
2. El sistema compara el schema del proyecto con el `SeedMirror`.
3. El sistema compara `FlowMap`, `FlowManifest`, gates y contratos para verificar su alineacion.
4. Si no hay errores ni avisos, el sistema devuelve `parityResult(ok=true, errors=[], warnings=[])`; si solo hay diferencias de formato, devuelve `parityPassedWithWarnings(warnings)`.

## Extensions (or Alternate flows)
- step 2a. Falta un fichero, su contenido difiere o el flujo no esta alineado:
    - step 1. El sistema devuelve `parityFailed(errors)` con los hallazgos por ruta y tipo.
    - step 2. El cambio del metodo no se considera terminado; no se modifica ningun fichero.
- step 2b. Solo hay diferencias de EOL o BOM:
    - step 1. El sistema devuelve `parityPassedWithWarnings(warnings)`.
    - step 2. Los avisos de formato se reportan sin bloquear el cierre del cambio.

## Special requirements
- Los errores de ausencia o contenido y la desalineacion de flujo son bloqueantes; los avisos de EOL/BOM no lo son (I38, I39).
- La paridad no corrige automagicamente diferencias ni oculta hallazgos (I21).
- El resultado se reporta por ruta y tipo de hallazgo para hacerlo auditable.

## Technology and Data Variations List
- Schema YAML/Markdown del proyecto y copia seed en el submodulo del metodo.
- `FlowMap`, `FlowManifest`, gates JSON y contratos de paso.
- Comparadores y scripts de paridad de biblioteca estandar; sin red.

## Frequency of Occurrence
Siempre que se pretende cerrar un cambio del metodo, preparar una instalacion o publicar una revision.

## Miscellaneous
- La paridad verde es requisito previo para publicar una version del framework (UC16) y para considerar terminado un cambio del metodo.
- El informe debe separar missing/content/flow de format warnings.
