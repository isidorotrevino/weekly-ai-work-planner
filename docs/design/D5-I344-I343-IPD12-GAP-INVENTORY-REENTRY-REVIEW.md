# I344 — Revisión IPD12: inventario de bindings faltantes y reentrada

**Sin defecto documental nuevo encontrado; IPD12 pendiente y no admisión mantenida.** I343 conserva doce filas documentales con requisitos/razones/material esperado/ámbito propio/dependencias/supuestos/cambios, sin recepción genuina, review de suficiencia, decisión razonada o grant. El inventario no cuenta cuerpos genuinos externos, aprueba huecos o añade condiciones para una primera pista legítima. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

English: No new documentary defect found in I343 missing-binding inventory and reentry boundaries. Twelve documentary rows remain distinct from external genuine evidence inventory and own competent sufficiency/gap review. No genuine receipt, reasoned decision, grant, delivery or admission is established.

Fecha documental: 2026-12-06, Europe/Madrid. Base: `6b6475f9adb8e24b4a3a792cb22a479b0dcb235f`. Fecha y zona son metadatos de revisión; no prueban recepción, vigencia de autoridad o timestamp de evento genuino.

Se contrasta [I343](D5-I343-IPD12-MISSING-BINDINGS-EVIDENCE.md) con acción IPD12 de [I319](D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md), unidad I291 y requisito original [I289](../validation/D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json). Se conservan antecedentes [I315](D5-I315-IPD12-MISSING-BINDINGS.md)/[I316](D5-I316-I315-IPD12-GAP-INVENTORY-REENTRY-REVIEW.md) y continuidad [I342](D5-I342-I341-IPD11-PREDECISION-DEFERRED-OUTCOME-REENTRY-REVIEW.md). La [reconstrucción separada](../validation/D5-I344-I343-source-reconstruction.json) fija fuentes y 49 criterios; el [dictamen estructurado](../validation/D5-I344-I343-documentary-review.json) registra resultados y 231 mutaciones rechazadas. El [sello](../validation/D5-I344-integrity.json) preserva históricos.

## Inventario documental sin autoaprobación

Acción/unidad/requisito exactos por hash/pointer. Cero dependencias materiales originales de preparación: sin DB01/IPD09/IPD12 previamente aprobados, emisor identificado, material genuino completo o entrega realizada como precondiciones para preparar/reportar pista/gap. Regla e inventario disponibles localmente no equivalen a suficiencia/facultad, recepción, decisión o IPD12 satisfecho.

Doce filas originales IPD01–IPD12 en orden, cada una contrastada con requisito I289, unidad I291, acción I319, fila histórica I315, material esperado, regla propia de acceso/fuente y dependencias/supuestos/cambios/invalidación. No son un nuevo protocolo, lista de aceptación obligatoria, número de cuerpos genuinos externos o inferencia de ausencia global.

| Binding | Par documental fijado | Faltante genuino contrastado |
|---|---|---|
| IPD01 emisor | I321/I322 | Humano canónico/cadena preexistente/facultad exacta/currentness y review competente; no autoridad inexistente demostrada |
| IPD02 operador | I323/I324 | Operador accountable/elegible/appointment y correspondencia con facultad/ámbito; formulario no es asignación genuina |
| IPD03 destinatarios | I325/I326 | Humanos canónicos/aliases/legitimidad de contacto; sin nominación EA o aprobación final de roles para primera pista |
| IPD04 canal/endpoints/custodio | I327/I328 | Propuesta finita exacta, igualdad fundada, facultad/restricciones de canal/uso/custodia; sin discovery/contacto/fetch para obtenerlas |
| IPD05 payload | I329/I330 | Review propia genuina de contenido/adjuntos/scope e incorporación; bytes locales disponibles, no payload por adquirir |
| IPD06 acción/intentos | I331/I332 | Mapping finito genuinamente fundado/review propia/aprobación conjunta; regla de una tentativa no concede intento |
| IPD07 vigencia | I333/I334 | Ventana/scope/currentness/revocación/límites genuinos; fecha host o silencio no prueban vigencia/no revocación |
| IPD08 denegaciones | I335/I336 | Review competente/incorporación genuina de exclusiones; cláusula negativa no es aceptación o facultad posterior |
| IPD09 decisión | I337/I338 | Actor/facultad/suficiencia/cuerpo razonado genuinos; sin grant previo de sí misma o flags satisfechos circulares |
| IPD10 cambios | I339/I340 | Review propia/incorporación de regla de invalidación/refijación/decisión nueva; sin cambio real/impacto/rebind o aprobación inventados |
| IPD11 trazabilidad | I341/I342 | Regla/facultad/scope de trace e incertidumbre previos; resultado futuro no debido excluido de faltantes previos, regla no dispensada |
| IPD12 faltantes | I315/I316, histórico propio | Review propia genuina completa de suficiencia/gaps e incorporación; inventario no satisface IPD12 ni exige aprobación anterior de sí mismo |

