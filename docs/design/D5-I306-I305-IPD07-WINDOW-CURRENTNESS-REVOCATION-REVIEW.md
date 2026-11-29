# I306 — Revisión IPD07: ventana, vigencia y revocación

**Sin defecto documental nuevo encontrado; IPD07 pendiente y no admisión mantenida.** I305 conserva los requisitos originales de ventana/ámbito, vigencia actual y revocación bajo fuentes propias genuinas. No aporta esas fuentes o una revisión competente, no fija intervalo aprobado y no concede permiso de entrega. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-11-29, Europe/Madrid. Base: `0175bb511c8699d824ee41280d518d29d4dc2221`. Fecha y zona de esta revisión son metadatos; no prueban vigencia o ventana de autorización.

English: No new documentary defect found in I305 window, currentness and revocation boundaries. IPD07 remains pending; genuine validity verification, authorization interval, delivery grant and admission are not established.

Se contrasta [I305](D5-I305-IPD07-VALIDITY.md) con IPD07 de [I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), el requisito original de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y la continuidad de [I304](D5-I304-I303-IPD06-ACTION-ATTEMPT-LIMITS-REVIEW.md). La [reconstrucción separada](../validation/D5-I306-I305-source-reconstruction.json) fija fuentes y 34 criterios. El [dictamen estructurado](../validation/D5-I306-I305-documentary-review.json) recoge resultados y 73 mutaciones rechazadas; el [sello](../validation/D5-I306-integrity.json) conserva los históricos.

## Resultado de las siete fichas

| Ficha | Frontera revisada | Resultado y pendiente genuino |
|---|---|---|
| V01 fuente/facultad | Cadena preexistente genuina, autoridad/custodio, base propia de lectura/suministro y procedencia | IPD01 conserva su unidad y candidata I293/revisión I294; no aportan facultad genuina o declaración retroactiva |
| V02 ventana/límites | Intervalo y semántica temporal fundados en fuentes | Inicio/fin/duración/zona/inclusividad desconocidos; sin TTL/plazo inventado o vigencia ilimitada por faltar fin |
| V03 ámbito | Consistencia con emisor/operador/destinatarios/canal/payload/acción | Sin transferir intervalo/facultad entre fuentes, actores o endpoints distintos |
| V04 vigencia actual | Base genuina de currentness, aplicabilidad, procedencia y revisión propia | Fecha host/Git/metadatos/hash/disponibilidad/silencio no prueban facultad activa |
| V05 revocación | Condiciones de revocación/suspensión/retirada y evidencia aplicable de estado bajo ámbito propio | No recibir revocación no demuestra no revocación; desconocido sigue desconocido |
| V06 consistencia/cambios | Fuentes completas, límites y correspondencia con identidades/facultades/canal | Fuente requerida desconocida, expirada, revocada o incompatible mantiene pendiente; invalidar afectados sin transferencia/rebind |
| V07 revisión/decisión | Actor competente/elegible bajo facultad propia, fuentes completas y razones | Review genuina ausente; sólo decisión conjunta genuina IPD09 vincula intervalo real si es genuino |

IPD01 sigue siendo la única dependencia material de preparación I291. Consistencia con fuentes de operador/destinatarios/canal no añade dependencias de aprobación o una fase de aceptación. Una pista legítima o gap puede aportarse antes de identificar/revisar al emisor o conceder IPD09. La decisión conjunta puede vincular los materiales exactos sin aprobación previa de sí misma o entrega realizada como precondición.

## Ventana y estado actual no se deducen de metadatos

I305 conserva las cláusulas y su significado propio: no exige que toda condición sea una fecha o un nuevo formato de reloj. Su fecha/zona de preparación son metadatos. El formulario de semántica temporal permanece vacío, sin conversión, normalización o validación de reloj ejecutadas. Desconocimientos requeridos quedan pendientes: no se convierten en cero, vigencia ilimitada, estado válido o ausencia de revocación.

No existe regla que convierta la fecha del host, tiempo de Git, disponibilidad de bytes, digest, edad del documento o silencio en currentness. Tampoco se supone que no recibir un aviso de revocación demuestre autoridad activa. Condiciones y estado de revocación necesitan fuentes genuinas aplicables y revisión propia con procedencia y razones. Esta revisión documental no obtiene ni verifica esa evidencia.

No se inventan inicio, fin, duración, timezone de autorización, inclusividad, deadline para aportar evidencia, TTL, tiempo de refresco, polling, schedule o garantía temporal. Fuente requerida desconocida/expirada/revocada/incompatible mantiene pendiente la acción. No se crea servicio de reloj, timer, scheduler, verificador de plataforma, ledger o motor de entrega para resolverlo.

Cambios de fuente/actor/cuerpo/scope/epoch/política/validez invalidan A01–A08 afectados antes de avanzar; refijación, revisión y nueva decisión exacta propia cuando corresponda. Sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación, rebind, renovación/extensión/retry/dispatch o reuso de facultad vencida. Exigir una decisión nueva no la concede.

