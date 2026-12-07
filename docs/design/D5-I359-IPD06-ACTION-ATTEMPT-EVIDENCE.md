# I359 — IPD06 de I347: acción y límites de intentos

**Preparación documental candidata terminada; IPD06 sigue pendiente y se mantiene la no admisión.** Se conserva la acción documental exacta y el máximo de una tentativa por endpoint único explícitamente aprobado en lista finita. No se aprueba lista, concede intento o realiza entrega; el conteo real sigue en cero y no se conoce techo total aprobado. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-12-07, Europe/Madrid. Base: `b59a05ce1423105bf4bbc3380b9897f4e6bd5c37`. Metadato de preparación, sin acreditar vigencia o evento.

El [candidato estructurado](../validation/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json), `IPD347-06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE-01`, conserva `/evidence_actions/5` de [I319](D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md), su unidad original I291 y continuidad de [I330](D5-I330-I329-IPD05-LOCAL-INTEGRITY-GENUINE-REVIEW.md). [I303](D5-I303-IPD06-ACTION-ATTEMPT-LIMITS.md)/I304 permanecen como antecedentes documentales, sin sobrescritura, supersession o aprobación genuina. Regla y payload originales de [I289](../validation/D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json) intactos.

## Tarea I347 y continuidad actual

Se conserva exactamente `/acquisition_tasks/5` del [plan I347](D5-I347-IPD-GENUINE-EVIDENCE-ACQUISITION-PLAN.md): función responsable sin asignar, dependencias materiales IPD03/IPD04/IPD05, acción I319/unidad I291/requisito I289, regla propia de review y stop originales. Labor condicional: preparar mapping finito propuesto de acción exacta por endpoint a partir de material IPD03–IPD05; revisar una tentativa/denegaciones/incertidumbre, igualdad establecida por fuentes y semánticas reales exigibles de unidad de intento/reintentos del proveedor. No requiere aprobación anterior de endpoint/grant o entrega real para proponer. Salida esperada: scope cerrado propuesto de acción/intentos y restricciones sustentadas para decisión conjunta IPD09; conteo/transporte/uso requeridos desconocidos difieren acción, máximo no es grant y techo total aprobado desconocido.

[I331](D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE.md)/[I332](D5-I332-I331-IPD06-ACTION-ATTEMPT-REENTRY-REVIEW.md) son antecedentes documentales intactos, con sus fuentes I303/I304. Los tres vínculos materiales conservan exactamente acciones/parejas históricas I325/I326, I327/I328 e I329/I330 y añaden por hash/pointer tareas I347 y capas actuales I353/I354, I355/I356 e I357/I358. Las parejas actuales fijan material documentado, no aprobación genuina o transferencia: el payload local está disponible, los tres reviews/bindings genuinos siguen pendientes. No se sobrescriben antecedentes ni se añaden dependencias materiales nuevas.

[I358](D5-I358-I357-IPD05-LOCAL-INTEGRITY-GENUINE-REVIEW.md) fija continuidad y estado negativo. Paquete de primera aportación I347 exacto: proveedor/custodio/material/gap genuinos reales null; indagación externa autorizada y material genuino recibido false. Esto no declara faltantes los bytes locales disponibles. Tarea I347 performed/completed y material genuino recibido false; execution_authorized_by_candidate=false. El control es contrato exacto de preparación, no review semántica independiente o revisión genuina de scope/facultad/suficiencia. Rechazo/defer genuinos requieren actor/facultad/cuerpo/razones propios y no obligan a fabricar evidencia positiva. Las guías y pista legítima no dispensan fuentes completas y review propia realmente exigibles para decisión positiva.

## Material y alcance para decisión conjunta

Funciones de actor competente de decisión del ámbito exacto y operador candidato permanecen sin asignar. Dependencias materiales originales exactamente IPD03/IPD04/IPD05; son preparación de fuentes/mappings/reglas, no flags ya satisfechos ni nuevos requisitos de entrada.

