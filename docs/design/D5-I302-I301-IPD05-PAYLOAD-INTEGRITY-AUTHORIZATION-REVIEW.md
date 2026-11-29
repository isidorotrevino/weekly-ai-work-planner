# I302 — Revisión de IPD05 I301: payload exacto, integridad y autorización

**Sin nuevo defecto documental identificado. Nota y ocho archivos exactos reconciliados; IPD05 sin aprobación y no admisión mantenida.** I301 distingue disponibilidad/integridad documental local de review genuina de contenido/autoridad, satisfacción del binding, cabida y permiso de entrega. No se crea review/decisión/grant o envío. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha: 2026-11-29, Europe/Madrid. Base: `22ef85809a9d61b41014ad36875cff64a7c7eabb`.

Revisar la [candidata I301](D5-I301-IPD05-EXACT-PAYLOAD.md), la [reconstrucción](../validation/D5-I302-I301-source-reconstruction.json) y el [dictamen estructurado](../validation/D5-I302-I301-documentary-review.json). Los cinco archivos I301 y las fuentes originales permanecen intactos.

## Payload exacto comprobado

| Elemento | Resultado documental | Límite |
|---|---|---|
| Nota | Exactamente I289 /exact_proposed_message, procedente de I287 /note; 2505 bytes UTF-8/LF | Sin edición/normalización/encoding nuevo o comunicación adicional |
| Ocho archivos | IDs/paths/bytes/raw SHA256 originales completos y en selección exacta I289; 839704 bytes | Sin resúmenes/extractos/copia generada/reserialización/archivo añadido |
| Total bruto | 842209 bytes, contando contenido repetido | No transport envelope/encoding/expansión o cabida de canal |
| Reconciliación local | Realizada y verificada estáticamente contra fuentes y blobs del commit base | No review genuina, grant o envío |
| Review/decisión/entrega | Formulario/listas reales sin material; binding/grant/envíos falsos | Sólo autoridad competente propia puede decidir scope completo |

La nota conserva raw SHA256 `7f6502906bd9d6bfe158d4fe005057264965caa44dbea9dd03c53859802d602e`, UTF-8 exacto, LF final y ausencia de CR. Los archivos son HANDOFF_RECORD, HANDOFF_READABLE_GUIDE y las seis fuentes IP01_PLAN, CONTEXT_REQUEST, EMPTY_RECEPTION_PACKAGE, PACKET_DOCUMENTARY_REVIEW, PACKET_READABLE_GUIDE, REVIEW_READABLE_GUIDE. Se comprueban bytes originales de archivos enteros, sin reserializar JSON o reordenar/normalizar/comprimir/dividir/transcodificar contenido. No se cuenta dedup gratis.

I288/I300/I301/I302 y revisiones posteriores son base de trabajo, no noveno/décimo adjunto o texto añadido al mensaje. El inventario seleccionado sí es conocido y exactamente ocho archivos; no es inventario externo íntegro de evidencia genuina, que sigue desconocido/null. La nota mantiene su texto de borrador local y no afirma envío autorizado. Hash es integridad documental stdlib, no JCS/codec/firma/crypto de producto o prueba de autenticidad/facultad.

## Integridad no es review genuina o autorización

La reconciliación estática local ya realizada es un hecho distinto de los cuatro pasos futuros sin ejecutar. Su performed=true no indica review competente de fuentes/autoridad/contenido, cabida/servicio de transporte o adjuntos enviados. No hay contradicción entre bytes locales disponibles e IPD05 todavía MISSING_NOT_REVIEWED_NOT_GRANTED.

El binding necesita review propia genuina de contenido/adjuntos exactos contra destinatarios/operador/canal/scope/validez/denegaciones reales, con actor competente/elegible bajo autoridad propia, fuentes completas y razones. El formulario sigue con actor/autoridad/elegibilidad/scope/razones/cuerpo/provenance null, fuentes revisadas vacías y created=false. Cinco listas de reviews/decisiones/entregas/recibos/retornos vacías. Mismo asistente/check o este dictamen no sustituyen review genuina, independencia de actor o aceptación R08.

La disposición conserva disponibilidad documental=true y SD01 activo, pero IPD05_binding_satisfied/I291_genuine_material_or_binding_completion_claimed/IPD09_grant/envíos falsos, intentos cero y review/lista aprobada/canal/custodio/fit/servicio/inventario externo null. No se inventan persona, fuente, razones, tiempo, validez o decisión. Ausencia de rechazo no es aceptación; rechazo/aplazamiento genuinos requieren actor/cuerpo/razón propios.

Preparar esta base local tiene dependencias vacías en I291; no exige grant IPD01/IPD04/IPD09 previo para fijar bytes. Eso no exime la decisión genuina posterior plenamente vinculada a facultad/actor/destinatario/canal/payload/acciones/scope/validez y todos los materiales/reglas realmente requeridos. IPD09 conserva decisión conjunta y no se despacha automáticamente después de material/review/decisión.

## Cabida, cambios y pasos pendientes

Raw842209 bytes no prueba encoding/envelope/expansión, count/tipo/tamaño de adjuntos, restricciones de canal/servicio/Reader/referencias globales/capacidad/coste o 900 segundos. Restricciones requeridas desconocidas mantienen entrega diferida, sin payload split/extracto/compresión/dedup, cuota/reserva nueva, servicio/probe/configuración para hacerlo caber. Fuente disponible/claim de permiso no acredita uso o contacto legítimos.

