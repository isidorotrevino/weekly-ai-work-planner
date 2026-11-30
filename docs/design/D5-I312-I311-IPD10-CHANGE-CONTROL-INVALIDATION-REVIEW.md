# I312 — Revisión IPD10: control de cambios e invalidación

**Sin defecto documental nuevo encontrado; IPD10 pendiente y no admisión mantenida.** I311 prepara una regla de antes/después, invalidación de revisiones afectadas y nueva decisión propia antes de actuar. No recibe/aplica cambios genuinos, evalúa impactos, invalida evidencia real o crea review/decisión nueva. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-11-30, Europe/Madrid. Base: `bacf167dae3cccd58b1c1a5d138b03f382825703`. Metadato de revisión, no fecha de cambio genuino o autorización.

English: No new documentary defect found in I311 change-control and invalidation boundaries. IPD10 remains pending; no genuine changed material, impact assessment, invalidation decision, approval transfer or active rebind is performed.

Se contrasta [I311](D5-I311-IPD10-CHANGE-CONTROL.md) con IPD10 de [I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), el requisito original de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y la continuidad de [I310](D5-I310-I309-IPD09-JOINT-DECISION-DISPATCH-REVIEW.md). La [reconstrucción separada](../validation/D5-I312-I311-source-reconstruction.json) fija fuentes y 34 criterios. El [dictamen estructurado](../validation/D5-I312-I311-documentary-review.json) registra resultados y 102 mutaciones rechazadas; el [sello](../validation/D5-I312-integrity.json) conserva los históricos.

## Resultado por frontera

| Frontera | Resultado documental y pendiente genuino |
|---|---|
| Requisito/dependencias | Unidad I291 y requisito I289 íntegros; cero dependencias materiales. Sin IPD09 previo o entrega realizada para definir la regla |
| Once disparadores | Nota, archivo, digest, destinatario, canal, endpoint, custodio, operador, emisor, scope y validez conservados y fijados a fuente original |
| Fronteras heredadas | Fuente/cuerpo/actor/epoch/política mantienen invalidación de A01–A08 afectados junto a scope/validez. No son nuevos bindings o invalidación automática de todo ámbito |
| Antes/después | Claims originales y propuesta cambiada con cuerpos/locators/bytes/digests/provenance/razones separados. Todos los datos reales siguen null y cambios realizados=false |
| Afectados | Ocho fichas A01–A08 sin evaluación, razón, invalidación o review/decisión nuevas reales; sin aprobación o reaprobación |
| Revisión/decisión | Cambio de ámbito no reutiliza aprobación previa: invalidar revisiones afectadas antes de avanzar, refijar y obtener review competente propia/decisión exacta nueva antes de actuar |
| Parada | Falta de trace/autoridad/decisión nueva o dependencia requerida sin resolver mantiene pendiente afectados y detiene acción; desconocido no equivale a no afectado |
| Transferencias | Sin sobrescritura, supersession/transferencia automática de pruebas/aprobaciones/aceptaciones o rebind activo |

Once reglas de disparador conservan las cuatro cláusulas: originales/propuesta con antes-después trazable, invalidación afectada antes de avanzar, nueva review/decisión exacta propia antes de actuar y ausencia de supersession/transferencia/rebind automáticos. No se inventa una aprobación anterior si nunca existió ni se crea aprobación retrospectiva.

## Impacto desconocido no es impacto nulo

Las fichas A01–A08 tienen fuente de regla exacta I291, cambio/afectación/razones/invalidación/dependencias/review-decisión nueva reales null, affectedness_assessed=false y accepted_or_reapproved=false. Son guías pendientes, no evaluación de evidencia real, decisión de invalidez o nuevos certificados. No se presupone que todo cambio afecte a todos los ámbitos ni que ninguno quede afectado.

Cuando se aporte legítimamente un cambio, actor competente/custodio bajo facultad propia deberá trazar fuentes/cuerpos/claims antes-después y afectados/dependencias/scope/currentness/desconocimientos. Impacto desconocido no permite marcar un ámbito como no afectado, aceptar material o reutilizar permiso. Se debe conservar el gap y mantener pendiente la acción afectada; no ejecutar/probar/configurar para resolverlo.

Formulario de cambio: base propia de acceso/custodia, originales/propuesta, diferencias/razones, correspondencia fuente/actor/scope/epoch/política/validez, afectados/dependencias/parada y nueva review/decisión null; material recibido y cambio aplicado falsos. Formulario de review: actor/elegibilidad/facultad/razones/cuerpo/provenance null, fuentes revisadas vacías y review/decisión creada=false. No se fabrican actores, cambios, cuerpos, digests de evidencia, razones, incidentes o decisiones.

## Fuentes originales y decisiones posteriores

Pointers I289 de nota exacta/ocho archivos completos, límites de acción/decisión futura/namespace y candidata IPD09 I309/revisión I310 intactos. Preparar IPD10 no reemplaza retroactivamente las fichas originales congeladas en I309 ni las satisface. Material/ámbito cambiado futuro requiere refijar fuentes y review/decisión propias, sin préstamo o transferencia automática de aprobación, prueba o aceptación. No se altera payload, adjuntos, destinatario/canal/endpoint/custodio/operador/emisor/intervalo/scope o controles activos.

