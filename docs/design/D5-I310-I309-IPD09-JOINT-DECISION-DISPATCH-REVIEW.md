# I310 — Revisión IPD09: decisión conjunta exacta y dispatch separado

**Sin defecto documental nuevo encontrado; IPD09 pendiente y no admisión mantenida.** I309 prepara material para una decisión conjunta exacta; no crea una decisión genuina, grant, aprobación de endpoints o instrucción de dispatch. Las once dependencias siguen sin aprobación genuina y las tres opciones sin seleccionar. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-11-29, Europe/Madrid. Base: `dcffc93c74dae0790e922972145baa6c5fc95bea`. Metadato de revisión, no ventana de autorización o prueba de vigencia.

English: No new documentary defect found in I309 exact joint decision and separate dispatch boundaries. IPD09 remains pending; no genuine competent decision, grant, dispatch authorization or admission is established.

Se contrasta [I309](D5-I309-IPD09-EXACT-JOINT-DECISION.md) con IPD09 de [I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), el requisito original de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y la continuidad de [I308](D5-I308-I307-IPD08-DENIALS-DOCUMENTARY-SCOPE-REVIEW.md). La [reconstrucción separada](../validation/D5-I310-I309-source-reconstruction.json) fija fuentes y 37 criterios. El [dictamen estructurado](../validation/D5-I310-I309-documentary-review.json) registra resultados y 103 mutaciones rechazadas; el [sello](../validation/D5-I310-integrity.json) conserva los históricos.

## Decisión conjunta sin circularidad

| Frontera | Resultado de revisión documental |
|---|---|
| Once dependencias | IPD01–08/IPD10–12 conservan unidades y requisitos originales íntegros. IPD09 no se incluye a sí misma |
| Base disponible | IPD01–08 enlazan candidatas/revisiones documentales; IPD10–12 conservan reglas originales I289/I291 sin atribuir candidatas dedicadas o reviews genuinas |
| Suficiencia material | Fuentes/cuerpos/reglas completos realmente suficientes en mismo ámbito, con locators/bytes/digests/provenance y razones, siguen pendientes; disponibilidad documental no es suficiencia genuina |
| Aprobación conjunta | Actor competente propio establece facultad/suficiencia y puede expresar aprobaciones de bindings y lista finita de endpoints conjuntamente, sin flags satisfechos o lista ya aprobada como precondiciones |
| Autorizar | Sólo ámbito completo exacto y plenamente vinculado, bajo facultad propia preexistente y validez genuina; sin waiver de desconocimientos requeridos |
| Rechazar/aplazar | Sólo actor genuino bajo autoridad propia con fuentes/cuerpo/razones trazables reales. El estado documental no concedido/no admisión no es ese rechazo o aplazamiento humano |
| Primera decisión | No exige IPD09 previamente aprobado, entrega realizada o outcome/recibo/tiempo futuros; regla de trace y autoridad/ámbito propios sí deben ser revisables |

Todas las dependencias mantienen actual_same_scope_genuine_source_review_or_approval null y binding_satisfied=false. La ausencia de candidatas dedicadas en las tres fichas finales no añade una fase/gate: el requisito es el material y las reglas genuinamente suficientes en el mismo scope. Preparar I309 o aprobar su consistencia documental no resuelve fuentes/facultad/currentness/scope/restricciones de canal desconocidos ni concede permiso para obtenerlos.

## Opciones y nueve fichas exactas

Las tres opciones originales —AUTHORIZE_EXACT_FULLY_BOUND_DOCUMENTARY_DELIVERY, REJECT_WITH_TRACEABLE_REASON y DEFER_MISSING_BINDINGS— mantienen actual_selected=false, actor/cuerpo/razón null, grant=false y dispatch por candidato=false. La positiva requiere todos los bindings realmente exigidos; rechazar/aplazar no permiten inventar un actor, cuerpo o razón ni autorizar retry/dispatch. Booleano/PASS/aprobación genérica/hash/plantilla no sustituyen el cuerpo genuino razonado.

