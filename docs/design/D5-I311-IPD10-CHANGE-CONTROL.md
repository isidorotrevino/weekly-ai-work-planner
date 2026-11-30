# I311 — IPD10 candidato: originales, cambios e invalidación

**Regla candidata de control de cambios preparada; ningún cambio genuino recibido/aplicado, impacto evaluado o decisión nueva creada. No admisión mantenida.** Se conserva la trazabilidad antes/después y se exige invalidar revisiones afectadas, refijar y obtener revisión competente/decisión propia nueva antes de actuar. IPD10 sigue MISSING_NOT_REVIEWED_NOT_GRANTED; IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-11-30, Europe/Madrid. Base: `bb028485251d794ab588ae3adc1836113979ab1a`. Fecha de preparación, no fecha de cambio genuino o ventana de autorización.

English: IPD10 change-control candidate prepared. Originals and proposed before/after claims stay separate; no genuine change, impact assessment, invalidation decision, approval transfer or active rebind is performed.

El [candidato estructurado](../validation/D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json) conserva IPD10 de [I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), el requisito original de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y la continuidad de [I310](D5-I310-I309-IPD09-JOINT-DECISION-DISPATCH-REVIEW.md). El [control](../validation/D5-I311-preparation-check.json) y el [sello](../validation/D5-I311-integrity.json) fijan fuentes y preservación. Cero dependencias materiales de preparación I291; definir esta regla no exige IPD09 previamente aprobado ni entrega realizada.

## Once disparadores originales

Cada ficha enlaza por path/hash/pointer el requisito IPD10 íntegro. Su regla común: conservar originales y propuesta cambiada con fuentes/claims antes/después trazables, invalidar revisiones afectadas antes de avanzar, obtener review competente propia y decisión nueva exacta antes de actuar, sin supersession/transferencia/rebind automáticos.

| Ficha | Cambio de | Aplicación de la regla candidata |
|---|---|---|
| T01 | Nota | Conservar texto/bytes/claims originales y propuestos separados; no sustituir por última versión sin revisión |
| T02 | Archivo | Conservar archivo completo original y propuesta exacta; no reemplazo/exportación/adjunto nuevo automático |
| T03 | Digest | Conservar claims declarados/brutos/canónicos/firma y sus fuentes por separado; cambio de digest no concede autenticidad/facultad |
| T04 | Destinatario | Identidad/aliases/contacto/ámbito deben revisarse bajo fuentes propias; sin transferir permiso entre personas |
| T05 | Canal | Revisar facultad/restricciones y ámbito afectados; sin seleccionar/provisionar canal |
| T06 | Endpoint | Revisar identidad/igualdad fundada/lista finita y límites afectados; sin dedup o sustitución implícitos |
| T07 | Custodio | Revisar fuentes/facultad de custodia/uso y ámbito afectado; sin custodia intrínseca o backend nuevos |
| T08 | Operador | Revisar identidad/accountability/elegibilidad/facultad y correspondencia con ámbito; sin nombramiento/enrollment |
| T09 | Emisor | Revisar humano/cadena preexistente/facultad propia y currentness; sin autoridad retroactiva o prestada |
| T10 | Scope | Refijar ámbito exacto y controles afectados; sin extensión o transferencia implícitas |
| T11 | Validez | Revisar ventana/límites/currentness/revocación bajo fuentes propias; sin fecha host/plazo inventado, renovación o extensión automáticas |

Once actual_before/actual_after/review de impacto genuinos null y change_performed=false. Los controles heredados conservan además cambios de fuente/cuerpo/actor/epoch/política y su invalidación de A01–A08 afectados, junto a scope/validez. Son fronteras existentes, no nuevos bindings o fases de aceptación. No se supone que cualquier cambio afecte automáticamente a todos los ámbitos ni que ninguno esté afectado.

## Antes/después y ocho fichas de impacto sin evaluar

El formulario de cambio mantiene vacíos material legítimamente aportado/base propia de acceso-custodia, fuente/cuerpo/locator/bytes/digest/claims/provenance originales, propuesta cambiada, diferencias/razones, correspondencia de fuente/actor/scope/epoch/política/validez, revisiones/dependencias afectadas, desconocimientos/parada y nueva review/decisión. Material genuino recibido=false y cambio aplicado=false. No se fabrican cuerpos, locators, hashes de evidencia, fechas, incidentes o razones para completar el formulario.