IPD09 podrá expresar aprobaciones de bindings y endpoints conjuntamente con fuentes suficientes genuinas en mismo scope, sin exigir grant previo de sí misma. IPD11 exige regla de trace/incertidumbre y autoridad/ámbito propios revisables antes de una decisión positiva; outcome/recibo/tiempo reales sólo tras entrega futura separadamente autorizada y realizada. IPD12 no convierte evento aún no debido en falta previa del primer grant ni elimina regla/autoridad de trace o bindings realmente exigidos.

Ninguna acción sigue automáticamente a recopilar, refijar, revisar o decidir. Acción explícita separada genuinamente autorizada antes de dispatch conserva I291, sin nueva fase/gate/RT. Una tentativa por endpoint único explícitamente aprobado en lista finita, sólo payload exacto y denegaciones originales intactas; sin retry/followup/forward/extra/fetch automáticos. Incertidumbre/parcial/fallo/expiración requiere decisión nueva exacta antes de otra acción, no la concede, no autoriza retry gratuito ni prueba atomicidad/durabilidad/transporte. Acuse no prueba autoridad/autenticidad/intake/contexto verificado/aceptación.

## Estado conservado y siguiente material útil

Seis listas reales de cambios/claims antes-después/reviews de impacto-invalidación/reviews-decisiones nuevas/gaps-dependencias/dispatches-outcomes-recibos vacías. Cinco pasos futuros sin realizar/resultados null: conservar regla/originales, recibir legítimamente material cambiado, evaluar afectados bajo autoridad propia, refijar/revisar/decidir de nuevo y preservar sin acción automática.

Regla original disponible localmente=true; material/trace/autoridad/custodio/impacto/review/decisión/inventario externo reales null. IPD10_satisfied, I291_unit_performed_or_completed, IPD09_grant, cambio aplicado, rebind activo y envíos falsos; intentos cero, SD01 activo. Cero actividad/no recibido no son inventario externo cero, declaración UNKNOWN/NOT_AVAILABLE o prueba de no afectación. Mismo asistente/PASS no es review genuina competente, independencia de actor o aceptación R08.

El material útil pendiente, si hay cambio legítimamente aportado, es su fuente/claims originales y propuestos completos, base propia de acceso/custodia y razones, para delimitar afectados bajo review competente y decidir de nuevo antes de actuar. Esta revisión no solicita o genera un cambio para completar la ficha. Contexto/referencia/custodio/gap legítimos pueden aportarse antes de DB01/IPD aprobados; ruta externa/contacto/fetch/acceso privado/verificación adicional necesita autoridad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante. No se realiza ni autoriza aquí.

Primera entrada/reentrada, solicitud/namespace/listas I289, fichas I287, paquete I285 vacío, seis pasos/ocho HC y full A01 intactos. IPD10 no satisface otros IPD/DB01–DB12, nomina/enrola EA01/R06/R08, adopta scope, concede intake/verificación/aceptación, completa RT01/full A01 o habilita RQ02/CE12/PJC115-R2/ejecución. RT02–RT05/criterios/entregables/salidas/decisiones genuinas siguen exigidos. Sin nuevos gates/lotes/RT/fases de entrada/aceptación. Dieciocho fronteras críticas y catorce exclusiones/preparadores aplicables intactos, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

Fuentes/claims declarados/brutos/canónicos/firma se distinguen de autenticidad, identidad, competencia, facultad, currentness, independencia, acceso legítimo y aceptación. Material privado futuro necesita custodia/revisión de contenido/publicación/facultad propias, sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o nuevo Reader input/ledger/custodia intrínseca/binding activo. Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos; sin inputs/trabajo gratis o prueba de transporte/envelope/encoding/expansión/capacidad/CPU/servicio900.

I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos, IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. CE12/recibo privado diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch y claim no es su propia precondición.

## Validación y publicación

```text
python3 docs/validation/D5-I312-audit.py
PASS_STATIC_SOURCE_ONLY_IPD10_CHANGE_CONTROL_INVALIDATION_REVIEW_NO_ACTUAL_CHANGE_DECISION_OR_REBIND_NOT_ADMITTED
```

Control separado propio: 34 criterios, 102 mutaciones rechazadas, 1365 pins contra blobs Git de la base y 1050 archivos publicados preservados. Contrasta fuentes/pointers, once disparadores, ocho fichas de impacto, antes/después/review/estado, cinco pasos y diecinueve controles. No importa/ejecuta auditorías históricas ni afirma reproducir el generador exacto de I311. No es review genuina independiente de autoridad, evaluación de impacto/invalidación, decisión competente, aceptación o prueba de comportamiento de componente.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I312. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios JSON/Git/hash/pointers/texto/mutaciones e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/E06, codec/crypto positivos/firma/keygen/enrollment, polling/probes/verificación de reloj/plataforma/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin cambiar cuotas/reservas/capture_inputs/certificado/bindings activos/autoridad/destinos, inspeccionar/limpiar dev/run_data/D4 o reanudar I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por revisión de disparadores/afectados/decisión nueva, fuentes/pins, preservación y controles. Sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I312-I311-IPD10-CHANGE-CONTROL-INVALIDATION-REVIEW.md`
- `docs/validation/D5-I312-I311-source-reconstruction.json`
- `docs/validation/D5-I312-I311-documentary-review.json`
- `docs/validation/D5-I312-audit.py`
- `docs/validation/D5-I312-integrity.json`

Commit y push publican la revisión documental; no aplican cambios genuinos, evalúan impactos, invalidan/aprueban evidencia genuina, crean decisión nueva, ejecutan rebind/dispatch o cierran IPD10/IP01/DB01/D5.
