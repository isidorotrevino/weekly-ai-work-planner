# I393 — Candidato 03 con contexto sin continuaciones ni aliases de casing

Se prepara una revisión del candidato 02 que implementa F391-01: rechaza continuaciones y exige nombres de atributo ya canónicos en minúsculas, sin interpretar o normalizar la fuente. Las seis entradas, siete localizadores y el ledger permanecen idénticos. **Candidato 03 preparado para revisión; RECONSTRUCTED_NOT_ADMITTED.**

English: candidate-03 enforces canonical lowercase attribute names and rejects terminal-backslash values without line folding. Original candidates and identities are preserved; no D2/Plane write or operational admission.

Fecha: 2026-12-08, Europe/Madrid. [Hallazgo I392](D5-I392-CANDIDATE-02-REVIEW.md) · [Resultados](../validation/D5-I393-candidate-03-preparation.json) · [Guía del candidato 03](../../testing/D5/IMPORT-CANDIDATE-03.md).

## Reparación concreta

El [helper](../../testing/D5/import_contract.py) separa la validación del contexto de la sustitución. Cada nombre de declaración y el selector independiente deben ajustarse a `[a-z0-9_][a-z0-9_-]{0,63}`. Se rechazan mayúsculas, nombres mixtos y aliases en cualquier parte del contexto; no se llama a lower ni se escoge silenciosamente una declaración sobre otra. Los valores conservan sus mayúsculas, y los comentarios de línea no se tratan como declaraciones.

Un valor terminado en barra inversa se rechaza, también si quedan espacios o tabs después. Esto cubre las continuaciones suaves y `+` con barra de salto duro, sin plegar líneas. El subconjunto cerrado también rechaza una barra terminal que se quisiera usar literalmente: es una restricción explícita de este perfil, no soporte general AsciiDoc. Una barra interna, texto de valor en mayúsculas o un plus sin barra terminal continúan siendo datos literales válidos.

Se conservan los rechazos anteriores de unsets, condicionales, includes, bloques, duplicados, valores recursivos y NUL. El [reconstructor](../../testing/D5/import_reconstruction.py) valida el contexto completo antes de extraer las filas, incluso si ninguna contiene la referencia al atributo. Un blob de contexto no usado no elude la gramática declarada.

## Candidato y continuidad

El materializador emite el schema `d5.i393.requirement-import-contract.candidate-03.v1`, estado CONCRETE_CANDIDATE_03_NOT_ADMITTED y políticas explícitas de nombres/valores. La precondición normativa añade su comprobación antes de revisión y de cualquier futuro APPLY. El validador reconstruye ese manifiesto completo desde base/pin y capturas independientes, destino/backlog observados y nombre canónico del atributo; las flags del candidato no son prueba.

No se acepta implícitamente un envelope del candidato 02 bajo el protocolo 03. Sus archivos y evidencias históricas siguen intactos; la guía anterior remite al protocolo actual. El nuevo manifiesto requiere su propio pin y revisión, sin heredar aceptación. La base I389 y su ledger se conservan; el paquete privado de comprobación fija también el hash del candidato 02 revisado en I392.

Con las capturas reales, las seis entradas, textos normalizados, siete locators, bindings candidatos y descriptores de captura son idénticos a los del candidato 02. No se regeneran UUIDs ni se fusionan documentos. El contexto actual cumple las restricciones nuevas; no se editan atributos o fuentes para hacerlo pasar. El cambio está en el contrato de contexto y la versión de revisión, no en el contenido.

## Validación

| Comprobación | Resultado |
|---|---|
| Tres casos de I392 en el helper | 3 rechazos |
| Mismos contextos con nuevos pins sintéticos en reconstrucción completa | 3 rechazos, sin materializar candidato |
| Contexto no usado por las filas | Las mismas tres variantes se rechazan |
| Candidato privado real | 6 entradas / 7 locators; RECONSTRUCTED_NOT_ADMITTED |
| Variantes re-selladas de políticas, schema, write flag y deriva de texto/mapping | 6 de 6 rechazadas |

La campaña indicada en el JSON ejecuta **63 pruebas offline sin fallos**. Cubre orden inverso de aliases, nombre sólo en mayúsculas, selector no canónico, barra terminal con whitespace, valores válidos con casing/plus/barra interna y el límite de versión 02/03. Las caracterizaciones del paquete privado se registran aparte y no se suman como nuevas pruebas unitarias.

No se hacen nuevas llamadas a Drive/LiteLLM/Plane ni consultas D2. El destino sigue siendo la observación GET de I389, no evidencia fresca. Continúan pendientes catálogo/ownership, aceptación del proyecto y perfiles, handler transaccional/recibos/intención durable, aprobación exacta y garantías remotas. La implementación de F391-01 queda pendiente de revisión independiente; no admite I122/PJC115-R2 ni cierra D5.

La publicación contiene helpers genéricos, regresiones sintéticas, guías y resumen saneado. Candidato 03, capturas, textos, ledger, UUIDs, endpoints y credenciales siguen privados. No se cambian YAML, cuotas, reservas o configuración, ni se escribe D2/Plane. Retirar la revisión de helpers/pruebas/guías y los archivos I393 revierte la unidad local sin alterar los candidatos históricos o servicios. No hay efectos remotos que deshacer ni se abre otro ciclo de adquisición documental.
