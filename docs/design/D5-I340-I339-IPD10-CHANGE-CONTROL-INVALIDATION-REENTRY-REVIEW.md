# I340 — Revisión IPD10: control de cambios, invalidación y reentrada

**Sin defecto documental nuevo encontrado; IPD10 pendiente y no admisión mantenida.** I339 conserva la regla candidata de antes/después, invalidación de revisiones afectadas antes de avanzar y review competente/decisión propia nueva antes de actuar. No se recibe/aplica cambio genuino, evalúa impacto, invalida/reaprueba efectivamente o ejecuta rebind. La reentrada permite aportar pista legítima antes de aprobación del emisor o prueba final completa. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

English: No new documentary defect found in I339 change-control, invalidation and reentry boundaries. IPD10 remains pending; no genuine change, impact assessment, invalidation decision, approval transfer, active rebind or admission is performed.

Fecha documental: 2026-12-05, Europe/Madrid. Base: `98dc797637e2e48f6a46faacbc40d842e3266afd`. Fecha y zona son metadatos de revisión; no prueban fecha de cambio genuino, ventana o vigencia de autoridad.

Se contrasta [I339](D5-I339-IPD10-CHANGE-CONTROL-EVIDENCE.md) con acción IPD10 de [I319](D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md), unidad I291 y requisito original [I289](../validation/D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json). Se conservan antecedentes [I311](D5-I311-IPD10-CHANGE-CONTROL.md)/[I312](D5-I312-I311-IPD10-CHANGE-CONTROL-INVALIDATION-REVIEW.md) y continuidad [I338](D5-I338-I337-IPD09-JOINT-DECISION-DISPATCH-REENTRY-REVIEW.md). La [reconstrucción separada](../validation/D5-I340-I339-source-reconstruction.json) fija fuentes y 42 criterios; el [dictamen estructurado](../validation/D5-I340-I339-documentary-review.json) registra resultados y 233 mutaciones rechazadas. El [sello](../validation/D5-I340-integrity.json) preserva históricos.

## Regla y disparadores comprobados

Acción/unidad/requisito exactos por hash/pointer. Cero dependencias materiales originales de preparación: sin IPD09 previamente aprobado, entrega realizada, cambio genuino efectivo o review de impacto completada como precondiciones. I311/I312 son antecedentes intactos, sin supersession o autoridad transferida. Regla disponible localmente no equivale a facultad propia, afectación evaluada, decisión nueva o IPD10 satisfecho.

| Grupo original | Contenido contrastado | Estado real |
|---|---|---|
| T01–T03 | Nota, archivo y digest: originales/propuestas/claims separados, sin sustituir por última versión/exportar/transformar o inferir autenticidad/facultad del hash | Antes/después/review de impacto null; change_performed=false |
| T04–T09 | Destinatario, canal, endpoint, custodio, operador y emisor: fuentes/identidad/igualdad/accountability/elegibilidad/facultad/restricciones/scope revisables; sin transferir permiso, provisionar o nombrar | Antes/después/review de impacto null; change_performed=false |
| T10–T11 | Scope y validez: ámbito/controles/ventana/currentness/revocación fundados; sin extensión implícita, fecha host/plazo inventado o renovación automática | Antes/después/review de impacto null; change_performed=false |
| Cinco temas heredados | Fuente, cuerpo, actor, epoch y política; fuente fijada a fronteras críticas I291, junto a scope/validez | actual_changes=[]; sin nuevos bindings o invalidación automática de todos los ámbitos |

Once fichas originales I311 exactas. Regla común contrastada por cláusulas: conservar originales y propuesta cambiada con fuentes/claims antes/después trazables; invalidar revisiones afectadas antes de avanzar; obtener review competente propia y decisión nueva exacta antes de actuar; sin supersession/transferencia/rebind automáticos. No se inventan propuestas, fuentes, personas, cambios o decisiones para completar el candidato.

Fuentes originales de nota/ocho archivos, límites de acción, decisión futura y namespace I289 intactos. Referencias históricas I309/I310 conservadas en original_boundary_sources; I337/I338 enlazadas separadamente como contexto documental actual de IPD09, coherente con su unidad original. No son decisión genuina, aprobación transferida, dependencia material o grant previo exigido. Preparar/publicar el candidato o actualizar referencias no instancia cambio genuino de fuente/autoridad/scope, evaluación de impacto o rebind activo.

## Antes/después e invalidación afectada

Formulario histórico antes/después exacto y vacío: material legítimamente aportado/base propia de acceso-custodia, fuentes/cuerpos/locators/bytes/digests/claims/provenance originales y propuestos, diferencias/razones, correspondencia de fuente/actor/scope/epoch/política/validez, revisiones/dependencias afectadas, desconocimientos/parada y review/decisión nuevas null. Material recibido=false y cambio aplicado=false. Originales y propuestas permanecen separados, sin sobrescritura, normalización, aprobación retrospectiva o autoridad preexistente fabricada mediante declaración nueva.