| Dependencia | Base documental fijada | Material genuino pendiente |
|---|---|---|
| IPD03 destinatarios | I325/I326 y acción I319 exacta | Humano canónico/aliases, función legítima de contexto/custodia y facultad de contacto con fuentes/scope/currentness propios; documentos no son prueba o aprobación |
| IPD04 canal | I327/I328 y acción I319 exacta | Lista finita propuesta de endpoints únicos, correspondencia destinatario/canal/custodio, facultad de uso/restricciones/conteo/transporte genuinos; sin selección/provisión/fit supuestos |
| IPD05 payload | I329/I330 y acción I319 exacta | Nota/ocho archivos locales disponibles y reconciliados; review genuina propia de contenido/destinatarios/scope/denegaciones e incorporación IPD09 todavía pendientes |

Cada vínculo conserva unidad/acción por hash/pointer y pareja candidata/review con subject coherente. actual_genuine_scope_review_or_binding_approval=null y binding_satisfied=false en los tres; disponibilidad local=true sólo para payload, no satisfacción genuina. No se exige IPD03/IPD04/IPD05 aprobados, IPD09 ya concedido o entrega realizada para preparar mapping propuesto o aportar pista legítima. Aprobaciones exactas de endpoints/acción y demás bindings pueden expresarse conjuntamente en IPD09 bajo facultad propia genuina.

## Regla de una tentativa, sin ejecución

| Elemento | Disposición candidata |
|---|---|
| Contenido | Sólo nota exacta y ocho archivos completos originales I289 |
| Máximo por endpoint | Una tentativa por endpoint único explícitamente aprobado en lista finita; ese máximo no concede la tentativa |
| Lista/número/techo total aprobados | null; no lista aprobada, número de endpoints únicos o techo agregado inventados |
| Mapping | Lista propuesta finita separada de aprobación. Endpoint único sólo con identidad/equivalencia genuinamente soportada, sin dedup por aliases/strings/cuentas/normalización |
| Ámbito positivo | Facultad propia genuina, operador/emisor/destinatarios/canal/custodio/payload/ventana/scope/denegaciones completos y decisión exacta IPD09 vigente |
| Reintentos y extras | Sin retry/followup/forward automático, destinatario/canal/payload extra o fetch de respuesta |
| Unidad de intento | Restricciones de conteo/transporte y política real de reintentos del proveedor deben quedar fundadas bajo review propia si son necesarias; no reintentos ocultos o gratis fuera del límite |
| Incertidumbre | Parcial/fallo/expiración/incierto requiere decisión propia nueva exacta antes de otra acción; exigirla no la concede ni reinicia conteos |
| Garantías | Sin motor de entrega/contador/scheduler/backend/ledger, implementación o garantía de atomicidad/durabilidad/transporte/entrega creados |

Se conservan íntegros `original_action_limits` I289 y `proposed_action_rule` I303. Conteo real de intentos=0; actual_approved_unique_endpoint_list, actual_unique_endpoint_count y actual_total_approved_attempt_ceiling null. Si falta lista finita exacta, payload, ámbito/facultad propios o alguna restricción de transporte/conteo realmente exigible, no concedido/no enviado/SD01/no admisión. La candidata/PASS no es decisión genuina de rechazo/defer/concesión.

## Plantillas vacías y ocho situaciones condicionales

Plantilla por endpoint I303 exacta: destinatario/fuente canónica, endpoint/canal, evidencia de unicidad/aliases, custodio/facultad, operador/emisor, ventana/currentness/revocación/restricciones reales null. Referencia de payload exacto I289 fijada y proposed_max_attempts=1 son descripción, no aprobación. actual_endpoint_approval, actual_attempt_record_or_count y actual_outcome_or_receipt null.

Formulario de review genuina de scope vacío; guía opcional de fuentes I319 exacta. La guía propia de conteo conserva evidencia de identidad/equivalencia de endpoint, unidad de intento/política de reintentos del proveedor, restricciones exigibles y review propia/cuerpo/razones reales null, actual_counting_or_retry_scope_verified=false. Es opcional para aportar pista, no schema operacional, intake obligatorio o protocolo/aceptación nuevos. No dispensa fuentes y revisión genuinas realmente necesarias para decisión positiva.

