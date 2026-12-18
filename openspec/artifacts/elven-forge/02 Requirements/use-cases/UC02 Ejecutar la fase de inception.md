# UC02 Ejecutar la fase de inception

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Desarrollador convertir una idea en una vision acotada, un analisis arquitectonico y un ranking de requisitos mediante la ejecucion de la fase de inception con aprobaciones por paso y cierre controlado del lote.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> EnEjecucion : startInception(domain)
Solicitada --> Rechazada : iteracion activa
EnEjecucion --> PasoRedactado : contrato del paso cargado
PasoRedactado --> PasoValidado : validateArtifact sin errores
PasoRedactado --> PasoRedactado : errores de validacion
PasoValidado --> PasoAprobado : token de gate valido
PasoValidado --> PasoValidado : invalidToken o fuera de orden
PasoAprobado --> PasoPersistido : persistBatch completo
PasoAprobado --> PasoAprobado : lote incompleto
PasoPersistido --> PasoRedactado : quedan pasos del alcance
PasoPersistido --> ListaParaCerrar : alcance completo
ListaParaCerrar --> Cerrada : closeInception(domain)
ListaParaCerrar --> ListaParaCerrar : cierre rechazado
Cerrada --> [*] : inceptionClosed(handoffContract)
Rechazada --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Desarrollador (navigator)

## Stakeholders and Interests
- **Desarrollador:** revisar y aprobar cada paso con control sobre el contenido final.
- **Agente:** redactar artefactos a partir de la evidencia y saber cuando el paso esta aprobado o validado.
- **Mantenedor:** que el lote de inception se persista sin perdidas ni artefactos parciales silenciosos.
- **Auditoria:** que quede evidencia de aprobaciones, validaciones y cierre del relevo.

## Preconditions
- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- No hay otra `Iteration` en estado `in_progress` para el `Domain` (I7).
- El seed y el esquema activo estan disponibles para resolver rutas de artefactos.

## Success guarantee
- Existe una `Iteration` de inception con identificador `I<n>`, `status: in_progress`, registrada en el `Ledger` con fiabilidad `open` y sin inclusion en la media (I7, I8).
- Cada paso aprobado registra su `Approval` y cada artefacto aprobado queda en `persisted` en su ruta resuelta (I5, I12).
- El lote de persistencia verifica que todos los artefactos aprobados existen en disco; la fase no se cierra con un lote incompleto (I12, I28).
- El cierre registra la `JournalEntry` de relevo, cierra la iteracion en el `Ledger` con fechas y evidencia, y devuelve `inceptionClosed(handoffContract)` (I8, I13, I14, I28).
- Ningun `Artifact` ajeno al lote cambia de estado.

## Main Success Scenario
1. El Desarrollador solicita `startInception(domain)`.
2. El sistema valida dominio, configuracion y ausencia de otra iteracion activa, crea la `Iteration` `I<n>` en `in_progress` y la registra en el `Ledger`.
3. El sistema resuelve el paso actual y carga solo su contrato.
4. El Agente redacta el artefacto del paso a partir de la evidencia de los pasos anteriores.
5. El Agente valida el artefacto con `validateArtifact(step, artifact)` y recibe `validationResult(errors, warnings)`.
6. El Agente corrige el artefacto hasta que `errors` queda vacio.
7. El Desarrollador emite el token de aprobacion del paso; el sistema normaliza el token, comprueba orden y registra la `Approval`.
8. El Agente persiste el lote con `persistBatch(artifacts)`; el sistema escribe cada artefacto en su ruta resuelta y verifica que todos los aprobados quedan persistidos.
9. El sistema repite los pasos 3-8 hasta cubrir el alcance de inception.
10. El Desarrollador solicita `closeInception(domain)`.
11. El sistema comprueba que todos los pasos del alcance estan aprobados y todos los artefactos en `persisted`, registra la `JournalEntry` de relevo y cierra la `Iteration` en el `Ledger` con su evidencia.
12. El sistema devuelve `inceptionClosed(handoffContract)` y deja disponible el relevo a la fase de elaboracion.

## Extensions (or Alternate flows)
- step 2a. El dominio ya tiene una `Iteration` en `in_progress`:
    - step 1. El sistema rechaza el inicio sin crear otra iteracion (I7).
- step 7a. El token no corresponde a ningun gate de la fase o llega fuera de orden:
    - step 1. El sistema rechaza la aprobacion con `invalidToken(expectedToken)`.
    - step 2. No se registra aprobacion ni cambia el estado del paso.
- step 5a. Un check declarado incumple:
    - step 1. El sistema devuelve el incumplimiento en `errors` del `validationResult`, separado de los avisos.
    - step 2. El Agente corrige y revalida; no se pide aprobacion mientras haya errores.
- step 8a. La persistencia de un artefacto falla:
    - step 1. El sistema devuelve `writeFailed(failedArtifact)` y marca el lote como incompleto con `pendingArtifacts`.
    - step 2. El artefacto fallido permanece en `approved`; el reintento de `persistBatch` escribe solo los pendientes.
    - step 3. La fase no se cierra mientras quede persistencia pendiente (I12, I28).
- step 10a. El Desarrollador intenta cerrar con artefactos o pasos pendientes:
    - step 1. El sistema rechaza el cierre y no registra el relevo.
    - step 2. El paso o artefacto pendiente sigue en su estado anterior.

## Special requirements
- Cada paso requiere token de gate valido; los tokens legacy se normalizan sin renombrar lo escrito por el usuario (I2).
- El orden de aprobacion es estricto y una aprobacion repetida no duplica el registro (I3, I4).
- La persistencia es idempotente por artefacto y el lote incompleto se reporta de forma explicita (I12).
- El cierre de inception solo puede ocurrir cuando todo el lote aprobado esta persistido (I28).
- Los checks declarados no se omiten silenciosamente; errores y avisos se separan (I18, I19).

## Technology and Data Variations List
- Estado del dominio en `state.yaml`; ledger en `Elaboration Iterations Ledger.json`; journal en JSON append-only.
- Artefactos de inception en Markdown/YAML/PlantUML segun el `Schema` activo.
- Validacion declarativa por paso y persistencia en ficheros versionados en git.
- Ejecucion con biblioteca estandar; sin servicio externo obligatorio.

## Frequency of Occurrence
Una vez por dominio antes de iniciar la fase de elaboracion; la iteracion cerrada no se reabre.

## Miscellaneous
- La fase de inception produce la Vision, el Use Case Model, el ranking, el analisis arquitectonico y los artefactos de soporte definidos por el esquema.
- Aprobar no persiste: la aprobacion y la persistencia son actos separados (I12).
- El relevo a elaboracion se registra como handoff; la fase siguiente no se inicia implicitamente.