Ocho fichas A01–A08 exactas: regla fijada a IPD10 I291, fuente de cambio/razones de afectación/invalidación de revisión o dependencia/review y decisión nueva requeridas reales null; affectedness_assessed=false y accepted_or_reapproved=false en todas. Son organización de afectados bajo ámbito propio, no nuevos A01–A08 o decisiones efectivas de invalidación. No se presupone que todo esté afectado ni que nada lo esté, ni aceptación previa/posterior. Desconocido no equivale a no afectado.

Si falta trace, facultad, impacto o dependencia exigible, el ámbito cuya afectación está por resolver permanece pendiente y se detiene la acción. Actor competente/custodio propio debe reconciliar fuente/cambio/razones/dependencias/afectados/currentness. Invalidar lo genuinamente afectado antes de avanzar; refijar el candidato afectado, review competente propia nueva y decisión exacta propia nueva antes de actuar. El ámbito cambiado no puede reutilizar automáticamente aprobación previa. Sin sobrescritura, supersession, transferencia automática de prueba/aprobación/aceptación, rebind o aprobación retroactiva.

IPD09 puede vincular material/bindings/endpoints conjuntamente si son genuinos; sin grant previo circular de sí misma o evento futuro previo. Exigir nueva decisión no la concede ni autoriza retry, renovación/extensión, reset de conteos o dispatch automático. No se crea motor de cambios, ledger de invalidación, enforcement de runtime o facultad operacional.

## Formularios, pasos y reentrada

Formulario de review propia exacto: actor/custodio/elegibilidad/facultad, razones sobre antes/después/scope/afectados/currentness y cuerpo/locator/bytes/digest/provenance reales null; fuentes revisadas vacías y review/decisión creada=false. Guía de fuentes I319 exacta y guía opcional propia de cambios vacía, actual_change_impact_review_or_new_decision_created=false. Son ayudas para conservar material legítimo, no schema operacional, intake obligatorio, nuevo gate/lote/RT/protocolo/fase de aceptación o requisito para primera pista.

Cinco pasos futuros originales I311 exactos, no realizados/resultados null: conservar regla/fuentes/claims sin cambio inventado; conservar material cambiado legítimamente aportado antes/después y sus desconocimientos; evaluar afectados/dependencias bajo facultad propia, invalidando antes de avanzar; refijar/revisar y decidir de nuevo antes de actuar; preservar originales/gaps/razones sin dispatch/retry/followup/forward/fetch/publicación automáticos. Resultado real sólo tras entrega futura separadamente autorizada y realizada.

Cuatro disposiciones originales I319 exactas y no realizadas/resultados null: pista/gap no verificados bajo base propia; pendiente/no grant/no send/SD01 ante faltante exigible; suficiencia/decisión conjunta sólo por actor genuino; originales e invalidación afectada antes de avanzar. No son decisiones del asistente o fases nuevas.

Primera aportación útil sigue siendo contexto existente de proyecto/organización y referencia preexistente de mandato/delegación/appointment/gobernanza o función de custodio legítimo, con provenance y base propia conocida de lectura/suministro/custodia, o gap concreto. Puede preceder DB01/IPD/solicitud aprobados, sin emisor identificado o prueba final completa. Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01. «Todavía no está identificada» sigue como nota conversacional, sin persona canónica o fuente de autoridad.

Consulta externa/contacto/fetch/acceso privado/verificación adicional requieren facultad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante o una referencia esperada. Sin ella se detiene la ruta externa; esta revisión no busca, consulta, contacta ni prueba servicios. Sin autoridad inferida de Git/licencia/título/usuario/asistente/clave/hash o declaración nueva retroactiva; gobierno prospectivo no sustituye fuente preexistente.

## Estado y continuidad

Seis listas reales vacías: material cambiado, claims antes/después, reviews de afectación/invalidación, reviews/decisiones propias nuevas, gaps/dependencias y dispatches/resultados/recibos. Regla original disponible localmente=true, distinto de impacto/facultad/decisión. Material/trace/autoridad/custodio/impacto/review/decisión/inventario externo reales null. IPD10_satisfied/completed, I291_performed/completed, I319_genuine_action_performed, IPD09_grant, cambio aplicado, rebind activo, envíos, IP01_completed e IP02_started=false; intentos 0, SD01 activo. Inventario externo desconocido no es cero, respuesta UNKNOWN/NOT_AVAILABLE, ausencia global, no afectación o inviabilidad probada. Mismo asistente/plantilla/PASS no acredita competencia, independencia de actor o aceptación R08.