| Situación futura | Límite conservado |
|---|---|
| Sin grant genuino o scope finito exacto | No actuar; conservar pendiente/no enviado/gaps. Preparar regla no exige grant previo, una acción positiva sí |
| Tentativa futura autorizada conocida como completada | Sólo anotar hecho real bajo autoridad propia después de entrega autorizada y realizada; éxito/acuse no habilita followup/forward/fetch/nueva tentativa o aceptación |
| Incierto | Detener nueva acción; sin no-entrega/reset presumidos. Decisión nueva exacta antes de otra tentativa, sin concederla aquí |
| Parcial | Sin completar fragmentos/resto de archivos u otro endpoint automáticamente; scope cambiado se refija/revisa y decisión nueva antes de actuar |
| Fallido | Sin retry automático o derecho sobrante inferido; preservar fallo/desconocidos genuinos bajo facultad propia y nueva decisión antes de otra tentativa |
| Expirado | Sin reutilización/extensión/retry de facultad vencida; vigencia genuina actual y decisión nueva exacta antes de actuar |
| Fuente/scope cambiados | Invalidar afectados antes de avanzar, refijación/review/decisión propias nuevas, sin transferencia de aprobación/rebind |
| Igualdad de endpoint o unidad de intento ambiguas | Deferir acción hasta fuentes/review/decisión genuinas de identidad/scope/conteo; sin string dedup, provider retry gratis, atomicidad/durabilidad supuestas o probes de credenciales/red |

Ocho actual_event/actual_decision null y action_or_retry_authorized=false. No se afirma éxito/fallo/acuse/expiración/entrega reales. Cinco pasos documentales históricos permanecen sin realizar/resultados null, igual que las cuatro disposiciones I319. Son IDs locales de guía, no nuevos lotes de adquisición, hitos o fases de aceptación. Cinco listas reales vacías: mappings de endpoints, reviews de scope, decisiones, intentos y outcomes/recibos.

## Reentrada y payload

La primera aportación útil sigue siendo contexto existente de proyecto/organización y referencia preexistente de mandato/delegación/appointment/gobernanza o función de custodio legítimo, con provenance y base propia conocida de lectura/suministro/custodia, o gap concreto. Puede preceder DB01/IPD/solicitud aprobados, sin emisor identificado o prueba final completa. Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01. No guía obligatoria, nominación EA, aprobación de blancos, gate/lote/RT/protocolo/fase de aceptación nuevos.

Material/referencia esperada no concede consulta externa/contacto/fetch/acceso privado/verificación adicional; exige autoridad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante. Sin ella se detiene esa ruta. No se busca/contacta destinatarios, accede a credenciales, consulta DNS/red o prueba servicios. La autoridad todavía no identificada es nota conversacional; inventario externo desconocido no es cero, respuesta UNKNOWN/NOT_AVAILABLE, ausencia global o inviabilidad probada. No se inventan personas/endpoints/calendario/cuerpos/razones/conteos/eventos.

Payload I289 intacto: nota UTF-8/LF 2505 bytes y ocho archivos completos 839704, total bruto 842209 contando repeticiones. Hashes/bytes contrastados, sin añadir I359/revisiones recientes, extractos/exportación/dedup/compresión/fragmentación/transcodificación o ruta nueva. Bytes disponibles no satisfacen destinatarios/canal/review genuina de contenido/acción o prueba de encoding/envelope/expansión/conteo/tipo/tamaño, costes Reader/globales, capacidad/CPU/servicio900. Lo realmente requerido desconocido conserva gap, sin servicio/provisión/probes/cuota o payload alterado para hacerlo caber.

## Estado y límites conservados

Destinatarios/endpoints/canal/custodio aprobados, inventario finito real, operador/emisor/facultad/scope/validez, evento/recibo y review genuina reales null. actual_IPD06_satisfied/actual_IPD06_completed/actual_I291_unit_performed_or_completed/actual_I319_genuine_action_performed/IPD09_grant/envíos=false; intentos cero, SD01 activo. No trabajo material genuino I319/I291 declarado realizado/completado. Mismo asistente/PASS no acredita independencia de actor o aceptación R08.