| Ficha | Vinculación revisada |
|---|---|
| B01 actor/facultad | Humano canónico competente/elegible preexistente y cadena propia exacta de contacto documental, scope/currentness/revocación/provenance; no inferencia por Git/chat/licencia/asistente o declaración retroactiva |
| B02 material mismo scope | Cuerpos/fuentes completos, locators/bytes/digests/provenance, suficiencia/gaps y razones sobre IPD01–08/10–12; sin aprobación prestada |
| B03 operador/destinatarios/endpoints/canal | Accountability/elegibilidad/contacto, propuesta finita exacta, igualdad de endpoints fundada, canal/custodio/uso y restricciones requeridas; aprobación conjunta permitida |
| B04 payload | Nota y ocho archivos completos originales, bytes/hashes/repeticiones; sin nuevas candidatas/reviews adjuntas, codec/normalización/export/dedup/compresión/split |
| B05 intervalo/ámbito/vigencia | Ventana/scope/límites/currentness/revocación fundados y coherentes con actores/canal/payload/acción; no fecha host/Git o silencio como prueba |
| B06 acción/denegaciones | Una tentativa por endpoint único explícitamente aprobado en lista finita, sólo payload exacto y denegaciones íntegras; sin facultad posterior/extra/retry/followup/forward/fetch implícitos |
| B07 cambios/trace/faltantes | IPD10 invalidación/decisión nueva, IPD11 regla/autoridad de trace previas, IPD12 faltantes realmente exigidos; evento real diferido |
| B08 cuerpo/procedencia | Opción/razones/autoridad propias reales, cuerpo/locators/bytes/digests/provenance y límites; claims/integridad no equivalen a autenticidad/facultad/review |
| B09 dispatch separado | Sin acción automática; acción explícita separada genuinamente autorizada antes de dispatch; cambios invalidan review y exigen decisión nueva exacta sin transferencia/rebind |

Nueve actual_genuine_binding_or_review null y complete_or_approved=false. Son organización del ámbito de decisión original, no bindings IPD o gates/lotes/RT/fases nuevos, schemas de protocolo o mecanismos de enforcement.

La nota se contrasta como 2505 bytes UTF8/LF y los ocho archivos completos como 839704 bytes, total bruto 842209 con repeticiones. IDs/paths/bytes/digests originales coinciden con I289 y los archivos locales; límites de acción/decisión futura/namespace íntegros. Bytes conocidos no prueban review genuina de contenido, autenticidad, envelope/encoding/expansión/cabida/count/tipos de transporte, Reader/referencias/costes globales/capacidad/CPU/servicio900. Restricciones requeridas desconocidas siguen pendientes, sin cambio de cuotas/servicios para resolverlas.

## La decisión no dispara una entrega

I309 conserva la exigencia I291 de **acción explícita separada genuinamente autorizada antes de dispatch**. No hay acción automática por recopilar material, revisar o decidir, ni una decisión reinterpretada como instrucción de ejecución. Esta frontera no crea una nueva fase de aceptación/gate/RT o grant circular para la primera decisión.

Autorización/instrucción de dispatch real null; outcome/recibo/tiempo reales null. No se crean ejecutor, endpoint/canal, mecanismo de entrega, custodia intrínseca, ledger, servicio o verificación de runtime. Un eventual acuse/transporte no prueba autoridad/autenticidad/intake/contexto verificado/aceptación. Incertidumbre/parcial/fallo/expiración requiere decisión nueva exacta antes de otra acción, sin retry gratuito o garantía de atomicidad/durabilidad/transporte; exigir decisión nueva no la concede.

IPD11 requiere regla de trace/incertidumbre y autoridad/ámbito propios revisables antes de decidir positivamente. El evento real sólo puede existir tras entrega futura separadamente autorizada y realizada, no como input del primer grant o requisito de preparación/entrada/prelaunch. IPD12 no convierte ese evento aún no debido en faltante previo ni elimina regla/autoridad de trace o bindings realmente exigidos.

## Estado conservado y siguiente material útil

Formulario de cuerpo genuino con actor/facultad/suficiencia/scope/opción/razones/cuerpo/provenance reales null, fuentes vacías y review/decisión creada=false. Seis listas reales de material/reviews/cuerpos/aprobaciones/autorizaciones de dispatch/entregas-recibos-retornos de contexto vacías. Cinco pasos futuros mantienen performed=false/resultados null: conservar originales, recibir material legítimo, review propia conjunta, cuerpo razonado genuino y preservación/cambios sin acción automática.

