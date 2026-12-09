# D5 — Estado real del cierre

**D5 global sigue abierto y no admitido.** Fecha: 2026-12-09, Europe/Madrid.
Este estado consolida resultados verificables; no crea otro ciclo de adquisición,
no cambia el alcance aprobado y no convierte un piloto en cierre global.

## Avances materiales del corte actual

- [I396](../validation/D5-I396-d2-integration-database.json): PostgreSQL persistente
  solicitado por el usuario, con Compose propio, V1–V11 y catálogo real inspeccionado.
  En la inspección inicial no había fuentes registradas. I401 registra después
  las tres fuentes del lote aprobado en su proyecto reservado.
  No es evidencia sobre otras bases ni sobre autoridad/propiedad externa de Drive.
- [I397](../validation/D5-I397-html-structure-repair.json): seis ambigüedades HTML
  reparadas; 76 pruebas pertinentes pasan y el candidato privado conserva sus datos.
- [I398](../validation/D5-I398-plane-readonly-capabilities.json): proyecto y backlog
  Plane actualizados por lectura. OPTIONS 405 no acredita condiciones de escritura.
- [I399](../validation/D5-I399-atomic-first-import-results.json): importador atómico
  preparado, cinco pruebas unitarias y ocho casos PostgreSQL. El lote real pasa una
  simulación SQL con rollback. En aquel corte el destino quedó sin datos de negocio; I401 aplica el lote después.

- [I400](../validation/D5-I400-full-html-original-verification.json): HTML original
  completo y revisión exacta cotejados con hashes del proveedor. El fragmento
  revisado está incluido literalmente; no se altera el pin ni el ámbito del candidato.

- [I401](../validation/D5-I401-approved-D2-import.json): el usuario aprueba el lote
  privado sólo para D2; COMMIT confirmado y estado persistido verificado en nuevas
  conexiones. Tres fuentes, seis requisitos, siete vínculos y seis intenciones
  bloqueadas. Plane no recibe solicitudes y los contadores de capacidad siguen en cero.

- [I402](D5-I402-BLOCKED-PLANE-HANDOFF-REVIEW.md): seis intenciones cotejadas
  íntegramente con D2 y reconstruidas desde requisitos/fuentes y destino independiente.
  Handoff coherente sin hallazgos nuevos en ese alcance, con cero intentos permitidos.
  No se verifica capacidad remota ni se amplía la aprobación I401.

- [I403](D5-I403-PLANE-REMOTE-GUARANTEES-VERIFICATION.md): preparados RG01–RG05
  con evidencia y criterios concretos, ligados al handoff y sin ejecución. La carrera
  documentada del upsert v2 impide usarlo como prueba automática de creación atómica.
  Todas las garantías remotas siguen pendientes y el presupuesto de intentos es cero.

- [I404](D5-I404-PLANE-READONLY-CLOSURE-BOUNDARY.md): ocho GET, siete respuestas
  conservadas; versión declarada 1.4.2, proyecto/backlog y campos de lectura cotejados.
  Ninguna garantía remota obtiene PASS. El código oficial candidato señala riesgos
  que requieren evidencia adicional; se registra la frontera de cierre real, sin envíos.

- [I405–I406](D5-I406-SYNTHETIC-PLANE-FINDINGS.md): excepción autorizada sólo
  para fixtures. Dos POST concurrentes devolvieron 201/409, sin demostrar unicidad
  universal. Un fixture distinto aceptó las dos escrituras con condiciones HTTP
  obsoletas probadas, confirmadas por GET. Quedan dos fixtures; cero envíos reales.
  D2 y configuración siguen intactos. El wrapper HTML observado se clasifica fuera
  de línea sin modificar el mapping aprobado ni admitir RG02 globalmente.

- [I407](D5-I407-PLANE-CONCURRENCY-SOLUTION.md): candidata PCC407-SERVER-TX-01
  con unicidad remota persistente, revisión exigida a todos los escritores, recibo
  atómico y outbox. Define unidades B1–B5 y doce pruebas pendientes. Es diseño sin
  implementar/desplegar; no repara retrospectivamente I406 ni admite G03 o D5.

- [I408](D5-I408-PCC407-CONCURRENCY-RECOVERY-REVIEW.md): REQUEST_CHANGES para
  PCC407-SERVER-TX-01. F407-01 exige cerrar el orden/finalización de recibos;
  F407-02, la representación estable del token. Se conserva la dirección del
  diseño, sin dar por implementadas sus garantías ni ejecutar los doce casos.

- [I409](D5-I409-PCC407-02-RECEIPTS-AND-TOKENS.md): PCC407-02 precisa el orden
  y terminalización de recibos y aporta núcleo local de token con siete tests.
  Distingue token de aplicación de ETag HTTP. No implementa persistencia remota,
  no verifica todos los escritores y no habilita ninguna intención real.

- [I410](D5-I410-PCC407-02-SCOPED-REVIEW.md): reparaciones confirmadas en sus
  límites de especificación/núcleo local, sin nuevos hallazgos. Falta integrar y
  comprobar el backend real. El usuario confirma que administra Plane; está
  pendiente identificar su vía de administración, sin solicitar credenciales.

