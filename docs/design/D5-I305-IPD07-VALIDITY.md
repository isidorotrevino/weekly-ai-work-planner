# I305 — IPD07 candidato: vigencia bajo fuentes propias

**Material candidato IPD07 preparado; vigencia genuina sin verificar y no admisión mantenida.** Se organiza la evidencia requerida de ventana, ámbito, vigencia actual y revocación, sin inventar intervalos o utilizar la fecha del equipo como prueba. IPD07 sigue MISSING_NOT_REVIEWED_NOT_GRANTED: no hay fuente genuina recibida, revisión competente, intervalo aprobado o permiso de entrega. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-11-29, Europe/Madrid. Base: `e0ba5cd4f97f504ec68a11c1106ff4d202baa73d`. Esta fecha y zona son metadatos de preparación; no fijan ventana o vigencia de una autorización.

English: IPD07 validity evidence candidate prepared. Genuine authorization window, scope, currentness and revocation remain unknown and unverified; no delivery grant or admission is created.

El [candidato estructurado](../validation/D5-I305-IPD07-VALIDITY-CANDIDATE.json) conserva la unidad IPD07 de [I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), el requisito original de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y la continuidad de [I304](D5-I304-I303-IPD06-ACTION-ATTEMPT-LIMITS-REVIEW.md). El [control](../validation/D5-I305-preparation-check.json) y el [sello](../validation/D5-I305-integrity.json) fijan fuentes, límites y preservación.

## Material requerido y dependencia

IPD01 es la única dependencia de preparación declarada por I291. Su [candidata I293](D5-I293-IPD01-ISSUER-PREEXISTING-AUTHORITY.md) y [revisión I294](D5-I294-I293-IPD01-ISSUER-AUTHORITY-REVIEW.md) son base documental: no aportan emisor/facultad preexistente genuinos ni revisión propia competente. El enlace a esa dependencia no la satisface. Una pista legítima o carencia puede aportarse antes de identificar/revisar al emisor o conceder IPD09; la acción positiva conserva todos sus requisitos genuinos propios.

| Ficha | Evidencia a conservar si se aporta legítimamente | Frontera |
|---|---|---|
| V01 fuente y facultad | Cuerpo/cadena preexistentes, autoridad/custodio, procedencia y base propia de lectura/suministro | Candidato documental no es facultad genuina; no crear declaración retroactiva |
| V02 ventana y límites | Cláusulas de intervalo y su interpretación temporal fundada en fuentes | Inicio/fin/duración/zona/inclusividad desconocidos siguen desconocidos; sin TTL/plazo inventado o vigencia ilimitada por faltar fin |
| V03 ámbito exacto | Correspondencia de vigencia con emisor/operador/destinatario/canal/payload/acción | No transferir intervalos o autoridad entre fuentes, actores o endpoints distintos |
| V04 vigencia actual | Base genuina de currentness, aplicabilidad y procedencia, con revisión propia | Fecha host/Git/metadato/hash/disponibilidad/silencio no prueban facultad activa |
| V05 revocación | Condiciones de revocación/suspensión/retirada y evidencia aplicable de estado bajo ámbito propio | No recibir revocación no prueba ausencia de revocación; desconocido no equivale a vigente |
| V06 consistencia y cambios | Reconciliación de cláusulas/fuentes completas con identidades/facultades/canal y cambios | Fuente requerida desconocida/expirada/revocada/incompatible mantiene pendiente; invalidar afectados sin transferencia/rebind |
| V07 revisión y decisión | Actor competente/elegible bajo autoridad propia, fuentes, razones y límites aplicables | Sólo decisión conjunta genuina IPD09 vincula intervalo real si es genuino; sin grant previo circular |

Las siete fichas tienen material/review reales null y verified=false. No se asigna humano, custodio, fuente o tipo de actor ficticios. Coherencia con fuentes del operador, destinatarios y canal es requisito del ámbito genuino, no una ampliación de las dependencias materiales I291 o una nueva fase de aceptación.

## Formularios y pasos futuros

El formulario de fuente conserva vacíos cuerpo/locator/provenance, base propia de lectura/suministro/custodia, emisor/cadena preexistente, cláusulas de ventana/scope/límites, semántica temporal fundada en fuentes, base de currentness, condiciones/estado de revocación, consistencia y carencias. Verificación genuina realizada=false. No presupone que las fuentes expresen todas sus condiciones como fechas: se conserva su significado propio y se deja pendiente cualquier restricción requerida aún sin resolver.

El formulario de review propia mantiene actor/elegibilidad/facultad, razones y cuerpo/provenance null, fuentes revisadas vacías y decisión creada=false. Seis listas reales —fuentes, evidencia de currentness/revocación, reviews, decisiones razonadas, gaps/cambios y entregas/recibos— siguen vacías. No recibido no es una declaración UNKNOWN/NOT_AVAILABLE o un inventario externo cero.

Cinco pasos condicionales, todos performed=false y actual_result=null:

