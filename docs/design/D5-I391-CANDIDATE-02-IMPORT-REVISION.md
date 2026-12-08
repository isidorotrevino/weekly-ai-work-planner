# I391 — Candidato 02 con localizadores, contexto y reconstrucción corregidos

Se prepara una revisión privada de I389 que implementa las tres correcciones de I390. Reconstruye las seis entradas reales y siete vínculos, conserva el ledger de identidades y rechaza las mutaciones caracterizadas. **Resultado: RECONSTRUCTED_NOT_ADMITTED; pendiente de revisión independiente, no de aplicación automática.**

English: candidate-02 implements the three review fixes with canonical TEXT locators, a closed literal context grammar and whole-manifest reconstruction. Independent source/target inputs are required. No SQL, service configuration change or remote admission.

Fecha: 2026-12-08, Europe/Madrid. [Hallazgos I390](D5-I390-I389-IMPORT-CONTRACT-REVIEW.md) · [Resultados](../validation/D5-I391-candidate-02-preparation.json) · [Guía de helpers](../../testing/D5/IMPORT-CANDIDATE-02.md).

## Correcciones preparadas

| Hallazgo | Cambio del candidato 02 | Evidencia actual |
|---|---|---|
| F389-01 | `source_locator` es texto JSON canónico versionado, con pin y espacio de coordenadas | Los 7 localizadores reales se codifican/decodifican como texto; se rechazan objetos, tipos de posición erróneos, claves extra y otras serializaciones |
| F389-02 | Contexto cerrado: declaraciones literales únicas, líneas vacías y comentarios de línea | Los 4 casos de I390 ahora se rechazan; el contexto privado actual sigue siendo compatible |
| F389-03 | Reconstrucción íntegra desde inputs independientes y comparación completa | Las 6 entradas reconstruyen; se rechazan 32 candidatos alterados y re-sellados en memoria |

### Localizadores D2

[Encoder/decoder](../../testing/D5/source_locator.py), schema `d5.source-locator.v1`: claves cerradas schema, capture_sha256, coordinate_space y position; JSON compacto, claves ordenadas, Unicode preservado y sin salto final. La columna D2 recibiría **el string completo**, no el objeto JSON de preparación. El decoder exige esa misma serialización para evitar variantes ambiguas del locator que participa en identidad de vínculo.

Se distinguen líneas UTF-8 del archivo observado completo, filas de la tabla-fragmento HTML y nombre del atributo en el contexto plano observado. Una fila HTML de requisito empieza después de la cabecera. Los pins atan coordenadas a la captura concreta; no crean identidad persistente de tarea, revisión remota inmutable o bytes originales del HTML. La posición se reconstruye desde las capturas, no desde el locator aportado por el candidato.

### Atributo literal

El [helper](../../testing/D5/import_contract.py) valida todo el contexto antes de sustituir. Rechaza anulaciones con ambas formas de `!`, condicionales, includes, comentarios de bloque, sintaxis no soportada, duplicados y valores recursivos; no los interpreta ni sigue. Admite atributos booleanos vacíos no usados y comentarios de línea. La prueba anterior que toleraba un include en el contexto se ajusta al contrato cerrado; los includes literales de la fuente AsciiDoc siguen sin ejecutarse.

La declaración real de I389 pertenece al subconjunto permitido, conserva su valor observado y sigue produciendo el título normalizado revisado. No se modifican la fuente, el contexto, el ledger o el candidato original. Los resultados históricos de I390 no se reescriben.

### Reconstrucción completa

El [reconstructor](../../testing/D5/import_reconstruction.py) recibe bytes y pin confiable de I389 desde la revisión previa, tres blobs de captura, nombre del atributo y destino/backlog observados por separado. No toma el pin confiable, capturas, ruta o prueba de autorización del candidato a validar. No abre ninguna ruta proporcionada por ese candidato.

Comprueba el sello de la base y los hashes de blobs; conserva el ledger; reextrae las filas de los perfiles experimentales, resuelve el contexto acotado y reconstruye títulos, claves D2, vínculos textuales, procedencia y todos los campos Plane. Materializa la revisión completa con reglas normativas de validación **antes de REVIEW y de cualquier futuro APPLY**. El validador compara el manifiesto canónico entero, incluidas reglas, identidades, destino y flags, y nunca devuelve permiso de escritura.

Una mutación re-sellada no pasa por tener un hash válido: incluso títulos y campos D2/Plane coherentes entre sí se rechazan si no reconstruyen contra los inputs independientes. Se rechazan también cambios de locator, estado, external_id, proyecto, preflight y write flag. Reemplazar la base requiere un pin confiable distinto y su revisión; no se acepta que el candidato se autorice a sí mismo.

## Validación y límites

La campaña indicada en el JSON ejecuta **56 pruebas offline, sin fallos**. Sobre el candidato privado real se comprobaron por separado 7 localizadores, las 6 entradas, los 4 rechazos históricos y 32 mutaciones en memoria re-selladas, todas rechazadas. Las caracterizaciones no se suman como nuevas pruebas unitarias. I389 y su ledger permanecen idénticos; las identidades no se regeneran, fusionan o adoptan por similitud.

No se hacen nuevas peticiones a Drive, LiteLLM o Plane ni consultas D2. El destino sigue siendo la observación GET de I389, no evidencia fresca de capacidades. El proyecto D2 sigue sólo propuesto; los perfiles siguen experimentales y B conserva grado de fragmento observado. El handler transaccional, recibos/intenciones durables, catálogo/ownership, aprobación del manifiesto y garantías remotas siguen pendientes. Corregir el contrato no acredita esas precondiciones ni levanta el modo sólo lectura/A58.

La publicación contiene código genérico, fixtures sintéticos de las pruebas, guía y resumen saneado. Candidato 02, inputs, capturas, textos, ledger, UUIDs, endpoints y credenciales siguen privados. No se cambian YAML, cuotas, reservas o configuración, no se escribe D2/Plane y no se habilita I122/PJC115-R2 o cierre D5.

Rollback de la unidad: retirar informe/JSON, guía y helpers/pruebas nuevos, y revertir la revisión del helper de atributos y sus pruebas, conserva las evidencias históricas y no afecta servicios. No hay efectos remotos que deshacer. El siguiente paso es revisar el candidato 02 concreto frente a estos tres hallazgos y las precondiciones conservadas, sin otra cadena de adquisición documental.
