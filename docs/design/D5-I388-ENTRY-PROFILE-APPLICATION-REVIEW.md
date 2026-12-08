# I388 — Seis entradas revisadas; aplicación D2/Plane aún no admitida

Las seis entradas de I387 coinciden con sus fuentes guardadas y sus pins. Se prepara un borrador privado por entrada para requisitos D2 y su posible proyección Plane, sin asignar identidades, aprobar perfiles o generar comandos ejecutables. **La fidelidad está comprobada; ninguna entrada queda admitida para aplicar.**

English: review of six saved private entries and experimental AsciiDoc/HTML table profiles. Faithful source reconstruction does not establish semantic resolution, persistent identity, adapter compatibility or remote-write admission.

Fecha: 2026-12-08, Europe/Madrid. [I387](D5-I387-LIVE-DRIVE-EXTRACTION-PLANE.md) · [Dictamen saneado](../validation/D5-I388-application-preparation-review.json) · [Reconstructores experimentales](../../testing/D5/source_profile_review.py).

## Dictamen de las seis entradas

| Referencia de revisión | Fidelidad a fuente/pin | Tratamiento de contenido | Aplicación |
|---|---|---|---|
| A:1 | Confirmada | Conservar atributo literal pendiente de contexto | No admitida |
| A:2 | Confirmada | Conservar como requisito de su fuente | No admitida |
| A:3 | Confirmada | Conservar como requisito de su fuente | No admitida |
| B:1 | Confirmada | Conservar el texto de su propia fuente | No admitida |
| B:2 | Confirmada | Conservar como requisito de su fuente | No admitida |
| B:3 | Confirmada | Conservar como requisito de su fuente | No admitida |

A:n/B:n son referencias de revisión de esta captura, no claves persistentes de requisito. A:1 contiene un atributo AsciiDoc sin resolver. B:1 tiene texto expandido, pero eso no demuestra la procedencia de la expansión ni autoriza a sustituir A:1. Los pares A:2/B:2 y A:3/B:3 tienen texto idéntico; no se fusionan por texto o ID. Se conservan seis entradas cualificadas por fuente, sin afirmar seis requisitos distintos ni una identidad canónica común.

La revisión reconstruye el esperado de A desde los bytes completos guardados y de B desde la tabla observada, comprueba los hashes de fragmento/esperado y la correspondencia exacta con el paquete I387. No reconsulta Drive/Plane ni el modelo: no había incertidumbre de extracción que justificara otro consumo. El dictamen se refiere a esas capturas, no a las cabezas remotas actuales o una aceptación humana.

## Perfiles concretos para revisión

**AsciiDoc candidato:** una tabla literal `Ref/Driver`, dos celdas por fila en una línea e IDs únicos. Se conservan atributos y referencias literalmente; no se siguen includes, URLs o macros. Se rechazan cabeceras ambiguas, IDs repetidos, tablas sin cierre y celdas multilínea fuera de este subconjunto. No es un parser AsciiDoc general ni amplía los perfiles admitidos de ingesta. El selector fuente añade contexto de cabecera; el fragmento preparado de I387 no se confunde con un archivo original completo.

**HTML candidato:** una tabla observada `Ref/Driver`, con extracción de texto sintáctico de celdas, entidades decodificadas, espacios colapsados y separación de párrafos/saltos. Se permiten columnas de presentación inertes; se rechazan etiquetas fuera del subconjunto, contenido activo, anidación de tablas u ocultación explícita. Los enlaces no se consultan. Esto precisa la referencia de I387 a texto «visible/renderizado»: no se evalúa CSS ni se acredita visibilidad de navegador. Tampoco se validan gramática HTML general, bytes completos del archivo o revisión remota inmutable. El fragmento sigue siendo evidencia de observación, no captura íntegra de fuente.

Estos perfiles son utilidades diagnósticas bajo `testing/D5`, sin registro en `source_ingest` o SQL. La condición de formatos experimentales de A57 permanece. La revisión de fidelidad no decide la resolución del atributo, identidad entre documentos o aceptación de contenido.

## Borrador privado D2 y Plane

La [base D2](../../migrations/V1__core_domain.sql) distingue `requirements` de `tasks`: un requisito exige proyecto D2 y clave única por proyecto, y su procedencia usa revisión/localizador. El UUID del proyecto Plane no se reutiliza como proyecto D2. Se propone REQUIREMENT/DRAFT con texto literal, dejando en null proyecto, UUID, clave, revisión y versión esperada hasta resolver el binding y contrato de importación.

El [adaptador actual](../../source_ingest/postgres.py) sólo admite tres perfiles Markdown/registro. [V33](../../migrations-d5-proposed/V33__synthetic_backlog_mapping.sql) proyecta Item/Objective a tareas BACKLOG sintéticas; no ofrece importación de estos requisitos. No se renombra AsciiDoc/HTML a Markdown, no se etiqueta la muestra como registro y no se reutiliza APPLY_TASK_PROPOSALS como si fuera aplicación de requisitos. No se modifica ni ejecuta SQL.

Para Plane el borrador conserva el nombre candidato derivado del texto, pero deja sin decidir tipo de elemento, estado concreto, correlación y versión remota. Backlog es sólo grupo candidato para revisión, sin convertir un requisito en tarea aprobada o asignar estado por defecto. El paquete contiene `api_payload=null`, `http_request=null` y `write_permitted=false`. La verificación de destino de I387 sigue siendo histórica; no prueba CAS, unicidad o autorización de una futura entrega. El YAML continúa en sólo lectura, sin cambios.

**Siguiente trabajo material:** vincular el contexto del atributo de A:1 y la procedencia del HTML; decidir identidad cualificada y proyecto D2; concretar el contrato de importación/revisión de REQUIREMENT y su mapping Plane. Sólo después podrá prepararse un manifiesto de aplicación con pins, precondiciones y aprobación propios, preservando [A54/A57/A58](D5-I23-GLOBAL-INTEGRATION-DESIGN.md). Cambiar read_only por sí solo no resolvería esos pendientes.

## Validación y efecto

`python3 -m unittest testing.D5.test_source_profile_review testing.D5.test_integration_handoff testing.D5.test_litellm_validation testing.D5.test_project_samples -v`: **32 pruebas offline pasan**, incluidas 9 nuevas de perfiles. La reconstrucción privada confirma seis correspondencias, un atributo sin resolver y dos pares de texto igual sin fusionarlos. No hay peticiones nuevas de red, cuotas/configuración cambiadas, escrituras D2/Plane, activación I122/PJC115-R2 o cierre D5.

La publicación contiene sólo código genérico, pruebas sintéticas y resumen saneado. El paquete privado I388 conserva textos, candidatos, locators y pin del paquete anterior; queda fuera de Git junto a las capturas. Retirar informe/JSON I388 y helper/pruebas de perfiles revierte esta unidad local sin alterar I387 o efectos remotos. No se crea otro ciclo documental de adquisición.
