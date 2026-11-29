# I303 — IPD06 candidato: acción documental y límites de intentos

**Reglas candidatas IPD06 preparadas; ningún endpoint aprobado, grant o intento realizado. No admisión mantenida.** Se concreta una tentativa por endpoint único de una lista finita explícitamente aprobada, sólo nota y ocho archivos exactos I289, con tratamiento condicionado de incertidumbre/parcial/fallo/expiración. No se crea motor de envío, contador operacional, scheduler, canal o servicio. IPD06 sigue MISSING_NOT_REVIEWED_NOT_GRANTED; IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha: 2026-11-29, Europe/Madrid. Base: `60bf6dfb608460cc0b7731848350dff4542cee75`.

El [candidato estructurado](../validation/D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json) conserva ficha IPD06 del [plan I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), acción/límites de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y continuidad [I302](D5-I302-I301-IPD05-PAYLOAD-INTEGRITY-AUTHORIZATION-REVIEW.md). El [control](../validation/D5-I303-preparation-check.json) y el [sello](../validation/D5-I303-integrity.json) fijan fuentes y estado negativo.

## Scope propuesto y dependencias

| Elemento | Base disponible o material genuino requerido | Estado |
|---|---|---|
| IPD03 destinatarios | Mapping humano/aliases/función/contacto genuino con fuentes | I297/I298 son candidata/revisión documentales, sin aprobación o facultad genuina |
| IPD04 canal/endpoints | Lista finita exacta propuesta de endpoints únicos/canal/custodio/uso y restricciones | I299/I300 no eligen/provisionan o aprueban canal/endpoints ni prueban cabida |
| IPD05 payload | Nota exacta 2505 bytes y ocho archivos 839704 bytes, reconciliados localmente | I301/I302 fijan disponibilidad/integridad; no review genuina/grant/capacidad |
| IPD06 acción | Una tentativa por endpoint único explícitamente aprobado, sólo payload exacto y ámbito cerrado | Regla candidata, sin lista o acción aprobadas |
| IPD09 decisión | Actor competente bajo facultad propia y decisión conjunta exacta con todos los materiales/reglas requeridos | Pendiente; preparar material no exige grant previo de sí mismo |

Las tres dependencias materiales IPD03/IPD04/IPD05 se fijan íntegramente por fuentes/pointers, con candidatas/revisiones respectivas. Actual_genuine_review_or_binding_approval null y binding_satisfied=false; sólo IPD05 tiene disponibilidad de bytes local indicada, sin usarla como aprobación. Facultades IPD01/operador IPD02 y vigencia/denegaciones/cambios/trace/faltantes mantienen sus exigencias propias en la decisión final, sin añadir dependencias de aprobación al mero reporte de una pista legítima.

La nota y ocho archivos conservan IDs/paths/bytes/digests I289, total bruto 842209 con repetición contada. No se cambia payload, añade archivo/destinatario/canal, split/exporta/comprime/deduplica o modifica cuota/reserva para hacerlo caber. Bytes locales no son encoding/envelope/expansión/count/tipos/restricciones de transporte/Reader/coste global/capacidad/servicio/900 segundos o garantía de entrega.

## Una tentativa por endpoint, no un total inventado

El máximo propuesto es **una tentativa por cada endpoint único que se apruebe explícitamente** en una lista finita exacta. No es una tentativa por humano/alias, ni una tentativa total, ni un permiso ilimitado de fanout. Hoy lista aprobada, número de endpoints únicos y techo total de intentos aprobados son null: no se inventa uno o cero como total a partir de plantilla vacía. Intentos realmente realizados: cero.

El formulario por endpoint mantiene destinatario/fuente, endpoint/canal exactos, igualdad de aliases/endpoint fundada en fuentes, custodio/uso, operador/emisor/facultad, validez/constraints/approval/outcome null; límite candidato uno y fuente de payload fijada. No hay filas reales de mappings aprobados o registros de intento instanciados. Igualdad de endpoints necesita fuentes genuinas; aliases/strings/personas no se deduplican por suposición.

