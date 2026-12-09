# I408 — PCC407 conserva la dirección; requiere dos precisiones bloqueantes

**Dictamen: REQUEST_CHANGES sobre PCC407-SERVER-TX-01.** El registro remoto único,
la revisión exigida a todos los escritores y la transacción con recibo/outbox son
una dirección coherente. El candidato todavía no define íntegramente los recibos
de todas sus ramas ni la representación estable de su token. No está listo para
usarse como contrato cerrado de implementación o admisión.

Fecha: 2026-12-09, Europe/Madrid. Base revisada: `4093782`.
[Candidato I407](D5-I407-PLANE-CONCURRENCY-SOLUTION.md)
· [Matriz T01–T12](../../testing/D5/PLANE-CONCURRENCY-CANDIDATE-I407.json)
· [Dictamen estructurado](../validation/D5-I408-pcc407-review.json).

## F407-01 — Orden y finalización de los recibos incompletos (P1)

Ubicación: I407, algoritmo pasos 1–4, líneas 109–123; matriz T03/T10.
El paso 1 valida el contrato antes de abrir la transacción y localizar el recibo.
El texto no distingue validación sintáctica inmutable de validación de dominio
dependiente del estado actual. T10, en cambio, exige rechazo terminal para estado
inválido o campos extra. Tampoco se explicita cómo termina el registro de una
**nueva** operación que en el paso 2 encuentra K ya creado y devuelve el recibo inicial.

Traza A01, por inspección estática: una petición autenticada con operation_uuid
válido llega con un campo extra; la validación del paso 1 puede rechazarla antes
de insertar `operation_receipt`. La consulta posterior por ese UUID está vacía,
sin el rechazo terminal que T10 exige. No se pierde una escritura por esta traza;
se incumple la garantía de recuperación del rechazo. Otra ambigüedad afecta al replay:
si una validación de dominio cambió después de un éxito, no debe impedir consultar
el recibo del éxito anterior ni reinterpretarlo como fallo actual.

Reparación requerida: fijar un orden normativo. Autenticar/autorizar ahora y validar
sólo el sobre necesario para identificar/canonizar la operación; distinguir errores
sin identidad utilizable, que no pueden tener recibo. Después reservar/localizar
operation_uuid, comparar la solicitud exacta y resolver replay. Sólo una operación
nueva pasa a validación de dominio bajo la transacción y bloqueos pertinentes.
Definir explícitamente cuáles rechazos quedan registrados y cuáles quedan fuera.

Cada rama nueva debe finalizar el recibo antes de commit, incluidos 409/410/412,
errores de campos/dominio cubiertos y CREATE con otra operación pero K idéntico.
Esta última guarda su propio resultado terminal que referencia la creación original,
sin otro efecto ni evento. Una solicitud distinta con operation_uuid ya usado no
reescribe el recibo existente. Las excepciones con rollback siguen UNKNOWN para
el cliente salvo evidencia terminal independiente; no se inventa un rechazo durable.

Aceptación: extender T03/T10 con pérdida de respuesta de un rechazo, consulta del
UUID alias de CREATE, replay después de cambios de dominio y conflicto de UUID.
Cotejar fila terminal y ausencia de efectos/eventos para cada rama. Son pruebas
requeridas, no ejecutadas en esta revisión.

## F407-02 — La representación del token no está cerrada (P2)

Ubicación: I407, canon/revisión/token, líneas 58–70 y 83–95; matriz T04/T05/T10.
Ordenar claves JSON no ordena elementos de arrays. El agregado incluye labels y
assignees, pero no define su orden, los campos exactos de la representación ni
las conversiones de tipos del serializer. La regla de excluir metadatos volátiles
no concreta un esquema versionado que GET y PATCH puedan reproducir igual.

Contramodelo A02 ejecutado sólo con datos sintéticos en memoria: dos representaciones
con ID y revisión 7 idénticos y el mismo conjunto de labels, enumerado en orden
inverso, producen SHA-256 distintos bajo las reglas JSON escritas. Un GET y el
recalculo del PATCH podrían así dar 412 sin ninguna edición intermedia. Esto
demuestra que falta una regla; no demuestra que Plane tenga ese comportamiento
ni que se haya eludido una revisión o perdido datos.