- [I411](D5-I411-PLANE-ACTUAL-CONSTRAINTS.md): catálogo real PostgreSQL 16.16
  leído en READ ONLY. `issues` sólo tiene unicidad por ID; no hay triggers de
  usuario en las cinco tablas examinadas y el rol de aplicación las posee.
  Se identifican 22 tablas referenciantes contando la autorreferencia. No se
  altera el servidor ni se declara completo el binding o la cobertura de escritores.

- [I412](../../dev/d5/plane_patch/README.md): candidata de capa SQL
  PCC407-DB-CANDIDATE-01 preparada, con [resultado](../validation/D5-I412-plane-database-patch.json)
  de 13 pruebas en PostgreSQL 16.15 aislado. Aporta unicidad, guardas de escritura,
  revisión, recibos y outbox. No se instala; faltan adaptador nativo/HTTP, backfill
  revisado, compatibilidad de escritores y ensayo sobre el backend exacto 16.16.

- [I413](D5-I413-PCC407-DB-CANDIDATE-01-REVIEW.md): REQUEST_CHANGES para la
  candidata SQL. F412-01 reproduce identidades persistidas tras rechazo; F412-02,
  restauraciones no protegidas bloqueadas; F412-03, un test de permisos que no
  detecta un grant incorrecto. Tres contraejemplos locales, sin modificar la candidata.

- [I414](../../dev/d5/plane_patch/CANDIDATE-02.md): PCC407-DB-CANDIDATE-02
  preparada para resolver F412-01–03, con 29 pruebas locales sin expectedFailure.
  Distingue reserva pendiente de identidad consolidada, limita tombstones al
  ámbito protegido y fortalece el test de permisos. Añade cierre diferido para
  referencias a padres tardíos. No se instala; conserva las barreras de integración
  nativa, backfill, compatibilidad, capacidad y ensayo sobre el backend exacto.

El lote aprobado e importado contiene un proyecto PAUSED, prioridad P2, deferral deshabilitado,
tres fuentes, seis requisitos DRAFT, siete vínculos y seis intenciones BLOCKED_REVIEW.
El JSON completo y la aprobación explícita, el recibo y la verificación están fuera
de Git. La autorización del usuario es la fuente de aprobación; el hash vincula el
lote exacto y no confiere autoridad por sí mismo. Se satisface la revisión local
pendiente de [I394](D5-I394-CANDIDATE-03-REVIEW.md) sólo para este lote; no se adopta
un perfil global ni se aceptan gates de prelaunch o E01–E05 por esa aprobación.

## Qué impide afirmar cierre global

| Criterio de [I21](D5-I21-SCOPE-AUDIT.md) | Evidencia actual y obligación pendiente |
|---|---|
| G01: formatos/routing | Perfiles experimentales acotados; no aceptación del formato Gentle-AI/routing completo |
| G02: Drive incremental/procedencia | Original HTML completo y revisión cotejados en I400; el plan conserva el fragmento anterior. Faltan retención/garantías de revisión y ciclo incremental aceptado |
| G03: Plane sincronización/conflictos | I406 confirma que las dos condiciones HTTP probadas no impiden la escritura obsoleta. La muestra 201/409 de I405 no demuestra unicidad universal; falta recuperación de incertidumbre. El YAML conserva sólo lectura y las seis intenciones bloqueadas |
| G04: proveedores/capacidad real | Hay pruebas LiteLLM previas; no prueban cuotas comerciales, contratos de servicio ni adaptadores automáticos Claude/Codex de suscripción |
| G05: extracción/grooming | Seis requisitos DRAFT aprobados e importados en D2; falta el pipeline completo aceptado de requisitos/épicas/tareas |
| G06: aceptación integrada | No se ha aceptado el conjunto global ni una reducción de alcance; no se elimina un requisito para declarar cierre |
| G07: ciclo integrado real | Tramo Drive→extracción→D2 comprometido para el lote acotado. Plane sigue bloqueado por instrucción expresa; falta el ciclo completo con sus condiciones |

I122/PJC115-R2 conservan la no admisión; la base nueva no resuelve sus garantías de
heap/CPU/900 segundos ni acepta E01–E05 o los gates de prelaunch. No se han ejecutado
sus componentes ni cambiado sus límites. D1–D4 y sus evidencias históricas conservan
sus propios perímetros.

El efecto local autorizado está completado. Se puede verificar otra vez mediante
el auditor de sólo lectura, sin repetir la importación. El handoff privado conserva
seis intenciones y cero intentos permitidos hacia Plane. La prohibición de envío
sigue vigente; no se solicita ni se infiere su levantamiento. El cierre global
permanece pendiente de las obligaciones de la tabla, sin otro ciclo documental.

Las pruebas sintéticas posteriores no levantan esa prohibición para producto.
No se repetirá la misma prueba como sustituto de una reparación: hace falta una
garantía exigible de creación única/actualización condicionada en destino, o una
decisión explícita sobre otro alcance. No se cambia configuración ni se reduce el
alcance unilateralmente para presentar D5 como cerrado.
