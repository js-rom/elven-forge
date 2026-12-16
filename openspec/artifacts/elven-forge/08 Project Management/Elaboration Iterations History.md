# Historico de Iteraciones de Elaboracion

<!-- BEGIN GENERATED:iteration-history -->

## Metodologia

- **Fuente de verdad:** `Elaboration Iterations Ledger.json`.
- **Dias transcurridos:** dias naturales inclusivos entre inicio y fin reales.
- **Dias efectivos:** fechas unicas con al menos un commit dentro de `start_ref..end_ref`, usando fecha de autor.
- **Rango de commits:** solo commits alcanzables desde `end_ref`; no se usa `git log --all`.
- **Media por UC:** solo iteraciones de confianza alta y UCs `full` o `slice`; se excluyen refactors y soporte.
- **Zona horaria:** Europe/Madrid.

## Iteraciones

| Iteracion | Inicio | Fin | Dias | Dias efectivos | Casos de uso | Estado | Confianza | Computa media? |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| E1 | 2026-12-15 | 2026-12-16 | 2 | 2 | UC11 Persistir los artefactos aprobados (full); UC06 Aprobar un paso del flujo (full); UC10 Validar un artefacto (slice); UC03 Ejecutar una iteración de elaboración (slice) | Cerrada | Alta | Si |

## Planificado frente a real

| Iteracion | Fin planificado | Fin real | Desviacion |
| :--- | :--- | :--- | :--- |
| E1 | 2026-12-28 | 2026-12-16 | -12 dias |

## Evidencia git

| Iteracion | start_ref | end_ref | Commits | Dias efectivos | Fechas con commit |
| :--- | :--- | :--- | ---: | ---: | :--- |
| E1 | 7988a282cc8740ededd0d5a4c276fc2350907ac0 | 3d9c34904dadb92afa80d3888d9487b4f45b44f7 | 18 | 2 | 2026-12-15, 2026-12-16 |

## Media de dias efectivos por caso de uso

Solo se incluyen iteraciones cerradas, con alcance de casos de uso identificable, referencias git validas y arbol limpio al cierre.

| Iteracion | Dias efectivos | UCs computados | Dias efectivos / UC |
| :--- | ---: | :--- | ---: |
| E1 | 2 | UC11 Persistir los artefactos aprobados (full); UC06 Aprobar un paso del flujo (full); UC10 Validar un artefacto (slice); UC03 Ejecutar una iteración de elaboración (slice) | 0,5 |
| **Total** | **2** | **4** | **0,5** |

**Media: 0,5 dias efectivos por caso de uso** (`2 / 4`).

## Datos excluidos de la media

| Iteracion | Confianza | Motivo |
| :--- | :--- | :--- |

## Notas

- E1 es la primera iteracion del dominio elven-forge; no existe baseline historico previo.
- El rango de E1 (7988a28..3d9c349) incluye commits de documentacion de uso del framework (Plan 2) y un parche del exportador dentro de .agents; no son trabajo de diseno E1 pero cuentan como commits del rango.

<!-- END GENERATED:iteration-history -->

_Actualizado: 2026-12-16._