Una tentativa por endpoint único explícitamente aprobado en lista finita sigue como límite, sin conceder intento, aprobar lista o acreditar techo total conocido. Sin reintentos ocultos/gratis, followup/forward, destinatario/canal/payload extra o fetch. Incertidumbre/parcial/fallo/expiración exige nueva decisión exacta antes de actuar; exigirla no concede retry ni reinicia conteos ni presume no entrega ni extiende/reutiliza autoridad vencida. Sin garantía intrínseca de atomicidad/durabilidad/transporte/ledger. Acuse no prueba autoridad/autenticidad/intake/contexto verificado/aceptación. Acción explícita separada autorizada antes de dispatch sigue exigida, sin acción automática tras recopilación/review/decisión/anotación.

IPD11 conserva regla de trace/incertidumbre y facultad/scope propios antes de decisión; outcome/recibo/ID-tiempo/retorno reales sólo tras entrega futura separadamente autorizada y realizada. No son input del primer grant ni requisito nuevo de preparación/entrada/prelaunch; tampoco se dispensa regla/facultad o evidencia previa requerida.

Diecisiete secciones heredadas I319, dieciocho fronteras críticas y catorce exclusiones/preparadores intactos; 31 controles propios y 19 controles originales de cambios. IPD10 no satisface otros IPD/DB01–DB12/EA/RT01/full A01 ni habilita RQ02. RT02–RT05/doce criterios/tres entregables/tres salidas y decisiones genuinas R06/R08 siguen exigidos. Sin nominación/enrollment EA, adopción de scope/intake/verificación/aceptación, W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

Claims/digest bruto/canónico/firma separados de autenticidad/identidad/facultad/currentness/competencia/independencia/suficiencia/aceptación. Hash/locator/disponibilidad no prueba acceso legítimo o fuente vigente. Material privado futuro requiere facultad propia de custodia/revisión de contenido/publicación; sin auto-commit o credenciales/cuerpos privados/conversaciones/logs publicados, Reader input/backend/ledger/custodia intrínseca nuevos. Payload original sin cambios; disponibilidad/integridad local IPD05 no prueba review genuina, fit/envelope/encoding/expansión/transporte/capacidad/CPU/900 segundos.

Ambos Readers/costes globales/freshness/identidad/crypto/IO/copias/registro-ledger/recibos/salidas duales/limpieza/caps/guards/outputs/cuotas/reservas intactos; sin inputs/trabajo gratis. CE12/recibo privado DEFERRED_NOT_AUTHORIZED: cuatro externos previos al claim y construcción protegida one-use como quinto antes del recibo conservados. Claim no es su propia precondición; tras admisión completa y antes de paths/spawn. E06/Q/root/claim/spawn/recibo no son nuevas condiciones de entrada/prelaunch ni conceden retry gratis.

I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. Doce IPD/A01–A08/treinta gates/E01–E05 pendientes. Sin SOURCE_CAPACITY_VERIFIED/certificado activo, ejecución autorizada o cambios de capture_inputs/bindings activos/autoridad/destinos/cuotas/reservas.

## Validación y publicación

```text
python3 docs/validation/D5-I340-audit.py
PASS_STATIC_SOURCE_ONLY_IPD10_CHANGE_CONTROL_INVALIDATION_REENTRY_REVIEW_NO_GENUINE_CHANGE_IMPACT_DECISION_REBIND_OR_ADMISSION
```

Control documental propio separado: 42 criterios, 233 mutaciones rechazadas, 1505 pins contra blobs Git de la base y 1190 archivos publicados preservados. Contrasta acción/unidad/requisito/cero dependencias, cláusulas de once disparadores y cinco temas heredados, fuentes originales/base IPD09 actual, antes/después/ocho fichas de afectados, formularios/listas/pasos/disposiciones, controles/estado y fuente legible. No reproduce el generador de I339 ni importa/ejecuta auditorías históricas. No es review genuina de afectación/facultad/suficiencia, decisión competente o aceptación independiente.

Publicación global mantiene exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I340. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; diff preparado revisado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios stdlib JSON/Git/hash/pointers/texto/mutaciones en memoria e higiene limitada de publicación. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/cualificación/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin inspección/limpieza dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por fuentes, disparadores/antes-después/afectados, pins, preservación y controles de revisión. Sin PR solicitado; se conserva main de la cadena documental autorizada. Rollback limitado a retirar exactamente:

- `docs/design/D5-I340-I339-IPD10-CHANGE-CONTROL-INVALIDATION-REENTRY-REVIEW.md`
- `docs/validation/D5-I340-I339-source-reconstruction.json`
- `docs/validation/D5-I340-I339-documentary-review.json`
- `docs/validation/D5-I340-audit.py`
- `docs/validation/D5-I340-integrity.json`

Commit y push publican esta revisión documental; no reciben evidencia externa, aplican cambio genuino, evalúan impacto, invalidan/reaprueban efectivamente, crean decisión genuina, conceden contacto/entrega/intentos, ejecutan rebind/dispatch, publican respuestas o cierran IPD10/IP01/DB01/D5. Reentrada mediante contexto/referencia/custodio/gap legítimos bajo base propia, sin aprobación previa añadida.
