# I407 — Candidata de concurrencia transaccional para Plane

**PCC407-SERVER-TX-01 prepara la reparación en el servidor Plane. No está
implementada ni desplegada.** Resuelve por diseño los caminos de creación y
actualización que I405–I406 dejaron sin garantía. Las seis intenciones continúan
BLOCKED_REVIEW y D5/I122/PJC115-R2/E01–E05 no admitidos.

Fecha: 2026-12-09, Europe/Madrid. [Contrato candidato](../../testing/D5/PLANE-CONCURRENCY-CANDIDATE-I407.json)
· [Evidencia I406](D5-I406-SYNTHETIC-PLANE-FINDINGS.md)
· [Estado global](D5-CLOSURE-STATUS.md).

## Decisión y límite de entrega

Se propone una extensión del backend y esquema de Plane, en su misma base y
transacción. Un proxy que haga GET/PATCH contra la API actual no puede imponer esta
garantía frente a otros escritores. D2 conserva su outbox bloqueado y no sustituye
al registro transaccional remoto. No se instala un servicio, migración o ruta nueva
en I407; no se cambia YAML, Compose, permisos, cuotas o configuración.

El [POST oficial candidato](https://github.com/makeplane/plane/blob/5f7d92784c403f76284f0f16718f320221dc7fec/apps/api/plane/api/views/issue.py#L449)
comprueba existencia antes de guardar y encola actividades tras guardar. Es un
punto de adaptación, no prueba de los bytes desplegados. La propuesta debe
vincularse al build real antes de preparar un parche instalable. No se aplica SQL
contra tablas supuestas ni se modifica el fork oficial en este repositorio.

## Cuatro cambios inseparables

| Cambio propuesto | Invariante exigida |
|---|---|
| Registro de creación remoto | Una identidad externa completa pertenece siempre a un único recurso, incluso archivado o eliminado lógicamente |
| Revisión monotónica del agregado | Toda mutación relevante incrementa la revisión; el servidor compara la revisión esperada mientras mantiene el bloqueo de la fila |
| Recibo por operación | Solicitud exacta, resultado, ID y revisión quedan comprometidos con el efecto; perder la respuesta no obliga a crear de nuevo |
| Outbox remoto transaccional | Sólo el ganador inserta eventos; ninguna tarea o notificación sale antes del commit |

Las [constraints únicas](https://www.postgresql.org/docs/18/ddl-constraints.html)
y los [bloqueos de fila](https://www.postgresql.org/docs/18/explicit-locking.html)
son los mecanismos PostgreSQL propuestos. Esas referencias explican primitivas;
no identifican la versión ni las constraints del servidor privado.

## Datos y ámbito exactos del contrato

K = `(workspace_uuid, project_uuid, external_source, external_id)`. No usar el slug
mutable como identidad. Las dos cadenas externas son no vacías, inmutables y se
comparan literalmente, sin case folding ni recorte implícito. Un índice único con
comparación determinista equivalente a bytes debe cubrir K en **todas** las filas
correlacionadas, sin excluir archivadas o borradas lógicamente. Los registros sin
pareja externa completa quedan fuera; parejas incompletas se rechazan.

El esquema candidato requiere estas relaciones; nombres lógicos, no DDL instalable:

| Relación | Claves y contenido obligatorio |
|---|---|
| `creation_identity` | PK K; UNIQUE remote_id; solicitud canónica inicial, digest, recibo inicial y tombstone; sin TTL ni borrado/reasignación |
| `operation_receipt` | PK `(workspace_uuid, project_uuid, operation_uuid)`; actor, contrato, método, destino, revisión esperada y solicitud canónica; resultado terminal y revisión resultante |
| Recurso Plane | ID existente; revision BIGINT positiva, sin wrap/reset; identidad K protegida y pertenencia al proyecto validada |
| `mutation_outbox` | PK event_uuid; UNIQUE `(operation_uuid, event_kind)` dentro del namespace; payload y estado de entrega durable |

El digest acelera la comparación; también se cotejan los bytes canónicos completos.
Canon versión `pcc407-json-v1`: UTF-8, claves JSON ordenadas, sin espacios de
separación, caracteres Unicode literales (`ensure_ascii=false`), sin floats/NaN ni
claves duplicadas; tipos y campos permitidos se validan
antes de serializar. No normaliza Unicode ni HTML. Incluye versión de contrato,
método, namespace, destino/K, actor, revisión esperada y cuerpo. La solicitud de
creación conserva exactamente los cinco campos aprobados, sin reemplazar su hash.
La respuesta registra aparte los campos efectivamente guardados y sus defaults.

La revisión es del agregado completo: recurso, relaciones editables como labels y
assignees, estado, ubicación y ciclo de vida. No basta incrementar `updated_at`.
Las actividades append-only no editan ese agregado. Cualquier otro cambio se trata
como mutación hasta demostrar que no afecta su representación o sincronización.

## API candidata y semántica de resultados

Namespace propuesto: `/api/integrations/pcc407/v1/`, todavía inexistente.
El namespace real del workspace/proyecto se resuelve y autoriza en cada petición.

| Operación lógica | Resultado requerido |
|---|---|
| CREATE con operation_uuid y K | 201 al crear; mismo K y solicitud inicial idéntica devuelve 200 con recibo inicial, sin otra creación |
| PATCH de remote_id con If-Match exacto | 200 con revisión nueva; falta revisión: 428; token inválido: 400; revisión obsoleta: 412 |
| Reutilizar operation_uuid con solicitud distinta | 409 sin efecto; nunca sobrescribir el recibo anterior |
| CREATE mismo K con payload inicial diferente | 409 sin actualizar el recurso; una actualización exige otra operación y revisión |
| GET de recurso | Representación y revisión obtenidas del mismo snapshot; token fuerte ligado a contrato, namespace, ID y revisión |
| GET de recibo por operation_uuid o identidad K | Lectura autoritativa del registro remoto, con permisos actuales; recibo histórico separado del estado actual |

Token candidato: una cadena entre comillas `"pcc407-v1-<sha256>"`, calculada sobre
la representación canónica, namespace, remote_id, revisión y versión de contrato.
El GET usa un snapshot consistente del agregado; el PATCH recalcula el token bajo
lock y exige igualdad completa. La representación versionada excluye metadatos
volátiles de la petición. El token incluye el contenido, no sólo un contador.
Se devuelve en ETag, y sólo la ruta nueva garantiza su comparación atómica.

Un token de otro recurso/namespace se rechaza; no se interpreta como revisión
válida por compartir el entero. No aceptar `If-Match: *`, listas o timestamps como
sustitutos de una revisión exacta. La ruta nueva debe validar un único token fuerte;
los tokens no reemplazan autenticación ni autorización.

Una repetición exacta de una operación ya comprometida devuelve su recibo histórico,
incluso si la revisión actual avanzó. No afirma que ese estado siga vigente. Se
autoriza al actor actual antes de revelar el recibo. Una lectura vacía, un timeout,
429 o 5xx mantienen UNKNOWN: pueden coexistir con una transacción en curso. El
cliente concilia por operation_uuid; no cambia de UUID ni reenvía automáticamente.

## Algoritmo transaccional obligatorio

Una mutación afecta a un único recurso. Usar siempre el orden de bloqueo
`operation_receipt → creation_identity → recurso`; los lotes quedan fuera de v1.

1. Autenticar, autorizar y validar el contrato. Abrir la transacción. Insertar el
   operation_uuid mediante una constraint única; ante conflicto esperar al ganador
   y leer su recibo con bloqueo. Solicitud idéntica: devolverlo; distinta: 409.
2. CREATE: reservar K con constraint única, dentro de la misma transacción. Si otro
   escritor ganó, comparar solicitud inicial y devolver recibo o conflicto. El
   ganador crea el recurso usando el serializer validado, fija revision=1 y liga K.
   No comprometer una reserva incompleta; la referencia y el recibo deben quedar
   completos al commit mediante constraints diferidas o una función equivalente.
3. PATCH: bloquear identidad y recurso con `SELECT … FOR UPDATE`, leer la revisión
   **después** de adquirir el lock y comparar el token exacto. Si no coincide,
   guardar rechazo terminal 412 sin tocar el agregado. Si coincide, aplicar sólo
   campos aprobados, preservar los demás e incrementar una sola vez la revisión.
4. Guardar resultado terminal y representación resultante en el recibo. Insertar
   el evento outbox sólo si hubo cambio. Commit conjunto; responder después.
   Ante excepción/deadlock todo revierte, sin efectos externos ni retry oculto.

Conflictos y replays no generan eventos de creación/actualización. La entrega del
outbox puede ser al menos una vez: el consumidor deduplica event_uuid de forma
durable. No se promete entrega externa exactamente una vez por tener un outbox.
Timeouts de lock deben ser acotados en una implementación futura y su respuesta
no debe afirmar NO_EFFECT salvo recibo terminal que lo demuestre.

## Evitar que otro escritor eluda la revisión

El parche debe cubrir v1/v2, UI, bulk, imports, tareas de fondo, administración y
SQL de mantenimiento. Para recursos protegidos, los caminos antiguos sin revisión
devuelven 428; no reciben automáticamente la última revisión del servidor. La UI
conserva la revisión que leyó; las tareas calculan su cambio sobre un snapshot
versionado y lo vuelven a revisar si reciben 412.

Triggers/constraints impiden saltarse identidad, incremento de revisión y registro
de la mutación. El rol normal no puede desactivar triggers ni escribir directamente
las tablas protegidas: debe usar la función transaccional revisada. Un parámetro
de sesión libremente escribible no es una frontera de autorización. Toda relación
del agregado participa en esa misma función y bloqueo; SQL privilegiado queda fuera
de servicio durante mantenimiento y exige recualificación posterior.

Archivar/restaurar son mutaciones condicionadas. No se permite mover K ni hard
delete de un recurso protegido; el borrado se representa como tombstone y conserva
ID, identidad y recibos. CREATE posterior contra tombstone devuelve 410, nunca
recrea. Repetir la operación CREATE original puede devolver su recibo histórico
con indicación de tombstone, sin afirmar que el recurso siga activo.

No se vacía el registro por una política de retención sin un cambio de contrato.
Su almacenamiento/crecimiento y permisos deben aceptarse antes del despliegue;
esta propuesta no asigna capacidad ni cambia las cuotas actuales.

## Trabajo de implementación y comprobación posterior

| Unidad concreta | Entregable y condición de parada |
|---|---|
| B1: vincular backend real | Build, esquema y todas las rutas escritoras cotejados con el código que se vaya a parchear; no asumir equivalencia por declarar 1.4.2 |
| B2: migración candidata | Inventario de correlaciones existentes y duplicados; constraints, revisión, recibos y outbox; detenerse ante duplicados, sin elegir una fila arbitraria |
| B3: backend y escritores | Servicio transaccional, API nueva, UI/background adaptados, guardas DB y consumidores deduplicables; cero efectos antes de commit |
| B4: ensayo aislado | Dos conexiones/procesos independientes, failpoints y verificación DB; matriz T01–T12 del contrato; ningún resultado de modelo local cuenta como evidencia remota |
| B5: revisión de despliegue | Parche/migraciones exactos, compatibilidad, backup, rollback y coste revisados; aplicar requiere autorización posterior porque cambia el servidor |

El corte de migración debe impedir escrituras mientras se validan/backfillean
identidades y revisiones. Nunca borrar o fusionar duplicados automáticamente. Una
activación parcial con un escritor sin adaptar falla la revisión. Para retirar el
parche tras usarlo, detener escrituras y preservar/exportar registros y tombstones;
volver sin más a PATCH incondicional reabriría la carrera. No hay rollback destructivo
automático de tablas ni autorización para borrar los fixtures de I405–I406.

## Dictamen y verificación de I407

I407 entrega el diseño de reparación y escenarios para un futuro harness,
sin código de red, migración instalada o simulación presentada como implementación.
La revisión mecánica coteja doce casos únicos, cobertura RG03/RG04/RG05, restricciones
de ejecución, JSON, enlaces y whitespace. No hace falta ejecutar producto o suites
históricas para validar estos documentos. El resultado se registra en
[I407](../validation/D5-I407-concurrency-proposal-review.json).

La siguiente acción material es B1–B3 sobre el backend real, antes de otro ensayo
de las mismas cabeceras ignoradas. Preparar ese parche no concede permiso para
instalarlo ni habilita el dispatch. G01/G02/G04/G05/G06/G07 mantienen sus brechas;
PCC407 por sí sola tampoco cierra G03 o D5. Retirar estos documentos y su enlace
no revierte ni requiere compensar efectos remotos: I407 no realizó ninguno.