Regla original disponible localmente=true, distinto de suficiencia o decisión. Actor/facultad/material/review/opción/cuerpo/endpoints aprobados/intervalo-scope/inventario externo siguen null. IPD09_satisfied, I291_unit_performed_or_completed, actual_genuine_grant y envíos falsos; intentos cero, SD01 activo. Cero actividad o no recibido no son inventario externo cero o declaración UNKNOWN/NOT_AVAILABLE. Mismo asistente/PASS no aporta independencia de actor, review competente o aceptación R08.

Material útil pendiente: fuentes/cuerpos completos genuinos legítimamente aportados bajo base propia, vinculados al mismo actor/operador/destinatarios/endpoints/canal/payload/intervalo/controles, para review competente de facultad/suficiencia y decisión razonada propia. Contexto/referencia/custodio/gap legítimos pueden aportarse antes de DB01/IPD aprobados. Consulta externa/contacto/fetch/acceso privado/verificación adicional necesita autoridad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante; no se realiza ni autoriza aquí. Material privado futuro necesita custodia/revisión de contenido/publicación/facultad propias, sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o nuevo Reader input.

Primera entrada/reentrada, solicitud/namespace/listas I289, fichas I287, paquete I285 vacío, seis pasos/ocho HC y full A01 intactos. Permiso de contacto documental no satisface DB01–DB12 originales, nomina/enrola EA01/R06/R08, adopta scope, concede intake/verificación/aceptación, completa RT01/full A01 o habilita RQ02/CE12/PJC115-R2/ejecución. RT02–RT05/criterios/entregables/salidas/decisiones genuinas siguen exigidos. Sin nuevos gates, lotes, RT o fases de entrada/aceptación.

Dieciocho fronteras críticas y catorce exclusiones/preparadores aplicables intactos, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02. Cambios de nota/archivo/digest/actor/fuente/cuerpo/destinatario/canal/endpoint/custodio/scope/epoch/política/validez invalidan A01–A08 afectados antes de avanzar, con refijación/review/decisión nueva antes de actuar, sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación o rebind activo. Hash bruto/claims/canónico/firma no prueban autenticidad, identidad, competencia, facultad, currentness, independencia, acceso legítimo o aceptación.

Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o prueba de recursos/900 segundos. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos, IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. CE12/recibo privado diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch y claim no es su propia precondición.

## Validación y publicación

```text
python3 docs/validation/D5-I310-audit.py
PASS_STATIC_SOURCE_ONLY_IPD09_JOINT_DECISION_DISPATCH_REVIEW_NO_GENUINE_DECISION_GRANT_OR_ADMISSION
```

Control separado propio: 37 criterios, 103 mutaciones rechazadas, 1355 pins contra blobs Git de la base y 1040 archivos publicados preservados. Contrasta fuentes/pointers, once dependencias, bytes de payload, tres opciones/nueve grupos de cláusulas, formularios/estado, dispatch, cinco pasos y veintiún controles. No importa/ejecuta auditorías históricas ni afirma reproducir el generador exacto de I309. No es review genuina independiente de autoridad, suficiencia material/decisión competente, aceptación o prueba de comportamiento de componente.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I310. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios JSON/Git/hash/pointers/texto/mutaciones e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin cambiar cuotas/reservas/capture_inputs/certificado/bindings activos/autoridad/destinos, inspeccionar/limpiar dev/run_data/D4 o reanudar I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por revisión de dependencias/decisión/dispatch, fuentes/pins, preservación y controles. Sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I310-I309-IPD09-JOINT-DECISION-DISPATCH-REVIEW.md`
- `docs/validation/D5-I310-I309-source-reconstruction.json`
- `docs/validation/D5-I310-I309-documentary-review.json`
- `docs/validation/D5-I310-audit.py`
- `docs/validation/D5-I310-integrity.json`

Commit y push publican la revisión documental; no crean decisión genuina de autorizar/rechazar/aplazar, conceden permiso, autorizan/ejecutan dispatch/entrega, publican respuestas o cierran IPD09/IP01/DB01/D5.