Los cuatro pasos futuros siguen performed=false y resultado real null: conservar nota/ocho archivos sin añadir posteriores; review genuina competente contra scope real; refijación/review/decisión nueva de cualquier nota/archivo/digest/scope cambiado/faltante; decisión IPD09 exacta conjunta sin dependencia circular de grant anterior o auto-dispatch. Cambios de actor/fuente/body/scope/epoch/policy/validez invalidan afectados A01–A08 antes de avanzar, sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación o rebind activo.

Catorce exclusiones/preparadores aplicables se conservan, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02. Claims de integridad bruto/recalculado/canónico/firma permanecen separados de autenticidad/identidad/autoridad/currentness/independencia/aceptación. Los hashes de esta revisión sólo fijan documentos públicos ya existentes; no se verifican cuerpos genuinos o codec/JCS/crypto/firma/keygen de protocolo.

## No admisión preservada

No se envía/contacta/consulta/fetch/accede a credenciales o material privado. Cualquier consulta externa/verificación adicional necesita autoridad independiente y ámbito exacto propios de actor/fuente/canal/finalidad/datos/costes/acceso; no se autoriza aquí. Material privado/personal futuro exige custodia/revisión de contenido/publicación propias, sin auto-commit; no se publican credenciales/cuerpos privados/conversaciones/logs ni selecciona backend/storage/path/canal/servicio/input Reader/ledger/custodia intrínseca/binding activo.

IPD05 no acredita otros IPD/DB01–DB12 de I277, nomina/enrola EA/R06/R08/adopta scope, concede intake/verificación/aceptación, acepta RT01/full A01 o habilita RQ02. Se conservan namespace/decisiones/listas vacías I289, paquete I285 vacío/fichas I287/seis pasos/ocho HC y reentrada original; cinco campos de contexto no sustituyen cinco grupos DB01 genuinos. RT02–RT05/criterios/entregables/salidas originales A01 y decisiones genuinas R06/R08 siguen exigidos. Pistas legítimas pueden aportarse antes de aprobación; no recibido no es declaración UNKNOWN/NOT_AVAILABLE.

Un intento por endpoint único sólo si realmente aprobado en decisión propia, sin retry/followup/forward/extra/fetch automático; incertidumbre/parcial/fallo/expiración requiere decisión nueva exacta, sin atomicidad/durabilidad garantizadas. IPD11 conserva regla/autoridad de trace antes de decisión y outcome/recibo/tiempo null sólo después de entrega genuina autorizada/realizada; evento futuro no debido no es requisito del primer grant/entrada-prelaunch. IPD12 mantiene faltantes requeridos antes de decidir sin inventar evento previo. Sin auto-dispatch o nueva fase/lote/RT/gate.

Dieciocho fronteras críticas intactas. Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o prueba de recursos/900 segundos. CE12/recibo privado siguen diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no son nuevos requisitos entrada/prelaunch, claim no es su propia precondición y no hay retry gratuito. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. A01–A08, treinta gates y E01–E05 pendientes, sin cambios de cuotas/reservas/capture_inputs/bindings activos/autoridad/destinos/certificado.

## Comprobación y publicación

```text
python3 docs/validation/D5-I302-audit.py
PASS_STATIC_SOURCE_ONLY_IPD05_PAYLOAD_REVIEW_EXACT_BYTES_NOT_GENUINE_CONTENT_AUTHORITY_OR_DELIVERY_APPROVAL_NOT_ADMITTED
```

La auditoría comprueba 32 criterios, 1315 pins contra blobs del commit base y 1000 archivos publicados preservados. Reproduce 36 rechazos enfocados I301 y añade 36 propios. I302 comprueba por separado fuentes, bytes/identidades del payload, reconciliación local frente a review/autoridad, controles/disposición/formulario y cláusulas futuras, no sólo igualdad del generador. Se reproduce preparación/control enfocados I301 sin ejecutar mains/cadenas históricas. Es revisión documental del mismo asistente/chat, no review competente genuina de contenido/autoridad o aceptación R08.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I302. No es PASS global o escáner exhaustivo; históricos intactos y sin copiar valores coincidentes. Se revisa el diff preparado y el [sello](../validation/D5-I302-integrity.json) fija los cuatro artefactos restantes.

Harness de runtime: **N/A**. Sólo UTF-8/bytes/JSON/Git/hashes/pointers/texto/mutaciones documentales propios e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/qualificación/E06, codec/crypto positivos/firma/keygen/enrollment, contacto/fetch/servicios/acceso privado, provisión/configuración/probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart. Sin inspección/limpieza de dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única con exceso de 400 líneas declarado por payload/bytes/integridad/autoridad, fuentes/pins/preservación y controles; sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I302-I301-IPD05-PAYLOAD-INTEGRITY-AUTHORIZATION-REVIEW.md`
- `docs/validation/D5-I302-I301-source-reconstruction.json`
- `docs/validation/D5-I302-I301-documentary-review.json`
- `docs/validation/D5-I302-audit.py`
- `docs/validation/D5-I302-integrity.json`

Commit y push publican el dictamen, sin entregar payload, acreditar cabida/autoridad/review genuina, obtener material, conceder permiso o cerrar IPD05/IP01/DB01/D5.
