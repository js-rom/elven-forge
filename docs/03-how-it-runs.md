# Cómo se ejecuta el flujo

Este documento describe lo que pasa de verdad cuando un proyecto usa Elven-Forge: quién escribe, cuándo se escribe, dónde caen los ficheros, cómo se aprueba un paso y cómo se recupera el contexto. Las tablas completas de pasos, artefactos, gates y contratos están en [`flow/`](flow/steps-inception.md) y [`reference/`](reference/contracts.md); aquí solo está el comportamiento.

## 0. Arranque rápido: de cero a `OK 1`

1. En la raíz del proyecto, ejecuta `/up-init` si `openspec/` aún no existe. El skill `init` copia el seed de OpenSpec (router, schema, plantillas e instrucciones), no sobrescribe un `openspec/` existente y genera el registro de skills del proyecto.
2. Lanza `/up-inception <idea de proyecto>`.
3. Si el proyecto no tiene dominio registrado, el paso 0 (automático) crea el dominio: `config.yaml`, `state.yaml`, `journal/` y la entrada en el router `openspec/config.yaml`. No pide token.
4. El orquestador resuelve el dominio. Si hay varios dominios activos y la sesión no está fijada a ninguno, fíjalo una vez:

   ```powershell
   python .agents/scripts/session_domain.py set <dominio>
   ```

   El pin vive en `.atl/` (ignorado por git) y queda asociado a la sesión si `OPENCODE_SESSION_ID` está definido. Los scripts también aceptan `--domain <dominio>`.
5. El orquestador carga solo el contrato del paso actual (`steps/inception/01-vision-draft.md` en este punto) y presenta el borrador en el chat. En inception, los pasos 1–9 son chat-first: **no se escriben artefactos** hasta el batch del paso 10.
6. Revisas, corriges y, cuando estés conforme, respondes con el token de aprobación: `OK 1` (también se acepta la forma heredada `OK PASO 1`).
7. El orquestador valida el token antes de avanzar:

   ```powershell
   python .agents/scripts/gate.py --token "OK 1"
   ```

   Si `gate.py` sale con código 0, el orquestador registra la aprobación en `state.yaml`, mueve el paso de `pending_steps` a `approved_steps`, escribe la evidencia en `journal/I1/` y pide el siguiente paso. Para listar los tokens válidos de la fase actual: `python .agents/scripts/gate.py --list`.

Si el token no llega, el agente no avanza: pide una aclaración concreta y sigue trabajando en el mismo paso. Un "ok" sin token no es una aprobación.

## 1. Ciclo driver/navigator y por qué la escritura espera al gate