Reparación requerida: esquema explícito y versionado del agregado usado en el
token, proyección de campos, tipos/conversiones y orden determinista por ID para
relaciones que sean conjuntos. Conservar el orden de listas donde sea semántico;
no ordenar ni normalizar indiscriminadamente el payload aprobado o su HTML.
GET y PATCH deben usar la misma proyección y un snapshot coherente. Añadir vectores
de token estable al reordenar un conjunto y token distinto al cambiar contenido,
revisión, recurso o namespace. Vincular el ETag a la representación HTTP exacta
seleccionada, incluyendo sus variantes, o separar el token de aplicación del ETag.

La distinción entre representación y validador fuerte se apoya en
[RFC 9110 §8.8.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.1).
El hallazgo es una inferencia sobre la especificación local, no una infracción
HTTP observada en una ruta que todavía no existe.

## Garantías preservadas y evidencia que aún falta

| Área | Revisión estática y límite |
|---|---|
| RG03, creación | K completo, comparación literal, constraint única y retención/tombstone evitan por diseño el check-then-save. No hay DDL o implementación verificados; F407-01 afecta recibos de alias/conflictos |
| RG04, actualización | Comparar bajo lock y cubrir todos los escritores es coherente. No hay protección desplegada acreditada; F407-02 debe cerrarse antes de fijar vectores del token |
| RG05, recuperación | Recibo en el mismo commit y separar historia/estado actual son correctos. Ausencia permanece UNKNOWN; F407-01 impide dar por cerrada la tabla de resultados |
| Eventos | Outbox sin efectos antes de commit; entrega al menos una vez y deduplicación del consumidor declaradas. Su atomicidad y sus consumidores siguen por implementar/probar |
| Ciclo de vida y retirada | Identidad no reasignable, tombstone y retirada sin reabrir PATCH incondicional conservados como requisitos. Backup/restore, retención y capacidad siguen sujetos a B5 |

No se añaden hallazgos por el mero hecho de que B1–B5 estén pendientes: I407 ya
declara que build, constraints, cobertura, migraciones y ensayos están sin verificar.
En la implementación hay que fijar aislamiento y lectura tras esperar un conflicto
de inserción; PostgreSQL advierte diferencias de visibilidad en
[Read Committed](https://www.postgresql.org/docs/18/transaction-iso.html#XACT-READ-COMMITTED).
Esto es una obligación B2/B4 existente, no evidencia de una carrera ejecutada.

La matriz contiene doce casos de alto nivel, todos NOT_EXECUTED. A01/A02 no se
suman a ellos como pruebas remotas ni como tests de una implementación inexistente.
El cotejo mecánico de I407 sigue siendo válido en su alcance: JSON, enlaces y
flags correctos no equivalían a una revisión semántica favorable.

## Dictamen de avance y límites

Se requiere una revisión candidata que cierre F407-01/F407-02 antes de congelar
el contrato del parche. Se conserva B1–B5 como trabajo material posterior, sin
abrir otro plan de adquisición. I407 y sus hashes permanecen intactos; esta
revisión no los sustituye ni repara silenciosamente.

No se hicieron peticiones a Plane, D2, Drive o proveedores ni se ejecutaron
producto/componentes. A02 usa sólo JSON/hashlib locales. Cero envíos de las seis
intenciones, cero bindings, migraciones, cambios de cuotas o configuración.
D5/I122/PJC115-R2/E01–E05 mantienen no admisión. La revisión de concurrencia no
elimina las demás brechas globales G01–G07.

Validación: hashes de los tres artefactos I407, doce IDs únicos y estados intactos,
coherencia de flags, JSON, enlaces locales y whitespace. Publicación conserva 37
hallazgos históricos, sin hallazgos nuevos de este alcance; no es un PASS global.
No hay tests unitarios nuevos ni reejecución de campañas históricas por un dictamen
documental. Retirar informe/JSON I408 y su enlace sólo retira esta revisión; no
hay efectos remotos que compensar ni permiso para borrar fixtures anteriores.