Once pares IPD01–11 actualizados y un par histórico propio IPD12 coherentes con unidades originales y subjects de sus revisiones. IPD12 no incorpora hash circular de I343 ni autoaprobación. Las doce filas mantienen material genuino recibido/review propia/decisión razonada reales null y binding_satisfied=false; flags satisfechos previos no requeridos para decisión conjunta.

Comparación con I315: sólo referencias/metadata de base y explicación de IPD05 para identificar par actual I329/I330 y antecedente I301/I302; requisitos, material esperado, reglas de acceso, dependencias y otras razones intactos. Inventario histórico preservado por pointer, sin sobrescritura, supersession o transferencia de pruebas/aprobaciones/aceptaciones. Referencia actual no es evidencia genuina recibida o permiso para obtenerla.

## Bytes disponibles y evento aún no debido

IPD05 conserva nota exacta I289 de 2505 bytes UTF-8/LF y ocho archivos completos originales de 839704 bytes, total bruto 842209 contando repeticiones. Sus bytes locales están disponibles y reconciliados; no faltan ni hay que adquirirlos de nuevo. Review genuina propia de contenido/ámbito e incorporación siguen pendientes. Disponibilidad/integridad no prueba autenticidad, transporte/envelope/encoding/expansión/count/tipos/cabida, Reader/referencias/costes/capacidad/CPU/900 segundos. No se altera payload, servicio o cuotas para hacerlo caber.

Split I315/I291 y exclusiones de eventos futuros exactos: IPD11 exige regla/facultad/scope propios de trace/incertidumbre revisables antes de decisión positiva. Outcome/recibo/ID-tiempo/retorno reales null/diferidos hasta entrega futura separadamente autorizada y realizada. No son input del primer grant, dependencia material o requisito nuevo de preparación/entrada/prelaunch; IPD12 no los convierte en faltantes previos. Tampoco se dispensa regla/facultad: su falta realmente exigible mantiene pendiente y bloquea decisión positiva.

Binding/cuerpo/facultad/currentness/scope/restricción exigible aún desconocido conserva no concedido/no enviado, SD01/no admisión. Sin aprobar huecos genérica o condicionalmente, inventar personas/canales/endpoints/calendarios/cuerpos/razones/decisiones o confundir inventario finito con evidencia suficiente. Sólo actor genuino competente bajo facultad propia establece suficiencia o razona rechazo/aplazamiento. Inventario/PASS/no grant documental no es ese rechazo/defer humano, recepción o aprobación de blancos.

IPD09 puede expresar conjuntamente aprobaciones exactas de bindings/lista finita de endpoints si son genuinas; sin grant anterior de sí misma o flags satisfechos como precondiciones circulares. IPD12 no se autoaprueba por listar su propia regla, no exige grant previo para revisar/reportar pista legítima ni crea fase nueva de aceptación.

## Formularios, pasos y reentrada

