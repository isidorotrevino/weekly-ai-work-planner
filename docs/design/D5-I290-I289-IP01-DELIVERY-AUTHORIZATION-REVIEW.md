# I290 — Revisión de la solicitud de autorización IP01 de I289

**Sin nuevo defecto documental identificado. Se mantiene la no admisión; solicitud sin enviar y permiso no concedido.** I289 fija el payload y doce requisitos IPD para una eventual entrega del handoff I287. No identifica autoridad, operador, destinatarios/canal/vigencia ni obtiene decisión genuina. IP01/DB01 siguen pendientes, IP02 sin iniciar y SD01 activo.

Fecha: 2026-11-29, Europe/Madrid. Base: `8027e17e77d56deaa9ab80e96c461c8ea67a29ca`.

Revisar la [solicitud I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md), la [reconstrucción de fuentes](../validation/D5-I290-I289-source-reconstruction.json) y el [dictamen estructurado](../validation/D5-I290-I289-documentary-review.json). Los cinco archivos I289 y sus fuentes permanecen intactos.

## Payload y bindings

Se conserva la nota exacta I287: 2505 bytes UTF-8/LF y raw SHA256 `7f6502906bd9d6bfe158d4fe005057264965caa44dbea9dd03c53859802d602e`. Ocho archivos completos fijan ID/path/bytes/SHA256: registro/guía I287 más las seis fuentes de su manifiesto. I288 es base fijada de revisión, sin noveno adjunto oculto. No hay extracto, JCS/codec/firma o digest predictivo de evidencia externa.

Los archivos suman 839704 bytes brutos; más nota, 842209 bytes. La repetición de contenido se cuenta explícitamente, sin deduplicación supuesta. Son bytes documentales locales, no envelope/encoding/transporte, cota de Reader/referencias globales, capacidad/servicio/coste o garantía de 900 segundos. Ningún archivo está realmente adjunto/enviado, se selecciona canal o se modifica cuota para hacerlo caber.

| Binding | Requisito conservado | Estado genuino |
|---|---|---|
| IPD01 emisor | Humano y delegación preexistente propios, facultad de este contacto, competencia/scope/vigencia | Sin emisor/cuerpo/decisión |
| IPD02 operador | Actor accountable elegible, limitado a comunicación documental | Sin actor asignado |
| IPD03 destinatarios | Humanos canónicos/aliases y legitimidad de contacto por contexto/custodia | Sin nominación EA01/R06/R08 o personas asignadas |
| IPD04 canal | Canal/endpoints únicos finitos exactos, custodio/provenance/facultad | Sin lista/canal/custodio aprobados |
| IPD05 payload | Nota y ocho archivos exactos por bytes/digest | Bytes conocidos, autorización genuina pendiente |
| IPD06 acción | Una tentativa por endpoint explícitamente aprobado; sin retry/followup/forward/fetch automático | Cero intentos; límites sólo candidatos |
| IPD07 vigencia | Scope/ventana/currentness/revocación propios | Sin plazo o decisión inventados |
| IPD08 denegaciones | Sin nominación/EA/scope/intake/verificación/aceptación/ejecución/crypto/configuración/cuotas/auto-publicación | Ninguna facultad posterior concedida |
| IPD09 decisión propia | Cuerpo genuino razonado y plenamente vinculado | Sin decisión/flag/permiso genérico sustituto |
| IPD10 cambios | Invalidación y nueva decisión antes de actuar | Sin transferencia/rebind automático |
| IPD11 outcome | Sólo resultado real de entrega autorizada; acuse no es autoridad o aceptación | Sin entrega/recibo/outcome real |
| IPD12 faltantes | Cualquier binding/cuerpo faltante mantiene no concedido/no enviado y SD01 | Sin aprobación de huecos o gate nuevo |

Los doce IDs/temas mantienen orden y requisitos; todos están MISSING_NOT_REVIEWED_NOT_GRANTED, con binding/autoridad/decisión null y satisfacción falsa. Que IPD05 tenga bytes disponibles no significa que su alcance esté aprobado. IPD es una nomenclatura local de esta comunicación candidata, distinta de I277 DB01–DB12, sin reemplazar/satisfacer requisitos originales, transferir permisos entre scopes o crear lote/RT/gate de entrada/prelaunch.

## Autoridad, entrega y contexto

La cubierta pide una decisión futura a una autoridad humana preexistente por función, sin destinatario real. Usuario, asistente, maintainer, clave, nombre Git o etiqueta EA01/R06/R08 no se convierten por eso en autoridad legítima. Facultad propia/cadena/competencia/scope/validez/revocación/provenance deben ser genuinas e independientes; declaración nueva o gobernanza prospectiva no prueba autoridad anterior. No se contacta ni consulta a nadie para llenar esos huecos.

La función destinataria del contenido es conocimiento legítimo de contexto o custodia de registros, no designación canónica o EA01/R06/R08. Personas/aliases/facultad de contacto y endpoints actuales son null. Poder aportar contexto o carencia no equivale a poder autorizar una entrega. Pueden proponerse pistas existentes legítimas sin DB01 aceptado ni esta solicitud aprobada; IPD no añade un requisito previo para reportar esa aportación propia.

