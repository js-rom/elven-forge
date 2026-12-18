# UC10 Validar un artefacto

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir al Agente comprobar si un artefacto cumple los checks declarados para su paso antes de pedir aprobacion, separando errores bloqueantes de avisos no bloqueantes.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> Localizado : ruta del Schema activo resuelta
Solicitada --> NoLocalizado : ruta o placeholder no resoluble
Localizado --> Evaluado : checks declarados evaluados
Evaluado --> Conforme : errors vacio
Evaluado --> ConErrores : errors no vacio
Conforme --> [*] : validationResult conforme
ConErrores --> [*] : validationResult con errores
NoLocalizado --> [*] : error de localizacion
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
Sub-function

## Primary actor
Agente (driver)

## Stakeholders and Interests
- **Agente:** corregir el artefacto antes del gate con diagnosticos claros.
- **Desarrollador:** recibir artefactos que ya cumplen su contrato.
- **Mantenedor:** que los checks declarados sean la autoridad de validez del paso.
- **Auditoria:** que la validacion quede separada de la aprobacion y del estado.

## Preconditions
- Existe un `Step` en curso en el estado del dominio.
- El artefacto puede localizarse desde el estado y el `Schema` activo sin rutas hardcodeadas (I11, I17).
- Los checks declarados para el paso y su `ArtifactDefinition` estan disponibles.

## Success guarantee
- Se evaluan todos los checks declarados para el paso y los vinculados al artefacto, sin omitir ninguno (I19).
- El resultado devuelto es `validationResult(errors, warnings)` con errores y avisos separados; todo check incumplido es error (I18).
- Si `errors` queda vacio, el artefacto puede solicitar gate; la validacion no aprueba ni persiste por si sola (I18).
- La validacion no modifica atributos del artefacto, paso, iteracion ni estado.

## Main Success Scenario
1. El Agente solicita `validateArtifact(step, artifact)`.
2. El sistema localiza el artefacto desde el estado y la ruta del `Schema` activo.
3. El sistema carga los checks declarados para el paso y su definicion de artefacto.
4. El sistema evalua todos los checks y devuelve `validationResult(errors, warnings)`.
5. Si no hay errores, el Agente puede solicitar la aprobacion del paso; si hay errores, corrige el artefacto y repite la validacion.

## Extensions (or Alternate flows)
- step 2a. El artefacto no puede localizarse o un placeholder no tiene valor:
    - step 1. El sistema devuelve un error de localizacion sin inventar una ruta (I11, I17).
    - step 2. El Agente aporta el fichero explicito o corrige el estado y repite la validacion.
- step 4a. Uno o mas checks declarados no se cumplen:
    - step 1. Cada incumplimiento se devuelve en `errors`, nunca como aviso (I18).
    - step 2. El Agente corrige el artefacto y repite `validateArtifact(step, correctedArtifact)`.
    - step 3. La validacion no aprueba ni persiste el artefacto.

## Special requirements
- Los checks declarados que fallan son errores, nunca warnings; errores y avisos no se mezclan (I18).
- Ningun check declarado se omite silenciosamente (I19).
- Las rubricas son advisory salvo que el paso o el navegador las hagan bloqueantes (I20).
- La validacion es read-only y usa la ruta resuelta del schema activo.

## Technology and Data Variations List
- Checks declarativos en `flows/*.checks.json`, `step-checks.json` y `shared.checks.json`.
- Validadores y parsers de la biblioteca estandar de Python.
- Artefactos Markdown/YAML/PlantUML/JSON del schema activo.

## Frequency of Occurrence
Siempre que el Agente redacta o corrige un artefacto antes de pedir aprobacion.

## Miscellaneous
- Validar no es aprobar ni persistir; la aprobacion la realiza UC06 y la persistencia UC11.
- El resultado de warnings no bloquea por si mismo salvo que una politica o rubrica lo declare bloqueante.