Diecisiete secciones heredadas I319/I317 y estado negativo del plan exactos, dieciocho fronteras críticas, catorce exclusiones/preparadores y diez controles originales de acción intactos. IPD06 no satisface otros IPD/DB01–DB12/autoridad EA/RT01/full A01 ni habilita RQ02. RT02–RT05/doce criterios/tres entregables/tres salidas y decisiones genuinas R06/R08 siguen exigidos. Sin nominación/enrollment EA, adopción de scope/intake/verificación/aceptación, W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

Ninguna recopilación/review/decisión/anotación provoca envío. Acción explícita separada genuinamente autorizada antes de dispatch sigue exigida, sin fase nueva. IPD11 regla/facultad/scope propios previos siguen exigidos; outcome/recibo/ID-tiempo/retorno futuros sólo después de entrega separadamente autorizada y realizada, sin gap previo/requisito nuevo del primer grant/entrada/prelaunch. Cambios de fuente/actor/cuerpo/scope/epoch/política/validez conservan originales/desconocimientos/supuestos/dependencias e invalidan A01–A08 afectados antes de avanzar con refijación/review/decisión nuevas. Sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación/rebind. Material privado futuro exige facultad propia de custodia/revisión de contenido/publicación; sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o backend/Reader input/ledger/custodia intrínseca nuevos.

Ambos Readers/costes globales/freshness/identidad/crypto/IO/copias/registro-ledger/recibos/salidas duales/limpieza/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o fit/CPU/900 probados. CE12/recibo privado DEFERRED_NOT_AUTHORIZED; cuatro externos previos al claim y construcción protegida one-use como quinto antes del recibo conservados. Claim no es su propia precondición; tras admisión completa y antes de paths/spawn. E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch ni conceden retry gratuito.

I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. Sin SOURCE_CAPACITY_VERIFIED/certificado activo, ejecución autorizada o cambios de cuotas/reservas/capture_inputs/bindings activos/autoridad/destinos.

## Comprobación y publicación

```text
python3 docs/validation/D5-I359-audit.py
PASS_STATIC_SOURCE_ONLY_I347_IPD06_ACTION_ATTEMPT_SCOPE_PREPARED_NO_ATTEMPT_APPROVAL_GRANT_OR_ADMISSION
```

El [control de preparación](../validation/D5-I359-preparation-check.json) comprueba acción/unidad originales, tres dependencias documentales, regla/plantillas/máximo/techo desconocido, ocho situaciones, guías/listas/pasos/disposiciones vacíos y 39 controles propios, 31 controles históricos de evidencia y diez controles de acción conservados. Rechaza 183 mutaciones documentales en memoria; verifica 1600 pins contra blobs de la base. El [sello](../validation/D5-I359-integrity.json) preserva 1285 archivos publicados y cuatro artefactos propios. Control de contrato exacto/fuentes/dependencias/acción/outcomes/fases/bytes, no review semántica independiente o genuina de scope/autoridad/suficiencia. No importa o ejecuta auditorías históricas.

Publicación global mantiene exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I359. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios stdlib JSON/Git/hash/mutaciones e higiene de publicación. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/cualificación/E06, codec/crypto positivos/firma/keygen/enrollment, probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin inspección/limpieza de dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por preparación IPD06/dependencias/reglas/plantillas/outcomes/fuentes/pins/preservación/controles, sin PR solicitado. Se conserva main de la cadena documental autorizada. Rollback limitado a retirar exactamente:

- `docs/design/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE.md`
- `docs/validation/D5-I359-IPD06-ACTION-ATTEMPT-EVIDENCE-CANDIDATE.json`
- `docs/validation/D5-I359-preparation-check.json`
- `docs/validation/D5-I359-audit.py`
- `docs/validation/D5-I359-integrity.json`

Commit y push publican la candidata; no aprueban endpoints, conceden/realizan intentos, obtienen review/decisión genuina, autorizan contacto/entrega o cierran IPD06/IP01/DB01/D5. La próxima aportación útil sigue siendo contexto/referencia/custodio/gap legítimos bajo base propia, sin aprobación previa añadida.