Las fichas A01–A08 conservan fuente de la regla I291 y cambio/afectación/razón/invalidación/dependencia/review-decisión nueva reales null, affectedness_assessed=false y accepted_or_reapproved=false. No son decisiones de impacto sobre evidencia real o nuevos certificados de invalidación. Si llega un cambio legítimo, actor competente propio debe delimitar afectados con trazabilidad; desconocer el impacto no permite marcar ámbitos como no afectados o reutilizar aprobaciones.

Cambio sin trace/review/decisión nueva competente o con dependencia exigida sin resolver mantiene pendiente el ámbito afectado y detiene la acción. Se conservan originales/claims sin sobrescribirlos: no supersession, transferencia automática de pruebas/aprobaciones/aceptaciones o rebind activo. Tras un cambio, el ámbito cambiado no reutiliza aprobación previa; refijación/review/decisión nueva propias antes de actuar, sin aprobación retrospectiva. Si no existe aprobación anterior, no se inventa para describir la regla.

El formulario de review propia mantiene identidad/elegibilidad/facultad de autoridad/custodio, razones y cuerpo/locator/bytes/digest/provenance de review/decisión nueva null, fuentes revisadas vacías y review/decisión creada=false. Es guía documental, no implementación de control de versiones, listener, verificador, runtime de invalidación, ledger o mecanismo de rebind.

## Ámbito original y relación con IPD09

Se fijan los pointers I289 de nota exacta y ocho archivos completos, límites de acción/decisión futura/namespace y el [candidato IPD09 I309](D5-I309-IPD09-EXACT-JOINT-DECISION.md)/revisión I310 como base documental. Este IPD10 no reemplaza retroactivamente las fichas IPD10 originales congeladas en I309 ni las aprueba. Un futuro material/ámbito cambiado requiere refijación y review/decisión propias; no transferencia automática de aprobación, prueba o aceptación.

No se altera el payload original, sus bytes/digests, destinatarios/canal/endpoints/custodio/operador/emisor/intervalo/scope o controles activos. Candidato/reviews son base de trabajo, no adjuntos adicionales o nueva versión entregable aprobada. La regla de cambio tampoco concede permiso para obtener material nuevo mediante consultas/contacto/fetch/acceso privado/probes o para modificar componentes/configuración/cuotas/reservas.

IPD09 puede expresar conjuntamente aprobaciones de bindings/endpoints con material suficiente genuino en mismo scope; no exige una aprobación previa de sí misma para preparar la regla o decidir por primera vez. Actual outcome/recibo/tiempo de IPD11 sólo después de entrega futura genuinamente autorizada y realizada; no requisito del primer grant. Su regla/autoridad propias de trace/incertidumbre sí deben ser revisables antes de decisión positiva. IPD12 no convierte evento futuro aún no debido en faltante previo ni elimina reglas/bindings realmente exigidos.

Ninguna acción sigue automáticamente a recopilar material, refijar, revisar o decidir. I291 conserva acción explícita separada genuinamente autorizada antes de dispatch, sin nueva fase/gate/RT. Una tentativa por endpoint único explícitamente aprobado en lista finita, sólo nota/ocho archivos exactos y sin retry/followup/forward/extra/fetch automático permanecen intactos. Incertidumbre/parcial/fallo/expiración exige decisión nueva exacta antes de otra acción; exigirla no la concede, no permite reutilización/retry gratuito ni prueba atomicidad/durabilidad/transporte. Acuse no prueba autoridad/autenticidad/intake/contexto verificado/aceptación.

## Cinco pasos futuros y estado conservado

1. Conservar requisito IPD10 y ámbito/fuentes/claims originales como regla candidata, sin cambio o aprobación inventados; sin grant IPD09 previo para definirla.
2. Si se aporta legítimamente material cambiado bajo base propia de acceso/procedencia, conservar antes/después/cuerpos/locators/bytes/digests/claims/razones separados. Relacionar once disparadores y fronteras heredadas, sin sobrescritura/normalización/aprobación retrospectiva.
3. Actor competente/custodio propio evaluará afectados A01–A08, dependencias, scope/currentness y desconocimientos. Invalidar revisiones afectadas antes de avanzar; falta de trace/autoridad/impacto o dependencia sin resolver mantiene pendiente y detiene acción, sin presumir no afectado.
4. Refijar candidato cambiado, review competente propia nueva y decisión exacta propia nueva antes de actuar. Sin reutilizar aprobación previa, supersession/transferencia/rebind automáticos o IPD09 previo/outcome futuro como precondiciones circulares.
5. Conservar originales/cambios/gaps/razones/decisiones genuinas sin dispatch/retry/followup/forward/fetch/publicación automática de respuestas; acción explícita separada autorizada antes de dispatch y outcome real sólo después de entrega autorizada y realizada.