No hay retry/followup/forward automático, destinatario/canal/payload adicional o fetch de respuestas. Tampoco se asume que reintentos internos del proveedor/transporte sean gratis o queden fuera del ámbito de una tentativa. Este documento no define/implementa la semántica de un transporte desconocido: ambigüedades de unidad de intento, identidad de endpoint o restricciones requeridas mantienen gap y difieren entrega hasta fuentes y decisión exacta propias, sin probes/servicios/configuración/cuotas para resolverlas. Una regla máxima no demuestra atomicidad/durabilidad/transporte.

## Ocho situaciones descritas, ningún evento real

| Situación futura | Frontera requerida |
|---|---|
| Sin grant genuino o scope finito exacto | No actuar; preservar gaps/no concedido/no enviado. Preparación no necesita grant previo, acción positiva sí |
| Intento autorizado futuro conocido como completado | Sólo outcome real bajo autoridad propia; sin seguimiento/forward/fetch/nuevo intento por éxito. Acuse no prueba autoridad/autenticidad/intake/aceptación |
| Incierto | Parar más acciones; no presumir no entrega/reset del contador. Decisión propia nueva exacta antes de otro intento |
| Parcial | Sin completar fragmentos/reenvío de ficheros restantes/otro endpoint automático. Scope cambiado requiere refijación/review y decisión nueva |
| Fallido | Sin retry automático o derecho sobrante supuesto; preservar fallo/desconocimientos reales y requerir decisión nueva exacta |
| Expirado | Sin extensión/reuso/retry de facultad vencida; vigencia genuina y decisión propia nueva antes de actuar |
| Scope/fuente cambiados | Invalidar nota/archivos/actores/destinatarios/canal/endpoint/custodio/scope/validez afectados; refijar/revisar/decidir, sin transferencia/rebind |
| Igualdad de endpoint/unidad de intento ambiguas | Diferir hasta fuente/scope/semántica exactos propios; no dedup por string o asumir retries/atomicidad/servicio |

Cada fila tiene evento/decisión null y action_or_retry_authorized=false. **Exigir decisión nueva no concede esa decisión, autoriza automáticamente retry o reutiliza el grant anterior.** No se registra un outcome de proveedor inventado, fecha, fallo o recibo. La ausencia de rechazo no es aprobación; decisiones/rechazos/aplazamientos genuinos necesitan actor/cuerpo/razón propios.

IPD11 conserva regla/autoridad de trace antes de decisión y evento real sólo después de entrega genuinamente autorizada y realizada. Outcome/recibo/tiempo siguen null y no son requisitos del primer grant/entrada-prelaunch. IPD12 mantiene faltantes realmente exigidos antes de decidir sin convertir el evento futuro no debido en evidencia previa. No se ejecuta la entrega para completar esta preparación.

## Cinco pasos futuros y review genuina

1. Conservar nota/ocho archivos exactos y regla original como scope candidato; bytes conocidos no aprueban destinatarios/canal/acción.
2. Si llegan legítimamente fuentes genuinas de destinatario/endpoints/canal/custodio/uso, mapear acciones propuestas con fuentes/desconocimientos, sin grant previo para preparar o lookup/contacto/probe para obtenerlo.
3. Conservar igualdad de endpoints/unidad de intento/restricciones fundadas en fuentes; no ocultar retries internos, inferir counts de aliases o tratar unknown requerido como satisfecho.
4. Sólo actor genuino competente bajo autoridad propia revisará scope cerrado finito, operador/facultad/destinatarios/canal/payload/validez/denegaciones/incertidumbre y fuentes/razones; IPD09 conserva aprobación conjunta de endpoints/acción. Mismo asistente/check/PASS no es esa review, independencia de actor o aceptación R08.
5. Conservar originales/gaps/cambios e invalidación de afectados A01–A08 antes de avanzar, sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación o rebind. Sólo outcome posterior realmente autorizado/realizado podrá anotarse bajo autoridad propia; nunca auto-dispatch/retry/followup/fetch desde este plan.

Cinco performed=false/resultados null. Formulario de review con actor/facultad/razones/cuerpo/provenance null y fuentes revisadas vacías. Cinco listas reales de mappings/reviews/decisiones/intentos/outcomes-recibos vacías. Lista/mapping/actor/facultad/validez/review/evento reales null, IPD06_satisfied/I291_unit_performed_or_completed/IPD09_grant/envíos falsos, intentos cero, SD01 activo. No se fabrica endpoint/persona/fuente/permiso/evento para cerrar el ámbito.

