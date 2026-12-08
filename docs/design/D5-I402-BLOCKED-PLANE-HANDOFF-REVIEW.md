# I402 — Seis intenciones coherentes; Plane sigue bloqueado

**Dictamen: handoff consistente para revisión, sin permiso de envío y sin hallazgos nuevos en el alcance revisado.** Las seis intenciones corresponden al lote D2 aprobado y comprometido en I401. Se mantiene la no admisión; esta revisión no completa G03/G07 ni cierra D5.

Fecha: 2026-12-08, Europe/Madrid. [Resultado estructurado](../validation/D5-I402-blocked-plane-handoff-review.json) · [Importación I401](../validation/D5-I401-approved-D2-import.json) · [Estado global](D5-CLOSURE-STATUS.md).

## Qué se comprobó

| Comprobación | Resultado |
|---|---|
| Lote y aprobación | Digest del plan exacto y autorización limitada a D2; sin ampliar su alcance a Plane |
| Recibo | Registro completo del paquete igual al recibo comprometido leído de D2, no sólo sus contadores |
| Filas actuales | Auditor I401 confirma proyecto PAUSED, seis requisitos DRAFT, siete vínculos y tres capturas duraderas |
| Seis intenciones | Igualdad íntegra con D2 como multiconjunto; no se pierden duplicados ni se depende del orden de filas |
| Mirror por requisito | Reconstruido desde ID, título y documento principal de D2; se conserva la separación por fuente aunque coincidan textos |
| Destino y backlog | Namespace canónico coincide con configuración privada actual y snapshots independientes I387/I389/I398 |
| Campos y correlación | Cinco campos exactos, HTML escapado según el contrato, IDs de requisito y seis correlaciones locales distintas |
| Bloqueo | Cada intención continúa BLOCKED_REVIEW; transporte nulo, cero intentos enteros y flags booleanos falsos |

La lectura D2 usa una transacción REPEATABLE READ READ ONLY. La comprobación de destino utiliza inputs anteriores independientes del paquete, junto con la configuración privada actual. **No se vuelve a consultar Plane**: la coincidencia local no acredita existencia, permisos o capacidades remotas actuales. El estado de I398 sigue siendo un snapshot, no una precondición atómica de escritura.

El [revisor puro](../../dev/d5/plane_handoff_review.py) no contiene transporte ni comandos SQL. Primero exige la aprobación exacta y el auditor del lote comprometido. Después compara el handoff con el estado leído y reconstruye los mirrors desde los requisitos y la fuente identificada por su clave documental; el vínculo adicional al contexto de atributos no reemplaza el documento principal.

La reconstrucción conserva internal_type REQUIREMENT y external_type WORK_ITEM descriptivo, nombre sin truncar, estado de backlog observado, external_source, external_id y descripción. No crea TASK ni convierte un requisito en autoridad de ejecución. Las correlaciones distintas son un hecho local, no una garantía de unicidad del servidor Plane.

## Límite del dictamen

El handoff es un paquete inerte de revisión. No se convierte en orden ejecutable cambiando un flag: no hay permiso, transporte, intentos o garantías remotas aprobadas. Se conservan native_correlation_support=DOCUMENTED_NOT_DEPLOYED_VERIFIED y remote_deduplication_proven=false. Los hashes vinculan contenido; no confieren autoridad.

Siguen sin probarse la unicidad remota de correlación, las condiciones atómicas de escritura, los defaults/campos de la instancia y la conciliación de resultados inciertos. El OPTIONS 405 de I398 no demuestra que esas capacidades existan ni que sean imposibles. No se elige una API nueva a partir de documentación de otra versión ni se usa GET+PATCH como CAS.

La aprobación I401 fue sólo para importar ese lote D2. I402 autoriza revisar el handoff y publicarlo saneado, manteniendo explícitamente el bloqueo. No se transmite, reintenta, levanta el bloqueo, crea un binding externo o reclama cierre. I122/PJC115-R2 y E01–E05 conservan su situación.

## Validación y efectos

`python3 -m unittest dev.d5.test_plane_handoff_review dev.d5.test_import_audit testing.D5.test_import_contract -q`: **25 pruebas pasan**. Los casos negativos cubren transporte adicional, intentos positivos o booleanos, flags de admisión, pérdida/duplicación/cambio de intenciones, recibo/pin, deriva de namespace/backlog y ampliación de aprobación. Reordenar filas conserva el resultado. No se repiten las campañas SQL históricas ni se reinicia una base con datos reales.

Revisión privada real: seis mirrors reconstruidos, seis correlaciones distintas, recibo y payloads coincidentes, cero intentos de cliente permitidos. El informe privado conserva el hash del handoff y las referencias de inputs; el paquete, la aprobación, el plan, el ledger, los candidatos, el YAML y Compose conservan sus bytes.

No hay escrituras D2 ni solicitudes a Drive/LiteLLM/Plane. No se cambian cuotas, configuración, estados o permisos. La publicación excluye títulos, cuerpos HTML reales, UUIDs, endpoints y credenciales. El scanner global mantiene sus 37 hallazgos históricos, sin hallazgos en este alcance nuevo.

Rollback del cambio: retirar revisor/tests e informe I402; no elimina el lote D2 ni modifica las intenciones. No hay un efecto remoto que deshacer ni una compensación autorizada.