El agente es el **driver** (propone, redacta y ejecuta) y la persona es el **navigator** (revisa, corrige y aprueba). El contrato está en [`agent.md`](../agent.md#pair-programming):

- Se trabaja chat-first: primero se discute y refina el contenido del paso actual.
- No se escriben ni actualizan artefactos del proyecto hasta recibir la aprobación del paso.
- Tras el gate se permite como máximo un batch de escritura de artefactos para ese paso.
- Solo se persiste contenido aprobado; si el borrador cambia después de aprobar, hay que volver a pasar el gate.
- Excepciones explícitas: los pasos automáticos de cierre de fase y la escritura de código/tests/configuración en `14A–14D` (en construcción `14D` es el incremento de despliegue), que se rige por `OK 14A`, `OK 14B.IMPL`, `OK 14D`, etc.

El motivo es reducir incertidumbre antes de fijar decisiones: la velocidad del agente no debe convertir supuestos plausibles en artefactos aprobados. El gate también ata la aprobación al contenido en fases con persistencia por paso: `gate.py --record --draft <borrador>` guarda el hash del borrador y `--persist` comprueba que lo persistido coincide con lo aprobado. En inception (persistencia en batch en el paso 10) la aprobación por paso no ata hash; el batch se persiste una vez aprobado `OK 9`.

## 2. Tokens: forma canónica, alias y qué pasa si no llega

La forma canónica es `OK <STEP>[.<SUBGATE>]`, por ejemplo `OK 1`, `OK 9A`, `OK 5.VISUAL`, `OK 14B.IMPL`. La fuente de tokens, subgates y alias es [`flows/gates.json`](../flows/gates.json); la tabla completa generada está en [`flow/gates.md`](flow/gates.md).

- **Alias aceptados:** `gate.py` normaliza formas heredadas como `OK PASO 15` o los alias declarados en `gates.json` (`OK DESIGN SYSTEM` → `OK 5.SYSTEM`, `OK PASO 14B IMPLEMENTAR` → `OK 14B.IMPL`, etc.). Al usuario nunca se le obliga a renombrar lo que escribe; el token canónico queda registrado en `state.yaml`.
- **Validación:** el token debe existir en el manifiesto de la fase, corresponder al paso actual (salvo `--revision` sobre un paso ya aprobado), respetar sus precondiciones (`approved.<paso>`, `state.phase==...`, `all_persisted`, `design_consistency`, `ui_guard`) y, en `14B`, respetar subgates obligatorios como `OK 14B.UI` cuando hay UI.
- **Si el token no llega o es inválido:** `gate.py` termina con código 1 y explica el motivo (paso fuera de orden, subgate inexistente, precondición fallida, etc.). El orquestador no persiste ni avanza; mantiene el paso actual y pide lo que falta.
- **Re-aprobación de un artefacto ya aprobado:** se usa el mismo token con `gate.py --revision --reason "..."`; el paso debe estar ya en `approved_steps`.

## 3. Dónde caen los ficheros

La resolución tiene cuatro saltos, en este orden:

1. **Router:** `openspec/config.yaml` solo contiene la lista `domains`, cada entrada con `domain` y `config_path`. No tiene defaults, reglas ni estado. Si falta `config_path`, se asume `openspec/artifacts/{domain}/config.yaml`.
2. **Directorio del dominio:** es `dirname(config_path)`. Ahí viven siempre `config.yaml`, `state.yaml` y `journal/`; puede estar fuera de `openspec/` (por ejemplo, dentro de un submódulo).
3. **Config del dominio:** declara `schema` y `artifacts_root`. `artifacts_root` es relativo a la raíz del repositorio; vacío significa "el propio directorio del dominio". El schema activo se busca en `openspec/schemas/{schema}/schema.yaml`, luego `.agents/openspec/schemas/{schema}/schema.yaml` y, como último recurso, el seed `.agents/skills/storage/openspec/schemas/{schema}/schema.yaml`.
4. **Schema:** cada artefacto tiene un `id`, un `path` relativo a `artifacts_root`, una `template` y sus `requires` (dependencias entre artefactos). La ruta final es siempre `{artifacts_root}/{path}`, sustituyendo los placeholders del schema (`{{#}}`, `{{Iteration}}`, `{{use-case.name}}`, etc.).

Ejemplos:

- **Caso host normal:** router → `openspec/artifacts/registro-horario/config.yaml` → dominio `openspec/artifacts/registro-horario/` → `artifacts_root: ""` → el artefacto `Vision and Business Case` cae en `openspec/artifacts/registro-horario/02 Requirements/vision.md`.
- **Caso submódulo:** router → `.agents/openspec/artifacts/elven-forge/config.yaml` → dominio `.agents/openspec/artifacts/elven-forge/` → `artifacts_root: ""` → los artefactos caen bajo `.agents/openspec/artifacts/elven-forge/02 Requirements/...`. El router del host apunta a un `config_path` fuera de `openspec/`; los consumidores del submódulo no ven este dominio si su router no lo lista.

Los borradores previos a la aprobación se escriben en `.atl/staging/{domain}/{iteration}/{step}/...` (contrato de staging: [`contracts/staging.md`](../contracts/staging.md)). Nunca se escriben directamente en `openspec/`.

## 4. Estado y recuperación tras compactación

La memoria de un dominio tiene tres niveles separados (convención completa en [`skills/storage/openspec-convention.md`](../skills/storage/openspec-convention.md)):

- **`state.yaml` (memoria de trabajo):** fase, iteración, `current_step`, `approved_steps`, `pending_steps`, `approvals`, `summary` (máximo cinco líneas) y ciclo de vida de cada artefacto (`not_started → in_progress → approved → persisted → refined`). No acumula historial.
- **`journal/{iteration}/` (memoria episódica):** append-only; `index.json` y un JSON por nota de paso o de artefacto con evidencia, decisiones, comandos y rutas de retorno.
- **`artifact-index.json` (memoria semántica derivada):** inventario de artefactos con rutas resueltas, hashes y enlaces al journal. Se regenera con `.agents/scripts/build_index.py`; su ausencia es válida y está ignorado por git.

Recuperación tras compactación o sesión nueva, en este orden:

1. Lee el router `openspec/config.yaml`.
2. Resuelve el dominio de la sesión: `--domain`, `UP_DOMAIN`, pin de sesión (`session_domain.py get`) o el único dominio con `status: in_progress`.
3. Lee `state.yaml` del directorio del dominio y mira `current_step`, `pending_steps`, `approved_steps` y `approvals`.
4. Lee `journal/{iteration}/index.json` y los dos últimos registros; si el índice no existe, se puede reconstruir o leer el directorio directamente.
5. Retoma desde `current_step`. Si un paso necesita el inventario de artefactos, ejecuta `python .agents/scripts/build_index.py --domain <dominio>` y consulta `artifact-index.json`.

El estado se actualiza al empezar cada paso (marcar `current_step` y artefactos `in_progress`), tras cada gate aprobado y tras cada persistencia. El historial nunca se escribe en `state.yaml`.

## 5. Multi-dominio: `--domain`, pin de sesión y `status: paused`

Un repositorio puede tener varios dominios registrados a la vez. La resolución de dominio es:

`--domain` → `UP_DOMAIN` → pin de sesión → el único dominio `in_progress`.

Por eso `--domain` es obligatorio en la práctica cuando hay más de un dominio activo o ninguno fijado: sin él, los scripts abortan con `pass --domain or --state (multiple domains found)` y una pista para ejecutar `session_domain.py set <domain>`. La alternativa recomendada es fijar el dominio una vez por sesión (`python .agents/scripts/session_domain.py set <domain>`); el pin se guarda en `.atl/sessions/<session-id>.domain` o, sin identificador de sesión, en `.atl/active-domain`, de modo que dos sesiones concurrentes no se pisan. Al principio de cada turno conviene declarar el dominio fijado.

`status: paused` significa que el dominio existe y conserva sus artefactos, pero **no se está trabajando en él ahora mismo**. A efectos del resolvedor, cualquier estado distinto de `in_progress` (incluido `paused`) no compite por ser el dominio activo; así se evita la ambigüedad cuando hay varios dominios en el repositorio. La convención de trabajo es mantener como máximo un dominio en `in_progress` y dejar el resto en `paused` (o en su estado de cierre correspondiente). El pin de sesión sigue apuntando al dominio que realmente estás usando.

## 6. Subagentes y protocolo de compact rules

El orquestador (sesión principal) es el único que enruta, actualiza `state.yaml`, valida y registra gates y persiste artefactos. Los subagentes tienen contexto limpio y permisos acotados; el mapeo concreto a OpenCode está en [`adapters/opencode.md`](../adapters/opencode.md) y los roles abstractos en [`contracts/roles.yaml`](../contracts/roles.yaml):

| Subagente | Escribe | No escribe | Responsabilidad |
|---|---|---|---|
| `up-worker` | `.atl/staging/**` | `openspec/**`, código, tests, `.agents/**` | Redacta el borrador del paso y devuelve manifiesto de ficheros, fuentes y preguntas abiertas. No pide gates. |
| `up-test-author` | `.atl/staging/**`, `**/src/test/**` | `**/src/main/**`, `openspec/**`, `.agents/**` | Features de aceptación, step definitions, Test Plan y código de tests; produce evidencia RED. No pide gates. |
| `up-implementer` | `**/src/main/**` | `**/src/test/**`, features, `openspec/**`, `.agents/**` | Implementa código de producción para pasar tests congelados; reporta RED/GREEN. No pide gates. |
| `up-reviewer` | Nada (solo lectura) | Cualquier edición | Evalúa un artefacto contra una rúbrica y devuelve solo JSON con veredicto y evidencia citada. No recibe el razonamiento del orquestador. |

**Protocolo de compact rules:** antes de lanzar un subagente que lea, escriba o revise código, el orquestador resuelve el registro de skills del proyecto una vez por sesión (`.atl/skill-registry.md`, generado por `/up-init`; `agent.md` cita también `.copilot/skills/skill-registry.md` como ruta de registro). Cachea la sección **Compact Rules** y la tabla de triggers de skills de usuario. En cada lanzamiento:

1. Empareja skills por tarea y contexto de código.
2. Copia los bloques de reglas compactas que apliquen en la sección `Project Standards (auto-resolved)` del prompt.
3. Inyecta esas reglas **antes** de las instrucciones específicas de la tarea.

Si no existe registro, el orquestador avisa y continúa sin estándares específicos del proyecto. Los subagentes no leen el registro ni los `SKILL.md`; reciben las reglas ya resueltas y solo las referencias y contratos que necesitan. Para subagentes que no tocan código, el protocolo se aplica igualmente en lo relativo a contratos, plantillas y rúbricas que deban usar.

## 7. Worktrees y submódulo: riesgos de integración

Un worktree es un checkout independiente con su propia rama, pero comparte el mismo `.git`; los cambios sin commitear no viajan entre worktrees. En este repositorio, `.agents/` es un submódulo: cada worktree lo inicializa por separado (`git submodule update --init`) y puede apuntar a un commit distinto del submódulo. Los riesgos prácticos son:

- **Divergencia de `.agents/` y `openspec/`:** cada rama tiene su copia; si varios agentes tocan los mismos flujos, contratos o docs, el conflicto aparece al integrar. Solo el orquestador debe integrar cambios compartidos de `.agents/` y actualizar el pin del submódulo.
- **Router compartido:** `openspec/config.yaml` es global; solo el orquestador lo modifica. Un agente de slice no debe cambiarlo.
- **Estado compartido:** si varios worktrees trabajan el mismo dominio, `state.yaml` es un punto de conflicto. La práctica recomendada es que cada worktree use un `state.worktree.<agente>.yaml` ignorado por git como estado sombra, y que el orquestador reconcilie el `state.yaml` real al integrar.
- **Ficheros compartidos de un dominio:** artefactos únicos (por ejemplo el Plan de iteración o el Design System) pertenecen a un solo responsable; los slices paralelos deben ser disjuntos.
- **Commits:** cada agente termina commiteando en su rama; antes de integrar se verifica que no ha tocado el router ni ficheros fuera de su slice. El orquestador hace merge y reconcilia estado.

Detalle operativo y alternativas descartadas: [`git-worktrees-multi-agent.md`](git-worktrees-multi-agent.md). Submódulo y versionado del framework: [`git-submodules.md`](git-submodules.md).

## 8. Portar a otro CLI: qué es adaptación y qué es flujo

El flujo es agnóstico al runtime: viven en `flows/` (manifiestos y mapas), `steps/` (contratos de paso), `contracts/` (contratos transversales y roles), `rubrics/` y `scripts/`. Un adaptador solo traduce **cómo** se invoca ese flujo en un CLI concreto.

En OpenCode, lo específico del runtime es [`adapters/opencode.md`](../adapters/opencode.md) y los ficheros de `.opencode/agents/*` y `.opencode/commands/*`; los subagentes, permisos y comandos están mapeados ahí. Para portar a otro CLI:

1. Implementa los roles abstractos de [`contracts/roles.yaml`](../contracts/roles.yaml) con los mecanismos del nuevo runtime (sesión orquestadora, subagentes, scripts).
2. Mapea los comandos `/up-init`, `/up-inception`, `/up-elaboration`, `/up-construction` a la sintaxis del nuevo CLI.
3. Conserva el protocolo de contexto y compact rules al lanzar subagentes.
4. **No dupliques ni bifurques** `flows/`, `steps/`, `contracts/`, `rubrics/` ni `scripts/`: si algo del flujo cambia, se cambia en la fuente normativa y todos los adaptadores lo heredan.
5. Verifica la paridad del método con `python .agents/scripts/check_parity.py` y la documentación con `python .agents/scripts/build_docs.py --check`.

El contrato de adaptación de referencia está en [`adapters/opencode.md`](../adapters/opencode.md); el catálogo de skills y su procedencia, en [`reference/skills.md`](reference/skills.md).
