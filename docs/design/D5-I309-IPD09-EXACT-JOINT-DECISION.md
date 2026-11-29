# I309 — IPD09 candidato: decisión conjunta exacta sin concederla

**Candidato documental de decisión conjunta preparado; ninguna decisión genuina creada y no admisión mantenida.** Se fijan once dependencias materiales, tres opciones condicionales y nueve fichas de vinculación para revisión propia competente. No se autoriza, rechaza o aplaza genuinamente por cuenta de un actor desconocido. IPD09 sigue MISSING_NOT_REVIEWED_NOT_GRANTED; IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-11-29, Europe/Madrid. Base: `421b6708c8cbc80ea9e35083b36b75cfbc5eb0e4`. Fecha de preparación, no ventana de autorización o prueba de vigencia.

English: Exact joint-decision candidate prepared. All authorize/reject/defer options remain conditional; no genuine competent decision, authority grant, dispatch or admission is created.

El [candidato estructurado](../validation/D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json) conserva IPD09 de [I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), el requisito original de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y la continuidad de [I308](D5-I308-I307-IPD08-DENIALS-DOCUMENTARY-SCOPE-REVIEW.md). El [control](../validation/D5-I309-preparation-check.json) y el [sello](../validation/D5-I309-integrity.json) fijan fuentes, estado y preservación.

## Once dependencias de material, sin flags preaprobados

I291 exige material/reglas de **IPD01–08 e IPD10–12**, completos y realmente suficientes en el mismo ámbito exacto. Cada ficha conserva unidad íntegra I291 y fuente I289. IPD09 no es dependencia de sí misma; las aprobaciones de bindings y endpoints pueden expresarse conjuntamente en la decisión genuina. No se exigen un grant anterior IPD09, lista de endpoints ya aprobada o entrega realizada para preparar o decidir por primera vez.

| Material | Base documental fijada | Pendiente genuino |
|---|---|---|
| IPD01 emisor/facultad | I293/I294 | Humano canónico, cadena preexistente propia completa, competencia/scope/currentness/revocación/procedencia |
| IPD02 operador | I295/I296 | Operador accountable/elegible, nombramiento/facultad y consistencia con emisor |
| IPD03 destinatarios | I297/I298 | Humanos/aliases/función/contacto legítimo fundados, sin inferencia por endpoints |
| IPD04 canal/endpoints/custodio | I299/I300 | Lista finita exacta propuesta, igualdad de endpoints fundada, canal/custodio/uso y restricciones requeridas |
| IPD05 payload | I301/I302 | Bytes locales fijados no son review genuina de contenido, facultad o cabida de transporte |
| IPD06 acción | I303/I304 | Ámbito cerrado/una tentativa por endpoint y límites revisados/incorporados bajo autoridad propia |
| IPD07 vigencia | I305/I306 | Ventana/scope/límites/currentness/revocación genuinos, sin fecha host o plazo inventado |
| IPD08 denegaciones | I307/I308 | Exclusiones completas revisadas e incorporadas sin facultades posteriores implícitas |
| IPD10 cambios | Regla original I289/I291 íntegra | Cambio/invalidez/refijación/review/decisión nueva antes de actuar; no instancia de cambio inventada |
| IPD11 trace/outcome | Regla original I289/I291 y separación previa/posterior | Regla/autoridad propias revisables antes; outcome real sólo tras entrega autorizada y realizada |
| IPD12 faltantes | Regla original I289/I291 íntegra | Faltantes realmente exigidos antes de decidir, sin aprobar huecos o exigir evento futuro aún no debido |

Las ocho primeras fichas enlazan candidatas/revisiones documentales; las tres últimas conservan las reglas originales sin afirmar candidatas dedicadas o revisión genuina. Todas mantienen review/aprobación genuina de mismo scope null y binding_satisfied=false. Su preparación y presencia local no demuestran suficiencia material o flags satisfechos. Las nueve fichas siguientes organizan la vinculación requerida; no añaden bindings IPD, gates, lotes, RT o fases de entrada/aceptación.

