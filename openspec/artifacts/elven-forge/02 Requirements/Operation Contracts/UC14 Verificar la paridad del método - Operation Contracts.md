# UC14 Verificar la paridad del método - Operation Contracts

- [Use Case](../use-cases/UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md)
- [SSD](../SSDs/SSD%20UC14%20Verificar%20la%20paridad%20del%20m%C3%A9todo.md)

Contratos de la operacion `checkParity()` en sus tres resultados: paridad verde, paridad fallida por ausencia o contenido y paridad con avisos de formato. La comprobacion es de solo lectura y separa errores de contenido de avisos de EOL/BOM (I38, I39).

## Scenario 1 - PARIDAD VERDE

- Use case: `UC14 Verificar la paridad del método`
- Scenario: `Main Success Scenario (paridad verde)`

## Operation Contract: checkParity()

### Operation

- `checkParity()`

### Cross References

- Use case step(s): `1-3` (comparar la copia del proyecto con la del submodulo y confirmar paridad)
- SSD message(s): `Scenario 1 / Contribuidor -> System: checkParity()`

### Preconditions (optional)

- Existen el `Schema` del proyecto, el `SeedMirror` del submodulo y los flujos declarados por `FlowMap`, `FlowManifest` y contratos (I15, I21).

### Postconditions

- `compareSchemaMirror()` comparo host y `SeedMirror` sin encontrar ficheros ausentes ni diferencias de contenido; como maximo registro avisos de formato EOL/BOM (I21, I38).
- `compareFlowParity()` confirmo que step ids, gates, contratos y artifact ids producidos estan alineados entre `FlowMap`, `FlowManifest`, `Schema` y contratos (I22, I36, I37).
- La operacion devolvio `parityResult(ok=true, errors=[], warnings=[])`; ningun `Artifact`, `Approval`, `Schema` ni `SeedMirror` fue modificado (I39).

## Scenario 2 - PARIDAD FALLIDA POR AUSENCIA O CONTENIDO

- Use case: `UC14 Verificar la paridad del método`
- Scenario: `Extension 1 (ausencia o diferencia de contenido)`

## Operation Contract: checkParity()

### Operation

- `checkParity()`

### Cross References

- Use case step(s): `2a` (falta un fichero o el contenido difiere entre proyecto y submodulo)
- SSD message(s): `Scenario 2 / Contribuidor -> System: checkParity()`

### Preconditions (optional)

- Existen host, `SeedMirror` y flujo; al menos un fichero falta o su contenido difiere entre proyecto y `SeedMirror`, o el flujo no esta alineado (I21, I36, I38).

### Postconditions

- `compareSchemaMirror()` y/o `compareFlowParity()` reportaron `ParityFinding` por cada ruta afectada, separando `missing`/`content` de `format` (I38, I39).
- La operacion devolvio `parityFailed(errors)`; la paridad no es verde y el cambio del metodo no se considera terminado (I39).
- No se modifico `Schema`, `SeedMirror`, `FlowMap`, `FlowManifest`, `Artifact` ni `Approval` durante la comprobacion.

## Scenario 3 - PARIDAD CON AVISOS DE FORMATO

- Use case: `UC14 Verificar la paridad del método`
- Scenario: `Extension 2 (solo diferencias de formato)`

## Operation Contract: checkParity()

### Operation

- `checkParity()`

### Cross References

- Use case step(s): `2b` (solo difieren fin de linea o BOM)
- SSD message(s): `Scenario 3 / Contribuidor -> System: checkParity()`

### Preconditions (optional)

- Host, `SeedMirror` y flujo son equivalentes en contenido, pero hay diferencias de EOL o BOM en uno o mas ficheros (I21, I38).

### Postconditions

- `compareSchemaMirror()` reporto solo `ParityFinding` de tipo `format`; no hay findings `missing` ni `content` (I21, I38).
- La operacion devolvio `parityPassedWithWarnings(warnings)`; la paridad se considera verde con avisos no bloqueantes (I38, I39).
- No se modifico `Schema`, `SeedMirror` ni ningun `Artifact`; los avisos no bloquean el cambio como terminado.

## Validation Checklist

- [x] Operations come from SSD system events
- [x] Single scenario scope per contract section
- [x] Postconditions use Domain Model terms
- [x] State changes are explicit (read-only results and rejections without changes)
- [x] Traceability to Use Case and SSD is explicit