Formulario histórico de review propia exacto: proveedor/custodio/actor competente/elegibilidad/facultad, razones sobre suficiencia/gaps/dependencias/supuestos/cambios/reentrada y cuerpo/locator/bytes/digest/provenance reales null; fuentes revisadas vacías y review/decisión creada=false. Formulario histórico de información de reentrada exacto y vacío: contexto/referencia/custodio/gap, fuente/provenance, base propia de lectura/suministro/custodia, scope/currentness/faltantes y dependencias/supuestos/cambios null; material recibido=false y verificado/aceptado=false.

Guía de fuentes I319 exacta y guía opcional propia de review de gaps vacía, actual_genuine_receipt_sufficiency_or_gap_review_created=false. Son ayudas para conservar material legítimo, no schema operacional, intake obligatorio, nuevo gate/lote/RT/protocolo/fase de aceptación o requisito para primera pista.

Cinco pasos futuros originales I315 exactos, no realizados/resultados null: conservar doce requisitos/bases y distinguir bytes disponibles de faltantes genuinos; conservar aportación legítima/fuentes/desconocimientos/material esperado/dependencias; review competente propia de requisitos exigibles con IPD09 conjunto y exclusión del evento futuro; mantener no grant ante faltantes sin inventar defer/rechazo; conservar originales/cambios e invalidar afectados antes de avanzar sin acción automática. Cuatro disposiciones I319 exactas y no realizadas/resultados null conservan pista/gap no verificados bajo base propia, no grant ante faltantes, decisión sólo por actor genuino y originales/invalidación antes de avanzar. No son decisiones del asistente o fases nuevas.

Primera aportación útil sigue siendo contexto existente de proyecto/organización y referencia preexistente de mandato/delegación/appointment/gobernanza o función de custodio legítimo, con provenance y base propia conocida de lectura/suministro/custodia, o gap concreto. Puede preceder DB01/IPD/solicitud aprobados, sin emisor identificado o prueba final completa. Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01. «Todavía no está identificada» sigue como nota conversacional, sin persona canónica o fuente de autoridad.

Consulta externa/contacto/fetch/acceso privado/verificación adicional requieren facultad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante o una referencia esperada. Sin ella se detiene la ruta externa; esta revisión no busca, consulta, contacta ni prueba servicios. Sin autoridad inferida de Git/licencia/título/usuario/asistente/clave/hash o declaración nueva retroactiva; gobierno prospectivo no sustituye fuente preexistente. Lista de información para reentrada no es permiso para preguntar a terceros.

## Estado y continuidad

Seis listas reales vacías: recepciones genuinas de material, reviews competentes de suficiencia/gaps, decisiones razonadas de autoridad, retornos legítimos de contexto/gap, cambios/disposiciones de reentrada y dispatches/resultados/recibos. Regla/bases documentales disponibles localmente=true, distinto de suficiencia/facultad/recepción. Proveedor/custodio/actor/facultad, inventario completo genuino, review propia, decisión genuina e inventario/conteo externo reales null. IPD12_satisfied/completed, I291_performed/completed, I319_genuine_action_performed, IPD09_grant, material recibido, envíos, IP01_completed e IP02_started=false; intentos 0, SD01 activo. Inventario externo desconocido no es cero, respuesta UNKNOWN/NOT_AVAILABLE, ausencia global o inviabilidad probada. Mismo asistente/plantilla/PASS no acredita competencia, independencia de actor o aceptación R08.

Una tentativa por endpoint único explícitamente aprobado en lista finita sigue como límite, sin conceder intento, aprobar lista o acreditar techo total conocido. Sin reintentos ocultos/gratis, followup/forward, destinatario/canal/payload extra o fetch. Incertidumbre/parcial/fallo/expiración exige nueva decisión exacta antes de actuar; exigirla no concede retry ni reinicia conteos ni presume no entrega ni extiende/reutiliza autoridad vencida. Sin garantía intrínseca de atomicidad/durabilidad/transporte/ledger. Acuse no prueba autoridad/autenticidad/intake/contexto verificado/aceptación. Acción explícita separada autorizada antes de dispatch sigue exigida, sin acción automática tras inventario/review/decisión/anotación.

