# UC03 Ejecutar una iteración de elaboración

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Desarrollador recorrer una iteracion de elaboracion completa: planificar el alcance, producir y validar los artefactos de cada paso, aprobarlos, persistirlos y cerrar la iteracion con historial y auditoria.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> EnEjecucion : startIteration(domain)
Solicitada --> Rechazada : otra iteracion activa
EnEjecucion --> PasoEnCurso : currentStep(step, contract)
PasoEnCurso --> PasoValidado : validateArtifact sin errores
PasoEnCurso --> PasoEnCurso : errores de check
PasoValidado --> PasoAprobado : token de gate valido
PasoValidado --> PasoValidado : token invalido o fuera de orden
PasoAprobado --> PasoPersistido : persistStep completo
PasoAprobado --> PasoAprobado : persistencia incompleta
PasoPersistido --> PasoEnCurso : quedan pasos del alcance
PasoPersistido --> ListaParaCerrar : alcance completo
ListaParaCerrar --> Cerrada : closeIteration(domain)
ListaParaCerrar --> ListaParaCerrar : cierre rechazado
Cerrada --> [*] : iterationSummary(approvedSteps, evidence)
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
- **Desarrollador:** mantener el control de cada paso y del alcance de la iteracion.
- **Agente:** disponer de evidencia previa, contrato actual y criterios de validacion claros.
- **Mantenedor:** que el metodo se aplique de forma consistente y reproducible.
- **Auditoria:** que aprobaciones, persistencia e historial de cierre sean trazables.

## Preconditions
- El `Domain` esta registrado en el `Router` y su directorio resuelve estado, journal y artefactos (I9).
- La fase previa (inception) esta cerrada y existe el relevo a elaboracion.
- No hay otra `Iteration` en estado `in_progress` para el `Domain` (I7).
- El estado y el ledger son legibles y el alcance de la iteracion esta definido o se planifica en el paso 1.

## Success guarantee
- Existe una `Iteration` `E<n>` de elaboracion en `in_progress` registrada en el `Ledger`, y al cerrar pasa a `closed` con fechas reales, fiabilidad, dias efectivos y sin reapertura (I7, I8).
- Todos los pasos del alcance aprobados se registran en `approved_steps`; todos los artefactos aprobados quedan en `persisted` (I3, I12).
- Los artefactos se escriben en las rutas resueltas del `Schema` activo y la evidencia queda en el journal (I11, I13, I14, I17).
- El cierre devuelve `iterationSummary(approvedSteps, evidence)` y actualiza el historial y la auditoria de flujo.
- Ningun `Artifact` cambia de estado por el cierre de la iteracion.

## Main Success Scenario
1. El Desarrollador solicita `startIteration(domain)`.
2. El sistema valida dominio, schema activo y ausencia de otra iteracion activa; crea la `Iteration` `E<n>` en `in_progress` y la registra en el `Ledger`.
3. El sistema resuelve el paso actual y carga solo su contrato.
4. El Agente redacta o actualiza el artefacto del paso a partir de la evidencia de pasos anteriores.
5. El Agente valida el artefacto con `validateArtifact(step, artifact)` y recibe `validationResult(errors, warnings)`.
6. El Agente corrige hasta que `errors` queda vacio.
7. El Desarrollador emite el token de gate; el sistema lo normaliza, verifica orden y registra la `Approval`.
8. El sistema persiste el paso con `persistStep(step, artifacts)`: escribe cada artefacto en su ruta resuelta, registra evidencia y actualiza el estado a `persisted`.
9. El sistema repite los pasos 3-8 hasta cubrir el alcance aprobado de la iteracion.
10. El Desarrollador solicita `closeIteration(domain)`.
11. El sistema verifica que todos los pasos del alcance estan aprobados y todos los artefactos persistidos; actualiza el `Ledger` con fechas reales, fiabilidad y dias efectivos, y cierra la iteracion.
12. El sistema registra historial y auditoria de flujo y devuelve `iterationSummary(approvedSteps, evidence)`.

## Extensions (or Alternate flows)
- step 2a. El dominio ya tiene una iteracion `in_progress`:
    - step 1. El sistema rechaza el inicio sin crear otra iteracion (I7).
- step 5a. Un check declarado falla:
    - step 1. El fallo se devuelve en `errors`, nunca como aviso.
    - step 2. El Agente corrige y revalida; no se solicita aprobacion mientras haya errores.
- step 7a. El token es invalido o esta fuera de orden:
    - step 1. El sistema rechaza la aprobacion y no modifica `approved_steps`.
- step 8a. La persistencia falla o queda incompleta:
    - step 1. El sistema informa de los artefactos pendientes y no los marca como persistidos.
    - step 2. El reintento se limita a los pendientes; la iteracion no se cierra con persistencia incompleta.
- step 10a. El cierre se solicita con pasos pendientes o artefactos sin persistir:
    - step 1. El sistema rechaza el cierre y mantiene la iteracion en `in_progress`.
    - step 2. El estado y la evidencia permanecen sin cambios.

## Special requirements
- La validacion, aprobacion y persistencia se delegan en UC10, UC06 y UC11 respectivamente.
- La iteracion se planifica con `Scope ID` estables y presupuesto de tiempo; el cierre actualiza el ledger sin reabrir iteraciones cerradas (I7, I8).
- Los pasos sin checks declarados requieren revision manual explicita; nunca se declaran PASS por omision (I18, I19).
- El historial de iteraciones y el flow audit se derivan de commits y evidencia, no de memoria.

## Technology and Data Variations List
- Estado YAML, ledger JSON, journal JSON append-only y ledger de auditoria de flujo.
- Artefactos Markdown/PlantUML/YAML/JSON versionados en git, sin carpetas de iteracion ni delta-merge.
- Validadores y scripts de la biblioteca estandar de Python; PlantUML para diagramas.

## Frequency of Occurrence
Una vez por cada iteracion de elaboracion del dominio.

## Miscellaneous
- E8/E9 son iteraciones de refactor/soporte que no anaden UCs ni computan en la media cuando asi se declara.
- El cierre de la iteracion no cierra la fase de elaboracion; la decision de fase se toma en el paso 19.
- El rango de commits de la iteracion se conserva en el ledger para auditoria y calibracion.