## Estado conservado y siguiente material útil

Las siete fichas mantienen fuente/review null y verified=false. Dos formularios vacíos: fuente de validez y review genuina, sin actor/facultad/razones/cuerpo/provenance reales o verificación/decisión creadas. Seis listas reales de fuentes/evidencia/reviews/decisiones/gaps-cambios/entregas-recibos vacías; cinco pasos futuros sin realizar/resultados null.

Autoridad/custodio, ventana/scope/límites, semántica temporal, currentness, revocación, consistencia, inventario externo y review propia siguen null. IPD07_satisfied, I291_unit_performed_or_completed, IPD09_grant y envíos falsos; intentos cero y SD01 activo. Cero actividad o no recibido no son inventario externo cero o declaración UNKNOWN/NOT_AVAILABLE. El mismo asistente/plantilla/PASS no aporta independencia de actor, review competente o aceptación R08.

El material útil pendiente sigue siendo fuente genuina existente o referencia legítimamente aportada bajo base propia de lectura/suministro/custodia, con cláusulas, procedencia y carencias concretas de ventana/scope/currentness/revocación para review competente. No se exige grant previo para reportar una pista legítima. Consulta externa/contacto/fetch/acceso privado/verificación adicional requieren autoridad independiente y ámbito exacto propios de actor/fuente/canal/finalidad/datos/costes/acceso; esta revisión no los autoriza ni realiza.

Solicitud/namespace/listas originales I289, límites de acción, fichas I287, paquete I285 vacío, seis pasos/ocho HC, primera entrada/reentrada y full A01 permanecen intactos. IPD07 no sustituye otros IPD o DB01–DB12 ni nomina/enrola EA01/R06/R08, adopta scope, concede intake/verificación/aceptación, completa RT01/full A01 o habilita RQ02. RT02–RT05, criterios/entregables/salidas y decisiones genuinas requeridas siguen pendientes. Sin nuevos gates, lotes, RT o fases de entrada/aceptación.

IPD11 mantiene regla de trace/incertidumbre y autoridad propias revisables antes de decidir; outcome/recibo/tiempo reales sólo después de entrega futura separadamente autorizada y realizada. IPD12 no exige ese evento aún no debido para el primer grant ni elimina la regla o evidencia previa requerida. I289/IPD06 conservan una tentativa por endpoint único explícitamente aprobado en lista finita, sin retry/followup/forward/extra/fetch automático; incertidumbre/parcial/fallo/expiración exige decisión nueva exacta antes de actuar, sin garantía de atomicidad/durabilidad/transporte.

Dieciocho fronteras críticas y catorce exclusiones/preparadores aplicables intactos: sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02. Hash bruto/claims/canónico/firma no prueban autenticidad, identidad, facultad, currentness, competencia, independencia, acceso legítimo o aceptación. Material privado futuro requiere custodia y revisión de contenido/publicación propias, sin auto-commit o credenciales/cuerpos privados/conversaciones/logs publicados, nuevo Reader input/ledger/custodia intrínseca/binding activo.

Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o prueba de transporte/envelope/encoding/expansión/capacidad/CPU/servicio de 900 segundos. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos, IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. CE12/recibo privado siguen diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch y claim no es su propia precondición.

## Validación y publicación

```text
python3 docs/validation/D5-I306-audit.py
PASS_STATIC_SOURCE_ONLY_IPD07_WINDOW_CURRENTNESS_REVOCATION_REVIEW_NO_VALIDITY_VERIFICATION_GRANT_OR_ADMISSION
```

Control separado propio: 34 criterios, 73 mutaciones rechazadas, 1335 pins contra blobs Git de la base y 1020 archivos publicados preservados. Contrasta fuentes/pointers, dependencia IPD01, cláusulas de siete fichas, dos formularios, seis listas, cinco pasos y diecisiete controles. No importa/ejecuta auditorías históricas ni afirma reproducir el generador exacto de I305. No es revisión genuina independiente de autoridad, prueba de vigencia o comportamiento de componente.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I306. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios JSON/Git/hash/pointers/texto/mutaciones e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin cambiar cuotas/reservas/capture_inputs/certificado/bindings activos/autoridad/destinos, inspeccionar/limpiar dev/run_data/D4 o reanudar I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por revisión de cláusulas/estado/fuentes, pins, preservación y controles. Sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I306-I305-IPD07-WINDOW-CURRENTNESS-REVOCATION-REVIEW.md`
- `docs/validation/D5-I306-I305-source-reconstruction.json`
- `docs/validation/D5-I306-I305-documentary-review.json`
- `docs/validation/D5-I306-audit.py`
- `docs/validation/D5-I306-integrity.json`

Commit y push publican la revisión documental; no verifican vigencia/revocación, fijan intervalo aprobado, conceden permiso, ejecutan entrega o cierran IPD07/IP01/DB01/D5.
