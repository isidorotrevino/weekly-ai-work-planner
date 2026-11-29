# I304 — Revisión de IPD06: acción y límites de intentos

**Sin defecto documental nuevo encontrado; IPD06 sigue pendiente y la no admisión se mantiene.** I303 prepara una regla candidata de una tentativa por endpoint único explícitamente aprobado en una lista finita. No existe todavía lista aprobada, decisión genuina ni intento realizado. Esta revisión no concede permiso de entrega o reintento.

Fecha: 2026-11-29, Europe/Madrid. Base: `c60f2f9da7ad6b7f30484f0a25c61e5c5e17c5df`.

English: No new documentary defect found in I303 action and attempt limits. IPD06 remains pending; no genuine scope approval, delivery, retry entitlement or admission is established.

El [candidato I303](D5-I303-IPD06-ACTION-ATTEMPT-LIMITS.md) se contrasta con la unidad IPD06 de [I291](D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md), la regla original de [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y la continuidad de [I302](D5-I302-I301-IPD05-PAYLOAD-INTEGRITY-AUTHORIZATION-REVIEW.md). La [reconstrucción separada](../validation/D5-I304-I303-source-reconstruction.json) fija fuentes y 35 criterios; el [dictamen estructurado](../validation/D5-I304-I303-documentary-review.json) contiene los resultados y 58 mutaciones rechazadas. El [sello](../validation/D5-I304-integrity.json) preserva los archivos históricos.

## Resultado por frontera

| Frontera revisada | Resultado documental y pendiente genuino |
|---|---|
| Acción exacta | Sólo nota y ocho archivos completos I289. Nota 2505 bytes, archivos 839704, total bruto 842209 con repetición contada. Ningún archivo adicional o transformación autorizados |
| Dependencias | IPD03/IPD04/IPD05 conservan sus unidades, candidatas y revisiones. Disponibilidad local del payload no aprueba destinatarios, canal, contenido para ellos o acción |
| Límite por endpoint | Una tentativa por endpoint único explícitamente aprobado en una lista finita exacta; no por humano o alias, ni una tentativa total inventada |
| Lista y total | Lista aprobada, número de endpoints únicos y techo agregado aprobado siguen null. Cero intentos reales no demuestra inventario externo cero o ámbito vacío aprobado |
| Identidad y unidad de intento | Igualdad de endpoints fundada en fuentes genuinas. No se deduplica por string/alias ni se asumen reintentos internos gratuitos o fuera de ámbito |
| Preparación y decisión | Preparar material no exige grant previo IPD09. La acción positiva sí requiere facultad, actor, operador, destinatarios, canal, payload, ámbito, vigencia y decisión propios genuinamente vinculados |
| Decisión conjunta | IPD09 puede aprobar conjuntamente endpoints y acción; no se exige aprobación previa de sí misma o entrega realizada para decidir por primera vez |
| Regla y evento | IPD11 exige regla de trace y autoridad propias revisables antes de decidir. Outcome/recibo/tiempo reales sólo después de entrega futura genuinamente autorizada y realizada |

La lista finita de endpoints sigue siendo material pendiente: este dictamen no presenta la plantilla vacía como mapping genuino ni como IPD06 completado. Ambigüedad requerida de identidad, conteo, retries del proveedor o restricciones de transporte mantiene gap y difiere la entrega. Resolverla requiere fuentes y decisión propias; no probes, servicios, configuración o cambio de cuotas. La regla máxima no demuestra atomicidad, durabilidad o garantías de transporte.

## Incertidumbre y nuevos intentos

| Situación condicional | Límite conservado |
|---|---|
| Sin decisión genuina o scope finito exacto | No actuar; preservar faltantes y estado no concedido/no enviado |
| Intento futuro autorizado completado | No autoriza seguimiento, reenvío, fetch o nuevo intento. Acuse no prueba autoridad, autenticidad, verificación de contexto o aceptación |
| Incierto | Parar acciones posteriores; no presumir no entrega ni resetear conteos. Exigir decisión nueva exacta propia antes de otro intento |
| Parcial | No completar fragmentos, reenviar archivos restantes o sustituir endpoint automáticamente. Refijar/revisar scope cambiado y exigir decisión nueva |
| Fallido | No presumir derecho sobrante o retry automático. Conservar fallo/desconocimientos reales bajo autoridad propia y exigir decisión nueva |
| Expirado | No extender o reutilizar facultad vencida. Exigir vigencia genuina y decisión nueva exacta antes de actuar |
| Scope o fuentes cambiados | Invalidar revisiones afectadas, refijar y decidir de nuevo; sin transferencia automática de prueba, aprobación o aceptación ni rebind |
| Endpoint o unidad de intento ambiguos | Diferir acción hasta fuentes y semántica exactas propias; sin dedup supuesto, probe o garantía inventada |

**Exigir una decisión nueva no concede esa decisión ni un derecho de reintento.** Ninguna fila representa un incidente real: eventos/decisiones null y action_or_retry_authorized=false. IPD12 no convierte el outcome futuro aún no debido en requisito del primer grant, ni elimina la regla previa de trace o la evidencia exigible de los bindings.

## Estado conservado y siguiente material útil

Cinco pasos futuros siguen sin realizar; formulario de revisión genuina y cinco listas reales de mappings/reviews/decisiones/intentos/outcomes están vacíos. Actor/facultad, lista de endpoints, canal/custodio, vigencia y revisión genuina siguen desconocidos. Intentos reales cero; IPD06_satisfied, I291_unit_performed_or_completed, IPD09_grant y envíos falsos; SD01 activo. El mismo asistente y sus comprobaciones no aportan independencia de actor, review competente o aceptación R08.

El material útil pendiente es una aportación legítima con fuentes de destinatarios, lista finita exacta propuesta de endpoints/canal/custodio/uso y semántica de conteo, o el gap concreto. No se exige grant previo para preparar o reportar una pista legítima. Búsqueda/contacto/fetch/acceso privado adicionales requieren su propia autoridad exacta independiente; esta revisión no los realiza ni autoriza. Se conservan la primera entrada genuina, reentrada, namespace IPD frente a DB, IP01 pendiente e IP02 sin iniciar. No se crea gate, lote, RT o fase de aceptación nuevos.

Las dieciocho fronteras críticas, catorce exclusiones y preparadores aplicables permanecen intactos: sin W02 ya aceptado, roster futuro, CE10 o separación general nueva R01/R02 como condiciones inversas. No se nomina/enrola EA01/R06/R08 ni se adopta scope, concede intake/verificación/aceptación, completa RT01/full A01 o habilita RQ02. RT02–RT05, criterios, entregables, salidas y decisiones genuinas exigidas continúan pendientes. Cambios de fuentes/actores/cuerpos/scope/epoch/política/vigencia invalidan A01–A08 afectados antes de avanzar.

Ambos Readers, costes globales, caps, guards, outputs, cuotas y reservas quedan intactos. Bytes brutos no prueban envelope/encoding/expansión/cabida/count/tipos, capacidad, CPU o servicio de 900 segundos. Sin inputs/trabajo gratis o cambio de límites para hacer caber el payload. Material privado futuro necesita custodia, revisión de contenido y facultad de publicación propias, sin auto-commit o nuevo Reader input. Integridad/hash no prueba autenticidad, identidad, facultad, vigencia, competencia o aceptación.

I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. Los doce IPD, A01–A08, treinta gates y E01–E05 siguen pendientes. CE12/recibo privado continúan diferidos y no autorizados; E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch y claim no es su propia precondición.

## Validación y publicación

```text
python3 docs/validation/D5-I304-audit.py
PASS_STATIC_SOURCE_ONLY_IPD06_ACTION_ATTEMPT_LIMITS_REVIEW_NO_GRANT_ATTEMPT_OR_ADMISSION
```

Control propio separado: 35 criterios, 58 mutaciones rechazadas, 1325 pins contrastados con blobs Git de la base y 1010 archivos publicados preservados. Comprueba fuentes/pointers, dependencias, payload bruto, reglas, estado, ocho situaciones condicionales y cinco pasos futuros. No importa ni ejecuta auditorías históricas, ni afirma reproducir el generador de I303. Sus comprobaciones no son revisión independiente de autoridad o prueba de comportamiento de un componente.

Publicación global: exit 1 con los mismos 37 avisos históricos; cero coincidencias nuevas de patrones configurados en los cinco archivos I304. No es PASS global ni comprobación exhaustiva de secretos. Históricos intactos; revisar diff preparado antes del commit/push.

Harness de runtime: **N/A**. Sólo revisión de fuentes y controles documentales propios JSON/Git/hash/pointers/texto/mutaciones e higiene stdlib. Sin importar, compilar o ejecutar producto/componentes, discovery/tests/build/benchmark/E06, codec/crypto positivos/firma/keygen/enrollment, contacto/fetch/servicios/acceso privado, provisión/configuración/probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart. Sin cambiar cuotas/reservas/capture_inputs/certificado/bindings activos/autoridad/destinos, inspeccionar/limpiar dev/run_data/D4 o reanudar I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por criterios, fuentes/pins, preservación y controles de acción/reintentos. Sin PR solicitado. Rollback limitado a retirar exactamente estos cinco archivos:

- `docs/design/D5-I304-I303-IPD06-ACTION-ATTEMPT-LIMITS-REVIEW.md`
- `docs/validation/D5-I304-I303-source-reconstruction.json`
- `docs/validation/D5-I304-I303-documentary-review.json`
- `docs/validation/D5-I304-audit.py`
- `docs/validation/D5-I304-integrity.json`

Commit y push publican la revisión documental; no ejecutan entrega, aprueban endpoints/acción, conceden retry, registran outcome/recibo ni cierran IPD06/IP01/DB01/D5.
