# I332 — Revisión IPD06: acción, intentos y reentrada

**Sin defecto documental nuevo encontrado; IPD06 pendiente y no admisión mantenida.** I331 conserva la acción propuesta y sus límites, sin conceder intentos, aprobar endpoints ni realizar entrega. Una decisión nueva exigida ante incertidumbre, parcial, fallo o expiración no concede reintento ni reinicia conteos. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-12-03, Europe/Madrid. Base: `a3714ce2b1b906df089feb38614c0c7b4f12c7bf`. Fecha de revisión, sin acreditar vigencia o recepción.

Se contrasta [I331](D5-I331-IPD06-ACTION-ATTEMPT-EVIDENCE.md) con acción IPD06 de [I319](D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md), unidad I291, [solicitud I289](../validation/D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.json), candidato I303/revisión I304 y continuidad I330. La [reconstrucción separada](../validation/D5-I332-I331-source-reconstruction.json) fija fuentes y criterios; el [dictamen estructurado](../validation/D5-I332-I331-documentary-review.json) registra controles y mutaciones. El [sello](../validation/D5-I332-integrity.json) preserva históricos.

## Acción y límite comprobados

Acción/unidad/requisito exactos, con hashes y pointers originales. Dependencias materiales IPD03, IPD04 e IPD05: pares candidato/revisión actuales I325/I326, I327/I328 e I329/I330 contrastados con sus acciones originales. Son antecedentes documentales, sin binding satisfecho o aprobación genuina. Sólo IPD05 tiene bytes locales disponibles; ello no acredita review genuina del contenido, destinatarios, canal o ámbito de acción.

| Elemento | Resultado documental |
|---|---|
| Acción propuesta | Sólo nota exacta y ocho archivos completos originales; una tentativa por endpoint único explícitamente aprobado en lista finita |
| Máximo por endpoint | 1 propuesto; no concede la tentativa ni significa una tentativa total aprobada |
| Lista aprobada, número de endpoints y techo total aprobados | null; no se infieren del máximo, de aliases, de plantillas vacías o de inventario externo desconocido |
| Intentos reales registrados | 0; sin evento, recibo, grant o envío |
| Mapping propuesto | Finito y distinguido del mapping aprobado; preparación sin exigir IPD03/IPD04/IPD05 ya aprobados, IPD09 previamente concedido o entrega realizada |
| Acción positiva | Exige decisión propia genuina IPD09 con todos los bindings y vigencia, más acción explícita separada autorizada antes de dispatch; sin automatismo tras revisión/decisión/anotación |

IPD09 puede decidir conjuntamente endpoints, acción y los demás bindings exactos. No se crea grant anterior de sí mismo, lista autoaprobada o evento futuro previo para preparar la propuesta. Review documental del mismo asistente no acredita competencia, facultad propia, independencia de actor o aceptación R08.

La unicidad de endpoint/equivalencia de aliases necesita fuente genuina propia: no igualdad de strings ni deduplicación asumida. La unidad de tentativa y las políticas de reintento del proveedor/transporte deben quedar fundadas y decididas dentro del ámbito exacto; no se presumen reintentos internos gratis o fuera del límite. Ambigüedad exigible de conteo, transporte, uso, facultad o vigencia conserva gap/no concedido/no enviado/SD01. Sin crear contador, motor, scheduler, backend, ledger o garantía de servicio, atomicidad o durabilidad.

## Ocho situaciones condicionales

Las ocho guías originales I303 permanecen exactas. En todas: evento real=null, decisión real=null y acción/reintento autorizado=false.

