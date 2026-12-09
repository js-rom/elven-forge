# UC11 Persistir los artefactos aprobados

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Guardar en su ubicación definitiva los artefactos ya aprobados, sin perder ni sobrescribir trabajo previo.

```plantuml
@startuml
[*] --> Recibido
Recibido --> Resuelto : dominio y rutas resueltos
Resuelto --> Escrito : artefactos escritos
Escrito --> Evidenciado : journal registrado
Evidenciado --> Persistido : estado actualizado
Persistido --> [*]
Recibido --> Rechazado : dominio no resuelto
Resuelto --> Rechazado : ruta no resoluble
Rechazado --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su método empaquetado.

## Level
Sub-function

## Primary actor
Agente (driver)

## Stakeholders and Interests
- **Desarrollador:** que lo aprobado quede guardado y no se pierda por compactación o cierre de sesión.
- **Agente:** que la escritura sea determinista y no obligue a adivinar rutas.
- **Mantenedor:** que estado e inventario sigan siendo reconstruibles.
- **Auditoría:** que quede evidencia de lo persistido.

## Preconditions
- Hay un dominio registrado en el router con configuración válida.
- Los artefactos a persistir están en estado `approved`.

## Success guarantee
- Cada artefacto aprobado existe en la ruta resuelta desde el esquema.
- El journal contiene la evidencia del paso.
- El estado marca los artefactos como `persisted`.
- El inventario derivado puede reconstruirse desde el estado y los ficheros.

## Main Success Scenario
1. El Agente solicita persistir el paso aprobado indicando sus artefactos.
2. El sistema resuelve el dominio desde el router y lee su configuración.
3. El sistema resuelve `artifacts_root` y la ruta de cada artefacto desde el esquema, sustituyendo los placeholders con los valores del paso.
4. El sistema escribe cada artefacto; si el fichero ya existe, lo actualiza en lugar de reemplazarlo a ciegas.
5. El sistema registra la evidencia del paso en el journal de la iteración.
6. El sistema marca en el estado los artefactos como `persisted`.
7. El sistema comprueba que todos los artefactos aprobados constan como persistidos.
8. El sistema informa de las rutas escritas y del resultado.

## Extensions (or Alternate flows)
- step 2a. El dominio no está registrado o su configuración no existe:
    - step 1. El sistema rechaza la operación e informa del dominio no resuelto.
    - step 2. No se escribe ningún fichero.
- step 3a. Un placeholder no tiene valor para este paso:
    - step 1. El sistema no resuelve la ruta y lo reporta como artefacto no resoluble.
    - step 2. El Agente aporta el fichero explícito o corrige el estado; se repite desde el paso 3.
- step 4a. La escritura falla por permisos o por ruta inválida:
    - step 1. El sistema informa del artefacto afectado y no continúa con el resto.
    - step 2. El estado no marca ese artefacto como persistido.
- step 5a. El journal no se puede escribir:
    - step 1. El sistema informa y no marca los artefactos como persistidos, para no dejar evidencia perdida.
- step 7a. Algún artefacto aprobado no quedó persistido:
    - step 1. El sistema lo reporta como lote incompleto.
    - step 2. El Agente repite la persistencia solo para los que faltan.

## Special requirements
- Escritura determinista: la misma entrada produce las mismas rutas.
- Nunca se sobrescribe sin leer antes el fichero existente.
- Compatible con rutas de Windows y Linux.
- Solo biblioteca estándar.

## Technology and Data Variations List
- Persistencia en ficheros versionados en git (Markdown y PlantUML); sin base de datos.
- Estado en YAML, journal en JSON.

## Frequency of Occurrence
Una vez por paso aprobado en elaboración; una vez por fase en inception (lote).

## Miscellaneous
- Abierto: no se comprueba que la ruta resuelta quede dentro del árbol del dominio (riesgo de escritura fuera por un `artifacts_root` o un path mal declarado).
- El inventario (`artifact-index.json`) es derivado y no se escribe aquí.
- `state.yaml` no acumula historial: la evidencia va al journal.
