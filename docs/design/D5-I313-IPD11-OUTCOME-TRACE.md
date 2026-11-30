# I313 — IPD11 candidato: regla de trazabilidad y resultado diferido

**Regla candidata de trace/incertidumbre preparada; ningún resultado, evento o recibo real creado. No admisión mantenida.** Antes de una decisión positiva IPD09 deben poder revisarse regla y autoridad/ámbito propios de trazabilidad; sólo después de una entrega futura genuinamente autorizada y realizada puede anotarse un resultado real bajo autoridad propia. IPD11 sigue MISSING_NOT_REVIEWED_NOT_GRANTED; IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-11-30, Europe/Madrid. Base: `a77b8dafb22f06575ffe3967fcfb70b9c2bb21f8`. Fecha de preparación, no timestamp de entrega/outcome o prueba de vigencia.

English: IPD11 predecision trace and uncertainty rule candidate prepared. Actual outcome, delivery ID/time, receipt and context return remain null and deferred until a separately genuinely authorized and performed future delivery; no grant, annotation or admission is created.

El [candidato estructurado](../validation/D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json) conserva IPD11 de [I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), el requisito original de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y la continuidad de [I312](D5-I312-I311-IPD10-CHANGE-CONTROL-INVALIDATION-REVIEW.md). El [control](../validation/D5-I313-preparation-check.json) y el [sello](../validation/D5-I313-integrity.json) fijan fuentes y preservación. Cero dependencias materiales I291; sin grant IPD09, entrega o evento previos para preparar esta regla.

## Regla antes de decidir; evento sólo después de entregar

La separación I291 se conserva íntegra por fuente, no sustituye el requisito original I289:

| Momento condicional | Exigible o diferido |
|---|---|
| Preparación actual | Sólo regla candidata de anotación genuina futura, autoridad/ámbito/custodia/provenance e incertidumbre, sin datos reales o permiso |
| Antes de decisión positiva IPD09 | Regla/autoridad/ámbito propios de trace deben poder revisarse competentemente y quedar vinculados; ausencia de esos requisitos mantiene pendiente |
| Primera autorización | No necesita outcome, recibo, ID, timestamp o retorno de contexto de una entrega futura aún no realizada. Tampoco son requisitos nuevos de preparación, dependencias o entrada/prelaunch |
| Después de entrega futura separadamente autorizada y realizada | Sólo hecho real soportado por fuentes, bajo autoridad propia de anotación y límites genuinos. Esta preparación no entrega ni anota ese hecho |

IPD12 no convierte evento aún no debido en faltante previo del primer grant ni elimina regla/autoridad de trace o bindings realmente exigidos. La falta de evento no bloquea por sí misma la primera decisión si la regla está debidamente vinculada; hoy la review/facultad propias siguen sin aportarse. No se fabrica entrega para rellenar el formulario ni se exige outcome para conceder el permiso que la haría posible.

## Seis fichas de regla previa

| Ficha | Ámbito candidato y límite |
|---|---|
| R01 autoridad/custodia | Facultad propia exacta para anotar, custodio/operador legítimos y base de fuente/procedencia/custodia/contenido/acceso. Sin asignar actor, storage/backend/ledger o custodia intrínseca |
| R02 mismo scope exacto | Relación con nota/ocho archivos, actor/operador/destinatario/endpoint único/canal/custodio/acción/vigencia y decisión/dispatch genuinos; sólo entrega posterior autorizada y realizada soporta outcome real |
| R03 fuentes de hechos/provenance | Material de resultado realmente aportado bajo base propia, cuerpo/referencia/locator/bytes/digest/claims/procedencia y tiempo/ID fundados en fuentes si están disponibles; desconocido sigue desconocido, sin fecha host o consulta automática al proveedor |
| R04 incertidumbre/límites | Conservar incierto/parcial/fallido/expirado/conflicto como tal, sin éxito/no entrega presumidos, replay/retry gratis, reset de conteos o followup/forward/fetch automático. Nueva decisión exacta propia antes de otra acción; exigirla no la concede |
| R05 hecho frente a autoridad/aceptación | Acuse/transporte/anotación/integridad bruta no prueban autoridad, autenticidad, recibo operacional, intake, contexto verificado o aceptación. Sin garantía de atomicidad/durabilidad/transporte/ledger |
| R06 review previa/separación | Review competente propia de regla/facultad/ámbito antes de IPD09 positivo, evento real sólo después de entrega futura autorizada y realizada; sin nueva condición de entrada/prelaunch |