1. Conservar requisito original y requisitos de fuente IPD01 como ámbito candidato; recibir pista/gap legítimos sin inferir autoridad o exigir grant previo.
2. Si se aportan legítimamente fuentes genuinas existentes bajo base propia de lectura/suministro, conservar originales, cláusulas, procedencia y desconocimientos de ventana/scope/currentness/revocación. No obtenerlos mediante contacto/fetch/polling/probes autorizados por este plan.
3. Relacionar límites temporales/currentness/revocación fundados con fuentes completas de emisor/operador/destinatarios/canal/payload/acción. Desconocido requerido, expirado, revocado o incompatible mantiene pendiente; sin fecha host, plazo/schedule o garantía temporal inventados.
4. Obtener revisión genuina de actor competente/elegible bajo facultad propia con fuentes y razones. IPD09 podrá vincular conjuntamente el intervalo de autorización sólo si es genuino, sin aprobación previa de sí misma o entrega realizada como precondición.
5. Conservar gaps/cambios e invalidar A01–A08 afectados antes de avanzar; refijar/revisar y exigir nueva decisión exacta propia cuando corresponda. Sin renovación/extensión/retry/dispatch o transferencia automáticos; outcome real sólo después de entrega futura separadamente autorizada y realizada.

El candidato no fija un deadline para obtener evidencia, tiempo de refresco, TTL, frecuencia de consulta, reloj, scheduler o garantía de servicio. Tampoco autoriza renovación/reutilización por caducidad, fallo, entrega parcial o incertidumbre. I289/IPD06 conservan una tentativa por endpoint único explícitamente aprobado en lista finita y decisión nueva exacta antes de otra acción en esos casos; exigirla no la concede.

## Estado y límites conservados

Autoridad/custodio, ventana/scope/límites reales, tiempos/semántica reales, currentness, revocación, consistencia, inventario externo y review propia siguen null. IPD07_satisfied, I291_unit_performed_or_completed, IPD09_grant y envíos falsos; intentos cero, SD01 activo. Cero actividad no demuestra inexistencia externa de fuentes, vigencia ilimitada, ausencia de revocación o permiso vigente. El mismo asistente/plantilla/PASS no sustituye review genuina competente, independencia de actor o aceptación R08.

Se conservan exactamente límites de acción I289, solicitud/namespace/listas originales, fichas I287, paquete I285 vacío, seis pasos/ocho HC pendientes y primera entrada/reentrada originales. Preparar contexto/referencia/custodio/gap legítimos no requiere DB01/IPD/solicitud aprobados. Consulta externa/contacto/fetch/acceso privado/verificación adicional requieren autoridad independiente y ámbito exacto propios de actor/fuente/canal/finalidad/datos/costes/acceso; no se autorizan ni realizan. Sin nuevos gates, lotes, RT o fases de entrada/aceptación.

IPD11 conserva regla de trace/incertidumbre y facultad propia revisables antes de decisión; outcome/recibo/tiempo reales siguen diferidos hasta entrega genuinamente autorizada y realizada. IPD12 no exige ese evento futuro aún no debido para el primer grant y no elimina la regla previa o evidencia de bindings requerida. IPD07 no satisface otros IPD/DB01–DB12 ni nomina/enrola EA01/R06/R08, adopta scope, concede intake/verificación/aceptación, completa RT01/full A01 o habilita RQ02. RT02–RT05, criterios/entregables/salidas y decisiones genuinas siguen exigidos.

Dieciocho fronteras críticas y catorce exclusiones/preparadores aplicables intactos: sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02. Cambio de fuente/actor/cuerpo/scope/epoch/política/validez invalida A01–A08 afectados antes de avanzar, sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación o rebind activo. No se crea autoridad prospectiva como prueba retroactiva.

Claims/digest bruto declarado o recalculado/canónico/firma permanecen separados de autenticidad, identidad, facultad, currentness, independencia y aceptación. Hash/locator/disponibilidad no prueban acceso legítimo o fuente vigente. Material privado futuro requiere custodia/revisión de contenido/publicación propias, sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o nuevo Reader input/ledger/custodia intrínseca/binding activo.

Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos; sin inputs/trabajo gratis o prueba de envelope/encoding/expansión/transporte/capacidad/CPU/servicio de 900 segundos. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos, IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. CE12/recibo privado siguen diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch, claim no es su propia precondición.

## Validación y publicación

```text
python3 docs/validation/D5-I305-audit.py
PASS_STATIC_SOURCE_ONLY_IPD07_VALIDITY_CANDIDATE_PREPARED_NO_CURRENTNESS_WINDOW_REVOCATION_OR_GRANT_VERIFIED_NOT_ADMITTED
```

Control de preparación propio: 1330 entradas fijadas contra blobs Git de la base, 1015 archivos publicados preservados y 51 mutaciones rechazadas. Comprueba dependencia IPD01, siete fichas, dos formularios, seis listas, cinco pasos, diecisiete controles y estado desconocido/no concedido. Es comprobación de contrato exacto y mutaciones documentales, no revisión semántica independiente, verificación genuina de vigencia o prueba de componente. Sin importar/ejecutar auditorías históricas.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I305. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles propios documentales JSON/Git/hash/mutaciones e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin cambiar cuotas/reservas/capture_inputs/certificado/bindings activos/autoridad/destinos, inspeccionar/limpiar dev/run_data/D4 o reanudar I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por fuentes/pins, fichas de ventana/currentness/revocación y preservación/controles. Sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I305-IPD07-VALIDITY.md`
- `docs/validation/D5-I305-IPD07-VALIDITY-CANDIDATE.json`
- `docs/validation/D5-I305-preparation-check.json`
- `docs/validation/D5-I305-audit.py`
- `docs/validation/D5-I305-integrity.json`

Commit y push publican el candidato documental: no verifican vigencia/revocación, fijan intervalo aprobado, conceden permiso, ejecutan entrega o cierran IPD07/IP01/DB01/D5.