| Situación | Frontera conservada |
|---|---|
| Sin grant genuino o scope finito exacto | No actuar; preparar reglas no exige grant previo, actuar sí |
| Intento futuro autorizado realmente completado | Sólo anotación posterior bajo facultad propia; éxito no concede followup, forward, fetch o nueva tentativa. Acuse no prueba autoridad, autenticidad, intake, contexto verificado o aceptación |
| Incierto | Detener nueva acción; no presumir no entrega ni reset. Nueva decisión exacta propia antes de otra tentativa, no concedida aquí |
| Parcial | Sin completar fragmentos, reenviar archivos restantes o cambiar endpoint automáticamente; nueva decisión exacta y refijación/review si cambia el ámbito |
| Fallido | Sin retry automático o derecho no consumido inferido; conservar fallo/desconocimientos bajo base propia y exigir nueva decisión antes de actuar |
| Expirado | Sin reutilizar/extender autoridad o reintentar automáticamente; vigencia genuina actual y nueva decisión exacta antes de actuar |
| Scope/fuente cambiados | Invalidar reviews afectados antes de avanzar; nuevo ámbito fijo y decisión propia, sin transferencia de aprobación o rebind |
| Igualdad de endpoint/unidad de intento ambiguas | Diferir acción hasta fuente genuina y decisión exacta; sin dedup por strings, retry gratis, atomicidad/durabilidad supuestas o probes de credenciales/red |

Exigir nueva decisión no concede retry ni resetea conteo, reutiliza un grant expirado, atribuye éxito/no entrega o conserva automáticamente un derecho de intento. No se fabrica resultado real de éxito/fallo/rechazo/defer/concesión a partir de estas guías o del PASS.

## Plantillas y reentrada

Plantilla de endpoint original exacta: vacía salvo referencia al payload y máximo propuesto 1. Identidad, endpoint/canal, equivalencias, custodio/facultades, aprobación, vigencia/revocación, restricciones de transporte/conteo, intento y resultado permanecen null. No es lista aprobada, instancia operacional o conteo efectivo.

Guía de fuentes I319 exacta; formulario de review genuina y guía opcional de conteo vacíos, sin reviewer/facultad/fuentes revisadas/razones/cuerpo/provenance reales. Cinco listas reales vacías: mappings genuinos propuestos, reviews de scope, decisiones, intentos y resultados/recibos. Cinco pasos históricos y cuatro disposiciones originales sin realizar/resultados null. Se conserva facultad propia para retener pista/gap no verificados, mantener pendientes ante faltantes exigibles, decisión de suficiencia/IPD09 por actor genuino e invalidación afectada con originales preservados; no nuevas fases o decisiones del asistente.

Primera aportación legítima útil: contexto existente de proyecto/organización y referencia preexistente de mandato/delegación/appointment/gobernanza o función de custodio legítimo, con provenance y base propia de lectura/suministro/custodia, o gap concreto. Puede preceder DB01/IPD/solicitud aprobados, sin emisor identificado o prueba final completa. Formularios opcionales no son intake obligatorio, schema operacional, gate/lote/RT/protocolo/fase de aceptación. Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01.

Referencia esperada no concede consulta/contacto/fetch/acceso privado. Esa ruta exige facultad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, sin bootstrap mediante el grant faltante. No se consulta, busca, contacta ni prueba servicio. «Todavía no está identificada» sigue como nota conversacional, sin persona canónica o fuente de autoridad. Inventario externo desconocido no equivale a cero, respuesta externa, ausencia global o inviabilidad probada.

## Payload y fronteras heredadas

Nota I289 exacta UTF-8/LF de 2505 bytes, raw SHA-256 `7f6502906bd9d6bfe158d4fe005057264965caa44dbea9dd03c53859802d602e`; ocho archivos completos, selección/orden/bytes/hash originales: 839704 bytes. Total bruto 842209, contando repetidos. Sin adjuntos adicionales de candidatos/revisiones recientes, extractos, normalización, dedup, compresión, fragmentación, exportación, transcodificación o serializer/protocolcodec nuevo.

Integridad y disponibilidad locales no acreditan review genuina de contenido/autoridad/scope, autenticidad/identidad/competencia/currentness/independencia/suficiencia/aceptación, cabida efectiva del canal, encoding/envelope, costes Reader/globales, capacidad o CPU/900 segundos. Restricciones exigibles desconocidas conservan gap; sin alterar servicio, payload o cuotas para hacerlo caber.