Seis actual_own_authority_or_review null y genuinely_bound_or_approved=false. Son material para revisión propia, no cuerpos genuinos, permiso de anotación real o mecanismo operacional. Claims declarados/brutos/canónicos/firma permanecen separados de autenticidad/identidad/facultad/currentness/independencia/aceptación. Fuente faltante o restricción exigida sin resolver no se da por satisfecha por tener una plantilla.

## Formularios vacíos y seis situaciones condicionales

Formulario de review previa: custodio/operador/reviewer/elegibilidad/facultad, ámbito de anotación/provenance/custodia/acceso/incertidumbre/razones y cuerpo/locator/bytes/digest/provenance reales null, fuentes revisadas vacías y review/decisión creada=false. Mismo asistente/PASS no aporta review competente propia, independencia de actor o aceptación R08.

Formulario de outcome diferido: fuente de decisión genuina y acción separada autorizada, entrega realmente realizada y scope exacto, operador/destinatario/endpoint/canal/custodio/facultad de anotación, cuerpo/locator/bytes/digest/claims/provenance, tiempo/ID de fuente, resultado/incertidumbre/conflictos, fuente de acuse/recibo si existe legítimamente y ámbito de custodia/acceso/publicación siguen null. Entrega genuina realizada=false y anotación realizada=false. No instancia de evento, schema de protocolo, backend, recibo/ledger o garantía de almacenamiento/entrega.

| Situación futura | Regla candidata de conservación y parada |
|---|---|
| Entrega autorizada futura conocida como completada | Anotar sólo hecho soportado bajo autoridad propia después de entrega autorizada y realizada. Acuse no prueba autoridad/autenticidad/recibo operacional/contexto verificado/aceptación ni autoriza siguiente acción |
| Incierto | Conservar incertidumbre/desconocimientos; no presumir éxito/no entrega o resetear conteos. Nueva decisión exacta antes de otra acción; sin replay/retry gratuito |
| Parcial | Conservar hecho parcial/desconocimientos, sin completar fragmentos/reenviar resto/sustituir endpoint automáticamente. Decisión nueva/refijación afectada antes de otra acción |
| Fallido | Conservar fallo/desconocimientos, sin derecho sobrante supuesto o replay/retry/followup/fetch gratuito. Decisión nueva exacta antes de otro intento |
| Expirado | Sin reutilización/extensión/retry de facultad vencida. Vigencia genuina actual y decisión nueva antes de actuar, sin tiempo de evento inventado por fecha host |
| Evidencia/scope cambiados o en conflicto | Conservar originales/conflictos/gaps/provenance, sin sobrescritura/supersession/transferencia/dedup supuesto/rebind. Invalidar A01–A08 afectados antes de avanzar, review/decisión nueva antes de acción cambiada |

Seis actual_event/actual_decision null, actual_record_created=false y further_action_or_retry_granted=false. Ninguna fila afirma éxito, fallo, acuse, recibo o rechazo real. Regla máxima de una tentativa por endpoint único explícitamente aprobado en lista finita sigue intacta; no semántica de transporte inventada o retries internos gratuitos. Requerir decisión nueva no la concede.

## Cinco pasos futuros y fuentes conservadas

1. Conservar requisito original IPD11/denegaciones/separación previa-posterior como regla candidata; sin entrega/ID/tiempo/outcome/recibo/retorno de contexto o grant previo para preparar.
2. Preparar ámbito propio de fuentes/provenance/custodia/acceso/incertidumbre para review competente antes de IPD09 positivo. Pista/gap legítimos pueden preceder aprobación DB01/IPD, sin custodio/fuente inventados o lookup/contacto/fetch para obtenerlos.
3. Review genuina competente bajo facultad propia debe establecer regla/facultad/scope; IPD09 puede vincular conjuntamente materiales exactos. Evento futuro no es requisito del primer grant/preparación/prelaunch; falta de regla/autoridad sigue pendiente.
4. Sólo después de entrega futura separadamente autorizada y realmente realizada podría anotarse hecho soportado bajo autoridad propia y fuente/provenance/custodia/desconocimientos reales. Este plan no lo hace; sin IDs/tiempos/recibos o servicio/reloj/ledger inventados.
5. Conservar incertidumbre/parcial/fallo/expiración/conflictos e invalidación de A01–A08 afectados antes de avanzar. Decisión nueva exacta propia antes de otra acción; sin replay/retry/reset/dispatch/followup/forward/fetch/publicación automática de respuestas. Acuse no es autoridad/autenticidad/intake/contexto verificado/aceptación.