Cinco performed=false/resultados null. Seis listas reales de material cambiado/claims antes-después/reviews de afectación-invalidación/reviews-decisiones nuevas/gaps-dependencias/dispatches-outcomes-recibos vacías. Regla original disponible localmente=true; material/trace/autoridad/custodio/impacto/review/decisión/inventario externo reales null. IPD10_satisfied, I291_unit_performed_or_completed, IPD09_grant, cambio aplicado, rebind activo y envíos falsos; intentos cero, SD01 activo. Mismo asistente/plantilla/PASS no aporta review genuina competente, independencia de actor o aceptación R08. Cero actividad/no recibido no son inventario externo cero, declaración UNKNOWN/NOT_AVAILABLE o prueba de no afectación.

Primera entrada/reentrada, solicitud/namespace/listas I289, fichas I287, paquete I285 vacío y seis pasos/ocho HC pendientes intactos. Contexto/referencia/custodio/gap legítimos pueden aportarse antes de DB01/IPD aprobados. Ruta externa/contacto/fetch/acceso privado/verificación adicional necesita autoridad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante; no se realiza ni autoriza. Material privado futuro requiere custodia/revisión de contenido/publicación/facultad propias, sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o nuevo Reader input/ledger/custodia intrínseca/binding activo.

IPD10 no satisface otros IPD/DB01–DB12, nomina/enrola EA01/R06/R08, adopta scope, concede intake/verificación/aceptación, completa RT01/full A01 o habilita RQ02/CE12/PJC115-R2/ejecución. RT02–RT05/criterios/entregables/salidas/decisiones genuinas siguen exigidos. Sin nuevos gates/lotes/RT/fases de entrada/aceptación. Dieciocho fronteras críticas y catorce exclusiones/preparadores aplicables intactos, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02. Hash bruto/claims/canónico/firma no prueban autenticidad, identidad, competencia, facultad, currentness, independencia, acceso legítimo o aceptación.

Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos; sin inputs/trabajo gratis o prueba de transporte/envelope/encoding/expansión/capacidad/CPU/servicio900. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos, IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. CE12/recibo privado diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch y claim no es su propia precondición.

## Validación y publicación

```text
python3 docs/validation/D5-I311-audit.py
PASS_STATIC_SOURCE_ONLY_IPD10_CHANGE_CONTROL_CANDIDATE_PREPARED_NO_ACTUAL_CHANGE_REVIEW_DECISION_OR_REBIND_NOT_ADMITTED
```

Control propio: 1360 pins contra blobs Git de la base, 1045 archivos publicados preservados y 77 mutaciones rechazadas. Comprueba cero dependencias materiales, once disparadores, ocho fichas de impacto sin evaluar, dos formularios, seis listas, cinco pasos y diecinueve controles. Es control de contrato exacto/mutaciones documentales, no revisión semántica independiente, evaluación genuina de impactos/invalidación o decisión competente. No importa/ejecuta auditorías históricas.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I311. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios JSON/Git/hash/mutaciones e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin cambiar cuotas/reservas/capture_inputs/certificado/bindings activos/autoridad/destinos, inspeccionar/limpiar dev/run_data/D4 o reanudar I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por once disparadores/regla de antes-después/impacto/decisión nueva, fuentes/pins, preservación y controles. Sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I311-IPD10-CHANGE-CONTROL.md`
- `docs/validation/D5-I311-IPD10-CHANGE-CONTROL-CANDIDATE.json`
- `docs/validation/D5-I311-preparation-check.json`
- `docs/validation/D5-I311-audit.py`
- `docs/validation/D5-I311-integrity.json`

Commit y push publican el candidato documental; no aplican cambios genuinos, evalúan impactos, invalidan/aprueban evidencia genuina, crean decisión nueva, ejecutan rebind/dispatch o cierran IPD10/IP01/DB01/D5.