## Nueve fichas de vinculación exacta

| Ficha | Cuerpo/fuentes/razones requeridos para review propia |
|---|---|
| B01 actor/facultad | Humano preexistente canónico competente/elegible y cadena completa de facultad propia exacta de contacto documental, ámbito/vigencia/revocación/provenance |
| B02 material en mismo scope | Fuentes completas con cuerpos/locators/bytes/digests/provenance, razones de suficiencia y gaps de IPD01–08/10–12; sin aprobación prestada |
| B03 operador/destinatarios/endpoints/canal | Identidades y facultades, lista finita exacta propuesta, igualdad fundada de endpoints, canal/custodio/uso y restricciones de transporte requeridas; aprobación conjunta permitida |
| B04 payload | Nota exacta y ocho archivos completos originales I289, IDs/paths/bytes/digests y repeticiones; sin adjuntos de candidatas/reviews posteriores o transformación |
| B05 intervalo/ámbito/vigencia | Ventana/límites/currentness/revocación propios fundados en fuentes, coherentes con actores/canal/payload/acción; no fecha host/Git o silencio como prueba |
| B06 acción/denegaciones | Una tentativa por endpoint único explícitamente aprobado en lista finita, sólo payload exacto y denegaciones íntegramente incorporadas; sin extras/retry/followup/forward/fetch automático |
| B07 cambios/trace/faltantes | IPD10 invalidación/decisión nueva, IPD11 regla de trace/incertidumbre y autoridad previas, IPD12 faltantes realmente exigidos; evento real diferido |
| B08 cuerpo razonado/procedencia | Opción real autorizar/rechazar/aplazar y razones trazables, autoridad propia, cuerpo/locator/bytes/digest/provenance y límites; no booleano/PASS/aprobación genérica |
| B09 acción separada | Ninguna acción automática; autorización explícita genuina de la acción separada antes de dispatch, cambios invalidan review y requieren decisión nueva exacta |

Nueve actual_genuine_binding_or_review null y complete_or_approved=false. No se asigna actor, intervalo, endpoint, reasoned body, digest de evidencia o facultad ficticios. Hash/localizador/claims declarados/brutos/canónicos/firma se distinguen de autenticidad, identidad, competencia, facultad, currentness, independencia y aceptación. No se crea declaración retroactiva o autoridad por Git/licencia/usuario/asistente/chat.

Nota 2505 bytes UTF8/LF y ocho archivos 839704 bytes se conservan desde I289, total bruto 842209 con repetición contada. Sin normalizar/exportar/deduplicar/comprimir/split/transcodificar, añadir archivos o ejecutar codec. Bytes locales no son revisión genuina de contenido para destinatarios, autenticidad de fuente, encoding/envelope/expansión/cabida/count/tipos de transporte, coste Reader/referencias globales/capacidad/CPU/servicio900. Restricciones requeridas aún desconocidas mantienen pendiente la acción; sin cuotas/servicios nuevos para hacer caber el payload.

## Tres opciones condicionales, ninguna seleccionada

| Opción original I289 | Condición y frontera |
|---|---|
| AUTHORIZE_EXACT_FULLY_BOUND_DOCUMENTARY_DELIVERY | Sólo actor genuino preexistente competente bajo facultad propia exacta, con material suficiente completo en mismo scope, fuentes/razones/currentness y todos los bindings requeridos, puede autorizar únicamente nota/ocho archivos, operador/destinatarios/endpoints/canal/custodio/intervalo/acción/controles exactos. Puede expresar aprobaciones conjuntamente, sin waiver de desconocimientos requeridos |
| REJECT_WITH_TRACEABLE_REASON | Rechazo genuino sólo por actor bajo autoridad propia, con cuerpo, fuentes/procedencia y razones trazables reales. No se inventa rechazo/razón/recibo ni concede dispatch/retry |
| DEFER_MISSING_BINDINGS | Aplazamiento genuino sólo bajo autoridad propia y razones sobre fuentes/bindings/currentness/scope/restricciones realmente exigidos. Los gaps documentales actuales/no concedido no son esa decisión humana. No añadir outcome futuro aún no debido como faltante previo |