La acción sólo propone una tentativa por endpoint único de una lista finita expresamente aprobada; hoy la lista es null y los intentos cero. Sin retry/followup/forward/destinatarios/canales/payloads adicionales o fetch de respuestas automáticos. Resultado incierto/parcial/fallido/expirado exige decisión propia nueva exacta antes de actuar, sin garantía de atomicidad/durabilidad/transporte o retry gratuito. Cambios de nota/archivo/digest/actor/destinatario/canal/endpoint/custodio/scope/vigencia invalidan afectados antes de progresar, sin transferencia automática de pruebas/aprobaciones/aceptaciones o rebind activo.

Las tres opciones futuras —autorizar alcance exacto plenamente vinculado, rechazar con razón trazable o aplazar por faltantes— son descriptivas. Cuerpo de autoridad/decisión real null; grant, envío de solicitud y handoff falsos. Una aprobación genérica/PASS/booleano no concede permisos sobre sujetos/canales/scope desconocidos. Cinco listas propias de autoridad/decisiones/entregas/recibos/retornos están vacías.

Preparar/publicar solicitud, enviarla a autoridad, entregar el handoff y recibir/tratar/verificar/aceptar material son actos separados. Permiso limitado de comunicación, incluso si fuese genuino en el futuro, no nomina/enrola/adopta scope, concede autoridad EA, intake operacional, verificación/aceptación o ejecución. Acuse/transporte no demuestra fuente auténtica, facultad, contexto verificado o aceptación. No hay endpoint, backend/storage/path/servicio/input Reader/ledger/custodia intrínseca o recibo real creados.

## Estado heredado y no admisión

Se conservan exactamente primeras fichas, paquete I285 vacío, cinco grupos DB01 de reentrada y ocho HC I287 pendientes. Cinco campos de contexto no reemplazan humano/aliases, cuerpos completos/cadena/referencias/custodia, facultad/acciones/scope, vigencia/revocación/provenance y review genuina competente propios. IP01 no realizado/completado, IP02 sin iniciar; no recibido no es declaración UNKNOWN/NOT_AVAILABLE y cero actividad no es inventario externo cero.

DB01 sigue sin resolver; IPD no satisface DB02–DB12 o autoriza entrega I277, acepta RT01/full A01 o habilita RQ02. RT02–RT05, criterios/entregables/salidas originales A01 y decisiones genuinas R06/R08 siguen exigidos. Dieciocho fronteras críticas y catorce exclusiones/preparadores intactos, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

Claims, integridad bruta, eventual recálculo, claims canónicos/firma, autenticidad/autoridad/currentness/independencia/aceptación permanecen separados. No se verifica evidencia real. Suministro legítimo y consulta externa adicional bajo autoridad independiente propia son rutas distintas; cualquier contacto/fetch/acceso privado/verificación necesita ámbito exacto propio de actor/fuente/canal/finalidad/datos/costes/acceso, no DB01 faltante o grant I277. Material privado/personal futuro necesita custodia y revisión de contenido/publicación propias, sin auto-commit; sin credenciales/cuerpos privados/conversaciones/logs publicados.

Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o prueba de capacidad/servicio/900 segundos. CE12/recibo privado siguen diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no son nuevos requisitos entrada/prelaunch, claim no es su propia precondición y no hay retry gratuito. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. A01–A08, treinta gates y E01–E05 pendientes, sin cambios de cuotas/reservas/capture_inputs/bindings activos/autoridad/destinos/certificado.

## Comprobación y publicación

```text
python3 docs/validation/D5-I290-audit.py
PASS_STATIC_SOURCE_ONLY_IP01_DELIVERY_AUTHORIZATION_REVIEW_EXACT_PAYLOAD_IPD_BINDINGS_PENDING_NOT_GRANTED_NOT_SENT_NOT_ADMITTED
```

La auditoría comprueba 32 criterios, 1255 pins contra blobs del commit base y 940 archivos publicados preservados. Reproduce 36 rechazos enfocados I289 y añade 36 propios. I290 comprueba por separado fuentes/cubierta/payload, doce temas y estados de bindings, namespace y fronteras de acción/decisión, no sólo igualdad del generador. Se reproduce preparación/control enfocados I289 sin ejecutar mains/cadenas históricas. Es revisión del mismo asistente/chat, no independencia de actor, review genuina competente de autoridad o aceptación R08.

Publicación global mantiene exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I290. No es PASS global o escáner exhaustivo. Históricos intactos, sin copiar valores coincidentes; se revisa el diff preparado y el [sello](../validation/D5-I290-integrity.json) fija los cuatro artefactos restantes.

Harness de runtime: **N/A**. Sólo JSON/Git/hashes/pointers/texto/mutaciones documentales propios e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/qualificación/E06, codec/crypto positivos/firma/keygen/enrollment, contacto/fetch/servicios/acceso privado, provisión/configuración/probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart. Sin inspección/limpieza de dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única con exceso de 400 líneas declarado por payload/bindings, fuentes/pins, reconstrucción, preservación y controles; sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I290-I289-IP01-DELIVERY-AUTHORIZATION-REVIEW.md`
- `docs/validation/D5-I290-I289-source-reconstruction.json`
- `docs/validation/D5-I290-I289-documentary-review.json`
- `docs/validation/D5-I290-audit.py`
- `docs/validation/D5-I290-integrity.json`

Commit y push publican el dictamen sin enviar solicitud/handoff, conceder autoridad, obtener material o cerrar IP01/DB01/D5. El avance material pendiente sigue siendo contexto/referencia legítimos o carencia concreta y, para una entrega externa, autoridad/bindings/decisión genuinos completos en su scope.