Se conservan catorce exclusiones/preparadores aplicables, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02. Preparar o aportar contexto/referencia/custodio/gap legítimos no requiere DB01/IPD/solicitud ya aprobados; no se añade lote/RT/gate/fase de aceptación. Una acción positiva necesita facultad/actor/destinatarios/canal/scope/validez/decisión propios plenamente vinculados, no autorización genérica de huecos.

## No admisión preservada

No se crea motor de envío/contador/scheduler/backend ni se selecciona/provisiona canal/endpoint/custodio/servicio o accede a credenciales. Búsqueda/contacto/lookup/fetch/acceso privado/verificación adicional necesitan autoridad independiente y ámbito exacto propios de actor/fuente/canal/finalidad/datos/costes/acceso; no se autorizan/realizan. Material privado/personal futuro exige custodia/revisión de contenido/publicación propias, sin auto-commit; sin credenciales/cuerpos privados/conversaciones/logs publicados o nuevo Reader input/ledger/custodia intrínseca/binding activo. Claims/hash bruto/recalculado/canónico/firma se separan de autenticidad/identidad/facultad/currentness/independencia/aceptación; no se verifica evidencia genuina o codec/crypto/firma/keygen de protocolo.

IPD06 no satisface IPD03/04/05/IPD09/otros bindings/DB01–DB12 de I277, nomina/enrola EA/R06/R08/adopta scope, concede intake/verificación/aceptación, acepta RT01/full A01 o habilita RQ02. Se conservan namespace/decisiones/listas vacías I289, paquete I285 vacío/fichas I287/seis pasos/ocho HC y reentrada original. Cinco campos de contexto no sustituyen cinco grupos DB01 genuinos; RT02–RT05/criterios/entregables/salidas originales A01 y reviews genuinas R06/R08 siguen exigidos. No recibido no es declaración UNKNOWN/NOT_AVAILABLE; cero actividad no es inventario externo cero.

Dieciocho fronteras críticas intactas. Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o prueba de recursos/900 segundos. CE12/recibo privado siguen diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no son nuevos requisitos entrada/prelaunch, claim no es su propia precondición y no hay retry gratuito. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. A01–A08, treinta gates y E01–E05 pendientes, sin cambios de cuotas/reservas/capture_inputs/bindings activos/autoridad/destinos/certificado.

## Comprobación y publicación

```text
python3 docs/validation/D5-I303-audit.py
PASS_STATIC_SOURCE_ONLY_IPD06_ACTION_ATTEMPT_LIMITS_CANDIDATE_PREPARED_NO_APPROVED_ENDPOINTS_GRANT_OR_ATTEMPTS_NOT_ADMITTED
```

La comprobación fija 1320 entradas contra blobs del commit base, preserva 1005 archivos publicados y rechaza 40 mutaciones documentales. Comprueba tres dependencias, acción cerrada/per-endpoint, ocho reglas condicionadas, cinco pasos futuros y estado sin intentos/grants/eventos. Compara contrato preparado/fuentes heredadas; no es revisión semántica independiente o genuina competente de autoridad. No importa ni repite auditorías históricas.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I303. No es PASS global o escáner exhaustivo; históricos intactos, sin copiar valores coincidentes. Se revisa el diff preparado.

Harness de runtime: **N/A**. Sólo JSON/Git/hashes/mutaciones documentales propios e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/qualificación/E06, codec/crypto positivos/firma/keygen/enrollment, contacto/fetch/servicios/acceso privado, provisión/configuración/probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart. Sin inspección/limpieza de dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única con exceso de 400 líneas declarado por límites/acción/dependencias/incertidumbre, fuentes/pins/preservación y controles; sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I303-IPD06-ACTION-ATTEMPT-LIMITS.md`
- `docs/validation/D5-I303-IPD06-ACTION-ATTEMPT-LIMITS-CANDIDATE.json`
- `docs/validation/D5-I303-preparation-check.json`
- `docs/validation/D5-I303-audit.py`
- `docs/validation/D5-I303-integrity.json`

Commit y push publican reglas candidatas; no aprueban endpoints/acción, conceden retry, ejecutan entrega, registran outcome/recibo o cierran IPD06/IP01/DB01/D5.