Tres actual_selected=false, actual_actor_body_or_reason null, actual_grant=false y dispatch_authorized_by_candidate=false. El dictamen actual de no admisión permanece como estado documental; no suplanta ninguna decisión genuina de las tres opciones. Falta de fuente/binding/facultad/currentness/scope/restricción requerida no permite inferir grant o aprobar huecos, ni obliga al asistente a fabricar un rechazo/aplazamiento genuino.

Formulario de cuerpo de decisión: actor/elegibilidad/facultad preexistente, suficiencia/gaps, operador/destinatarios/endpoints/canal/custodio/uso, payload, ventana/scope/currentness/revocación, acción/denegaciones/cambios/trace/faltantes, opción/razones y cuerpo/locator/bytes/digest/provenance reales null; fuentes revisadas vacías y revisión/decisión genuina creada=false. Es guía documental, no schema de protocolo, firma, verificador o motor de decisión.

## Trace previo y dispatch posterior

IPD11 exige regla de trace/incertidumbre y facultad/ámbito propios revisables antes de una decisión positiva. Su outcome/recibo/tiempo reales siguen null/diferidos hasta entrega futura genuinamente autorizada y realizada. No se requieren para primer grant, dependencia de preparación o entrada/prelaunch; ausencia de regla/ámbito previos sí mantiene pendiente. IPD12 se refiere a bindings realmente exigidos antes de decidir y no convierte evento futuro aún no debido en falta previa.

Ninguna acción sigue automáticamente a recopilar material, revisar o decidir. Se conserva la exigencia I291 de acción explícita separada genuinamente autorizada antes de dispatch, sin crear nueva fase de aceptación/gate/RT. Autorización/instrucción de dispatch real null; sin ejecutor, canal, endpoint, ledger, custodia intrínseca, recibo o mecanismo. Acuse/transporte no prueba autoridad/autenticidad/intake/contexto verificado/aceptación. Incertidumbre/parcial/fallo/expiración necesita decisión nueva exacta antes de otra acción, sin retry gratuito o garantía de atomicidad/durabilidad/transporte; exigir decisión nueva no la concede.

## Cinco pasos futuros y estado conservado

1. Conservar requisito IPD09 y once unidades/reglas originales como material candidato, incluidas IPD10–12 sin atribuir candidatas dedicadas o aprobación. Sin grant previo para preparar.
2. Si se aportan legítimamente fuentes completas genuinas bajo base propia de acceso/procedencia, relacionar cuerpos/razones con el mismo scope exacto y gaps exigibles; sin lookup/contacto/fetch/probe o fuentes/actores inventados para obtenerlos.
3. Actor preexistente genuino competente bajo facultad propia revisará suficiencia/currentness/restricciones y reglas requeridas; podrá expresar aprobaciones de bindings/endpoints conjuntamente, sin IPD09 previo o outcome futuro real como precondición.
4. Sólo actor genuino crea cuerpo razonado exacto de autorizar/rechazar/aplazar con autoridad, fuentes/locators/bytes/digests/provenance y límites propios. Esta preparación no lo hace; falta exigible mantiene no concedido, sin PASS/aprobación genérica/rechazo ficticio.
5. Conservar originales/gaps/cambios e invalidar A01–A08 afectados antes de avanzar; refijar/revisar y decidir de nuevo cuando corresponda. Sin acción automática tras decisión; acción explícita separada autorizada antes de dispatch, outcome sólo tras entrega autorizada y realizada, sin retry gratuito/publicación automática de respuestas.