Cinco performed=false/resultados null. Seis listas reales de fuentes de facultad/reviews/autorizaciones/entregas/outcomes-recibos-retornos/gaps-cambios-decisiones nuevas vacías. Regla disponible localmente=true, distinta de review/facultad genuina. Custodio/operador/facultad/review/fuentes/ID-tiempo/outcome-recibo/inventario externo reales null. IPD11_satisfied, I291_unit_performed_or_completed, IPD09_grant, entrega/anotación realizadas y envíos falsos; intentos cero, SD01 activo. Cero actividad/no recibido no son inventario externo cero o declaración UNKNOWN/NOT_AVAILABLE.

Pointers de nota exacta/ocho archivos I289, límites de acción/decisión futura/namespace y candidatas/reviews IPD09 I309/I310 e IPD10 I311/I312 intactos. Esta regla no reemplaza retroactivamente sus fichas originales, aprueba bindings o añade adjuntos al payload. Material/scope cambiado requiere refijación/review/decisión propias; sin transferencia automática de pruebas/aprobaciones/aceptaciones o rebind. Ninguna acción sigue automáticamente a recopilar material, revisar, decidir o anotar: I291 conserva acción explícita separada genuinamente autorizada antes de dispatch, sin nueva fase/gate/RT.

Primera entrada/reentrada, solicitud/namespace/listas I289, fichas I287, paquete I285 vacío y seis pasos/ocho HC pendientes intactos. Contexto/referencia/custodio/gap legítimos pueden aportarse antes de DB01/IPD aprobados; ruta externa/contacto/fetch/acceso privado/verificación adicional necesita autoridad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante. No se realiza ni autoriza aquí. Resultados/respuestas privados futuros necesitan custodia/revisión de contenido/publicación/facultad propias, sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o nuevo Reader input/ledger/custodia intrínseca/binding activo.

IPD11 no satisface otros IPD/DB01–DB12, nomina/enrola EA01/R06/R08, adopta scope, concede intake/verificación/aceptación, completa RT01/full A01 o habilita RQ02/CE12/PJC115-R2/ejecución. RT02–RT05/criterios/entregables/salidas/decisiones genuinas siguen exigidos. Sin nuevos gates/lotes/RT/fases de entrada/aceptación. Dieciocho fronteras críticas y catorce exclusiones/preparadores aplicables intactos, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02. Cambios de fuente/actor/cuerpo/scope/epoch/política/validez invalidan afectados A01–A08 antes de avanzar, sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación o rebind activo.

Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o prueba de transporte/envelope/encoding/expansión/capacidad/CPU/servicio900. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos, IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. CE12/recibo privado diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch y claim no es su propia precondición.

## Validación y publicación

```text
python3 docs/validation/D5-I313-audit.py
PASS_STATIC_SOURCE_ONLY_IPD11_OUTCOME_TRACE_RULE_CANDIDATE_PREPARED_NO_ACTUAL_DELIVERY_OUTCOME_OR_RECEIPT_NOT_ADMITTED
```

Control propio: 1370 pins contra blobs Git de la base, 1055 archivos publicados preservados y 71 mutaciones rechazadas. Comprueba cero dependencias materiales, seis fichas de regla previa, separación exacta, dos formularios, seis situaciones condicionales, seis listas, cinco pasos y veinte controles. Es control de contrato exacto/mutaciones documentales, no revisión semántica independiente, facultad genuina, verificación/anotación real de evento o decisión competente. No importa/ejecuta auditorías históricas.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I313. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios JSON/Git/hash/mutaciones e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin cambiar cuotas/reservas/capture_inputs/certificado/bindings activos/autoridad/destinos, inspeccionar/limpiar dev/run_data/D4 o reanudar I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por reglas previas/outcome diferido/uncertidumbre, fuentes/pins, preservación y controles. Sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I313-IPD11-OUTCOME-TRACE.md`
- `docs/validation/D5-I313-IPD11-OUTCOME-TRACE-CANDIDATE.json`
- `docs/validation/D5-I313-preparation-check.json`
- `docs/validation/D5-I313-audit.py`
- `docs/validation/D5-I313-integrity.json`

Commit y push publican la regla candidata; no crean review/facultad genuinas, autorizan/ejecutan entrega, anotan evento/recibo/retorno, conceden replay/retry o cierran IPD11/IP01/DB01/D5.
