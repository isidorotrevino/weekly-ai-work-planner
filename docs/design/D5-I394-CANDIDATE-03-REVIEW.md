# I394 — Reparación F391-01 verificada; aplicación aún no admitida

**Dictamen: reparación confirmada para el alcance revisado, sin hallazgos nuevos.** El candidato 03 rechaza continuaciones y aliases de mayúsculas, preserva sus datos e identidades y mantiene la reconstrucción íntegra. Esto completa la revisión técnica de F391-01; no admite importación, escrituras Plane o cierre D5.

English: scoped candidate-03 review confirms F391-01, preserves locator/reconstruction repairs and finds no additional defect in the reviewed scope. This is not operational admission, general AsciiDoc conformance or proof of a deployed importer.

Fecha: 2026-12-08, Europe/Madrid. [Preparación I393](D5-I393-CANDIDATE-03-CONTEXT-REVISION.md) · [Dictamen estructurado](../validation/D5-I394-candidate-03-review.json) · [Política del candidato 03](../../testing/D5/IMPORT-CANDIDATE-03.md).

## Resultado de la revisión

| Comprobación | Resultado y límite |
|---|---|
| F391-01: continuación suave, continuación dura y alias de casing | Los 3 casos de I392 se rechazan en helper, reconstrucción con referencia y reconstrucción sin uso del atributo |
| Nombres y valores límite | 12 casos negativos rechazados y 5 positivos aceptados conservando el valor literal; la matriz negativa incluye los 3 históricos |
| Continuidad | Sello válido; 6 entradas, ledger y descriptores de captura idénticos al candidato 02; I389/I391/I393 intactos |
| F389-01 | 7 localizadores TEXT canónicos con pin, posición y vínculo proyecto/documento/revisión cotejados con capturas |
| F389-03 | Reconstrucción correcta con inputs independientes; 11 variantes semánticas/de política re-selladas se rechazan |
| Frontera 02/03 | El candidato 02 no se acepta implícitamente como 03; no se hereda aceptación o aprobación |

Se examinó la implementación y se reprodujo el contrato privado desde base/pin, tres capturas y destino/backlog de I389 suministrados por separado. Los datos del candidato no se usan como prueba de autorización. Para los locators se cotejaron líneas de A, filas de la tabla observada B y la declaración de contexto; no se afirma un roundtrip SQL ni visibilidad de navegador.

## F391-01 confirmado en su alcance

El [validador de contexto](../../testing/D5/import_contract.py) exige que selector y declaraciones ya usen nombres ASCII canónicos minúsculos. No aplica lower, no escoge una declaración entre aliases ni cambia mayúsculas del valor. Los comentarios de línea no se convierten en declaraciones.

Rechaza valores terminados en barra inversa tras retirar espacios/tabs finales. Se comprobaron las formas suave/dura, whitespace posterior, CRLF y barra terminal literal. La restricción es deliberada: no se interpretan o pliegan líneas. El nombre con 64 caracteres se acepta y el de 65 se rechaza; también se rechazan alias invertido, mayúscula ajena al atributo seleccionado, selector no canónico, guion inicial inválido y duplicado exacto.

Los controles positivos conservan mayúsculas de valor, plus sin continuación y barra interna, así como comentarios y booleanos vacíos no usados. No se convierte el subconjunto en un intérprete AsciiDoc o una garantía para cualquier documento.

Los tres casos históricos se probaron además con **bases sintéticas nuevas explícitamente re-pinneadas**, tanto con referencia en las filas como sin ella. En ambos modos se rechazan antes de materializar el candidato. El contexto completo se valida incondicionalmente, no sólo cuando una fila necesita sustitución. No se plantea un bypass de pins anteriores: la reparación se comprueba dentro del modelo de inputs independientes declarado.

Las 11 variantes en memoria alteran políticas, fuente literal, estado, namespace, proyecto, schema, preflight, write flag o un título/mapping coherente pero ajeno a la fuente. Reciben nuevo digest válido y se rechazan por la reconstrucción completa. Los archivos y capturas no se modifican. El resultado del candidato real continúa siendo RECONSTRUCTED_NOT_ADMITTED con write_permitted=false.

## Lo que esta revisión no admite

La revisión técnica de F391-01 se da por completada en este alcance; no sustituye aprobación del manifiesto ni precondiciones de aplicación. Catálogo/ownership D2, aceptación de proyecto y perfiles, handler de revisión/aplicación con recibo e intención durable y garantías remotas siguen pendientes. El proyecto D2 sigue sólo propuesto y B sigue siendo un fragmento observado, sin bytes originales completos/revisión remota inmutable acreditada.

El destino y backlog son el snapshot GET de I389, no evidencia fresca de campos nativos, defaults, unicidad o condición atómica. No se reconsulta producto o servicios del usuario: esas garantías no se obtienen mediante otro replay del helper. Se conservan el modo sólo lectura, A58 y la no admisión de I122/PJC115-R2/D5.

## Validación y publicación

`python3 -m unittest testing.D5.test_import_contract testing.D5.test_source_locator testing.D5.test_import_reconstruction -q`: **31 pruebas pertinentes pasan**. No se reejecuta sin cambios la campaña previa de 63. Los replays históricos, matriz de límites y 11 mutaciones son caracterizaciones separadas, con solapamiento explícito; no se suman como nuevas pruebas unitarias.

El paquete privado conserva la revisión y el hash de I393. La publicación sólo contiene dictamen saneado y casos/contadores sintéticos, sin fuentes, textos reales, ledger, UUIDs, endpoints o claves. No se cambian YAML, cuotas, reservas o configuración, no se escribe D2/Plane y no hay llamadas nuevas a Drive/LiteLLM/Plane. No se crea otro ciclo de adquisición documental.

El siguiente trabajo material es resolver las precondiciones D2 y remotas conservadas sobre este candidato concreto, con alcance verificable y sin dar por existente el proyecto propuesto. Retirar informe/JSON I394 revierte sólo esta revisión; los candidatos históricos y servicios permanecen intactos y no hay efectos D2/Plane que deshacer.