Cinco performed=false/resultados null. Seis listas reales de material genuino/reviews/cuerpos de decisión/aprobaciones de bindings-endpoints/autorizaciones de dispatch/entregas-recibos-retornos de contexto vacías. Regla original disponible localmente=true, distinta de suficiencia genuina o decisión. Actor/facultad/suficiencia/review/opción/cuerpo/endpoints aprobados/intervalo-scope/inventario externo siguen null. IPD09_satisfied, I291_unit_performed_or_completed, actual_genuine_grant y envíos falsos; intentos cero, SD01 activo. Cero actividad no es inventario externo cero o declaración UNKNOWN/NOT_AVAILABLE. Mismo asistente/plantilla/PASS no aporta review competente, independencia de actor o aceptación R08.

Primera entrada/reentrada, solicitud/namespace/listas I289, fichas I287, paquete I285 vacío y seis pasos/ocho HC pendientes intactos. Aportar contexto/referencia/custodio/gap legítimos no requiere DB01/IPD aprobados; ruta externa/contacto/fetch/acceso privado/verificación adicional necesita autoridad independiente y ámbito exacto propios de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante. No se realiza ni autoriza. Material privado futuro necesita custodia/revisión de contenido/publicación/facultad propias, sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o nuevo Reader input.

IPD09 sólo trata permiso de contacto documental exacto, distinto de DB01–DB12 originales y sin transferencia de scope. No nomina/enrola EA01/R06/R08, adopta scope, concede intake/verificación/aceptación, completa RT01/full A01, habilita RQ02/CE12/PJC115-R2 o ejecución. RT02–RT05/criterios/entregables/salidas/decisiones genuinas siguen exigidos. Sin nuevos gates/lotes/RT/fases de entrada/aceptación. Dieciocho fronteras críticas y catorce exclusiones/preparadores aplicables intactos, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

Cambios de nota/archivo/digest/actor/destinatario/canal/endpoint/custodio/scope/epoch/política/validez invalidan A01–A08 afectados antes de avanzar, con refijación/review/decisión nueva antes de actuar, sin sobrescritura/supersession/transferencia automática de pruebas/aprobaciones/aceptaciones o rebind activo. Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o prueba de recursos/900 segundos. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos, IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. CE12/recibo privado diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch y claim no es su propia precondición.

## Validación y publicación

```text
python3 docs/validation/D5-I309-audit.py
PASS_STATIC_SOURCE_ONLY_IPD09_EXACT_JOINT_DECISION_CANDIDATE_PREPARED_NO_GENUINE_DECISION_GRANT_OR_DISPATCH_NOT_ADMITTED
```

Control propio: 1350 pins contra blobs Git de la base, 1035 archivos publicados preservados y 83 mutaciones rechazadas. Comprueba once dependencias, tres opciones, nueve fichas, formulario de decisión/dispatch, seis listas, cinco pasos y veintiún controles. Es control de contrato exacto/mutaciones documentales, no revisión semántica independiente, suficiencia genuina, autoridad o decisión competente. No importa/ejecuta auditorías históricas.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I309. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios JSON/Git/hash/mutaciones e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin cambiar cuotas/reservas/capture_inputs/certificado/bindings activos/autoridad/destinos, inspeccionar/limpiar dev/run_data/D4 o reanudar I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por once dependencias, opciones/bindings exactos, fuentes/pins, preservación y controles. Sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I309-IPD09-EXACT-JOINT-DECISION.md`
- `docs/validation/D5-I309-IPD09-EXACT-JOINT-DECISION-CANDIDATE.json`
- `docs/validation/D5-I309-preparation-check.json`
- `docs/validation/D5-I309-audit.py`
- `docs/validation/D5-I309-integrity.json`

Commit y push publican el candidato documental; no crean decisión genuina de autorizar/rechazar/aplazar, conceden permiso, ejecutan dispatch/entrega, publican respuestas o cierran IPD09/IP01/DB01/D5.