Diecisiete secciones heredadas I319, dieciocho fronteras críticas y catorce exclusiones/preparadores intactos; 31 controles propios y 22 controles originales de faltantes. IPD12 no satisface otros IPD/DB01–DB12/EA/RT01/full A01 ni habilita RQ02. RT02–RT05/doce criterios/tres entregables/tres salidas y decisiones genuinas R06/R08 siguen exigidos. Sin nominación/enrollment EA, adopción de scope/intake/verificación/aceptación, W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

Cambios de fuente/actor/cuerpo/scope/epoch/política/validez preservan originales/desconocimientos/supuestos/dependencias e invalidan A01–A08 afectados antes de avanzar con refijación/review/decisión nuevas. Sin sobrescritura, supersession, transferencia automática de prueba/aprobación/aceptación o rebind. Claims/digest bruto/canónico/firma separados de autenticidad/identidad/facultad/currentness/competencia/independencia/suficiencia/aceptación. Hash/locator/disponibilidad no prueba acceso legítimo o fuente vigente.

Material privado futuro requiere facultad propia de custodia/revisión de contenido/publicación; sin auto-commit o credenciales/cuerpos privados/conversaciones/logs publicados, Reader input/backend/ledger/custodia intrínseca nuevos. Ambos Readers/costes globales/freshness/identidad/crypto/IO/copias/registro-ledger/recibos/salidas duales/limpieza/caps/guards/outputs/cuotas/reservas intactos; sin inputs/trabajo gratis. CE12/recibo privado DEFERRED_NOT_AUTHORIZED: cuatro externos previos al claim y construcción protegida one-use como quinto antes del recibo conservados. Claim no es su propia precondición; tras admisión completa y antes de paths/spawn. E06/Q/root/claim/spawn/recibo no son nuevas condiciones de entrada/prelaunch ni conceden retry gratis.

I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. Doce IPD/A01–A08/treinta gates/E01–E05 pendientes. Sin SOURCE_CAPACITY_VERIFIED/certificado activo, ejecución autorizada o cambios de capture_inputs/bindings activos/autoridad/destinos/cuotas/reservas.

## Validación y publicación

```text
python3 docs/validation/D5-I344-audit.py
PASS_STATIC_SOURCE_ONLY_IPD12_GAP_INVENTORY_REENTRY_REVIEW_NO_GENUINE_RECEIPT_SUFFICIENCY_DECISION_GRANT_OR_ADMISSION
```

Control documental propio separado: 49 criterios, 231 mutaciones rechazadas, 1525 pins contra blobs Git de la base y 1210 archivos publicados preservados. Contrasta acción/unidad/requisito/cero dependencias, doce filas/razones/material esperado/pares, disponibilidad IPD05/exclusión IPD11, split/formularios/listas/pasos/disposiciones, controles/estado y fuente legible. No reproduce el generador de I343 ni importa/ejecuta auditorías históricas. No es review genuina de facultad/suficiencia/gaps, recepción real, decisión competente o aceptación independiente.

Publicación global mantiene exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I344. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; diff preparado revisado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios stdlib JSON/Git/hash/pointers/texto/mutaciones en memoria e higiene limitada de publicación. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/cualificación/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin inspección/limpieza dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por fuentes, doce filas/reentrada/split de eventos, pins, preservación y controles de revisión. Sin PR solicitado; se conserva main de la cadena documental autorizada. Rollback limitado a retirar exactamente:

- `docs/design/D5-I344-I343-IPD12-GAP-INVENTORY-REENTRY-REVIEW.md`
- `docs/validation/D5-I344-I343-source-reconstruction.json`
- `docs/validation/D5-I344-I343-documentary-review.json`
- `docs/validation/D5-I344-audit.py`
- `docs/validation/D5-I344-integrity.json`

Commit y push publican esta revisión documental; no reciben evidencia externa, revisan genuinamente suficiencia/gaps, crean decisión genuina de autorizar/rechazar/aplazar, conceden contacto/entrega/intentos, publican respuestas o cierran IPD12/IP01/DB01/D5. Reentrada mediante contexto/referencia/custodio/gap legítimos bajo base propia, sin aprobación previa añadida.