Diecisiete secciones heredadas y estado negativo I319 exactos, 31 controles propios, diez controles originales de acción, dieciocho fronteras críticas y catorce exclusiones/preparadores intactos. IPD06 no satisface otros IPD/DB01–DB12/EA/RT01/full A01 ni habilita RQ02. RT02–RT05/doce criterios/tres entregables/tres salidas y decisiones genuinas R06/R08 siguen exigidos. Sin nominación/enrollment EA, adopción de scope/intake/verificación/aceptación, W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

IPD11 exige regla/facultad/scope propios antes de decisión positiva; outcome/recibo/ID-tiempo/retorno reales sólo tras entrega futura separadamente autorizada y realizada. No son gap previo o requisito nuevo de entrada/prelaunch/primer grant. No se dispensa la regla previa. Cambios de actor/fuente/cuerpo/scope/epoch/política/validez preservan originales, supuestos, desconocimientos y dependencias e invalidan A01–A08 afectados antes de avanzar con refijación/review/decisión nuevas; sin sobrescritura, supersession, transferencia automática de prueba/aprobación/aceptación o rebind.

Material privado futuro necesita facultad propia de custodia/revisión de contenido/publicación; sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o Reader input/backend/ledger nuevos. Ambos Readers/costes globales/freshness/identidad/crypto/IO/copias/registro-ledger/recibos/salidas duales/limpieza/caps/guards/outputs/cuotas/reservas intactos, sin trabajo gratis. CE12/recibo privado DEFERRED_NOT_AUTHORIZED: cuatro externos previos al claim y construcción protegida one-use como quinto antes del recibo conservados. Claim no es su propia precondición; tras admisión completa y antes de paths/spawn. E06/Q/root/claim/spawn/recibo no son nuevas condiciones de entrada/prelaunch ni conceden retry gratis.

IPD06_satisfied/completed, I319_genuine_action_performed, I291_performed/completed, IPD09_grant, envíos, IP01_completed e IP02_started=false; intentos 0, SD01 activo. Ámbito/lista aprobados, facultades, operador/emisor, vigencia, review/evento/recibo e inventario reales null. Doce IPD/A01–A08/treinta gates/E01–E05 pendientes. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. Sin SOURCE_CAPACITY_VERIFIED/certificado activo o cambios de capture_inputs/bindings activos/autoridad/destinos/cuotas/reservas.

## Validación y publicación

```text
python3 docs/validation/D5-I332-audit.py
PASS_STATIC_SOURCE_ONLY_IPD06_ACTION_ATTEMPT_REENTRY_REVIEW_NO_APPROVAL_ATTEMPT_GRANT_OR_ADMISSION
```

Control propio separado: 27 criterios, 102 mutaciones rechazadas, 1465 pins contra blobs Git de la base y 1150 archivos publicados preservados. Contrasta unidad/dependencias/reglas/situaciones/plantillas/payload/fases/estado y fuente legible; sin importar/ejecutar auditorías históricas o reproducir el generador I331. No es evaluación genuina de autoridad/suficiencia o aceptación independiente.

Publicación global mantiene exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I332. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; diff preparado revisado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios stdlib JSON/Git/hash/texto/mutaciones en memoria e higiene limitada de publicación. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/cualificación/E06, codec/crypto positivos/firma/keygen/enrollment, probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin inspección/limpieza dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por fuentes, pins, preservación y controles de revisión, sin PR solicitado. Se conserva main de la cadena documental autorizada. Rollback limitado a retirar exactamente:

- `docs/design/D5-I332-I331-IPD06-ACTION-ATTEMPT-REENTRY-REVIEW.md`
- `docs/validation/D5-I332-I331-source-reconstruction.json`
- `docs/validation/D5-I332-I331-documentary-review.json`
- `docs/validation/D5-I332-audit.py`
- `docs/validation/D5-I332-integrity.json`

Commit y push publican esta revisión documental; no reciben evidencia externa, conceden contacto/entrega/intentos o cierran IPD06/IP01/DB01/D5. Reentrada mediante contexto/referencia/custodio/gap legítimos bajo base propia, sin aprobación previa añadida.
