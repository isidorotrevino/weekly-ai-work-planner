# I392 — Dos reparaciones verificadas; contexto literal aún incompleto

**Dictamen: CHANGES_REQUIRED; no admisión mantenida.** Los siete localizadores y la reconstrucción íntegra del candidato 02 quedan verificados en el alcance revisado. Los cuatro contextos históricos de F389-02 se rechazan, pero aparecen tres casos residuales de continuaciones y alias de nombre. El candidato real sigue reconstruyendo correctamente y no contiene esa sintaxis.

English: candidate-02 review confirms TEXT locators and independent-input reconstruction. A residual closed-context grammar finding remains; no original-pin bypass, current-capture corruption or remote admission is claimed.

Fecha: 2026-12-08, Europe/Madrid. [Preparación I391](D5-I391-CANDIDATE-02-IMPORT-REVISION.md) · [Resultados y casos sintéticos](../validation/D5-I392-candidate-02-review.json).

## Disposición de F389-01–03

| Hallazgo original | Resultado I392 | Evidencia y límite |
|---|---|---|
| F389-01 | Reparación verificada para este candidato | 7 strings JSON canónicos, pins, coordenadas y vínculos proyecto/documento/revisión cotejados con capturas; sin SQL o roundtrip a D2 |
| F389-02 | Cuatro casos anteriores reparados; residual F391-01 abierto | Anulaciones, bloque y condicional de I390 se rechazan; continuaciones y alias de mayúsculas aún se aceptan |
| F389-03 | Reparación verificada con inputs independientes | Las 6 entradas reconstruyen y 15 mutaciones semánticas re-selladas se rechazan; no es admisión de un handler general |

Se verificaron sello del candidato, pin de la base I389 y conservación del ledger. Para A se cotejó la línea física seleccionada; para B, la fila de la tabla observada mediante una lectura de celdas separada; para el contexto, su declaración única. Los hashes y el espacio de coordenadas coinciden con la captura referida en los siete vínculos. B continúa siendo un fragmento, sin prueba de bytes originales completos o visibilidad CSS.

El validador se invocó con base/pin y capturas independientes del candidato, más el destino/backlog de la observación I389. Se alteraron en memoria títulos D2, pares de título/mapping coherentes entre sí, preflight, namespace y proyecto. Las 15 variantes recibieron nuevo digest válido y fueron rechazadas frente a la reconstrucción. No se cambiaron los archivos o inputs originales ni se tomaron flags del candidato como autoridad.

## F391-01 — Gramática cerrada residual · P2

El [helper literal](../../testing/D5/import_contract.py) permite cualquier valor sin llaves/controles tras `:name:` y distingue nombres por su spelling exacto. Por eso acepta estos tres contextos que el subconjunto plano debería rechazar:

| Caso sintético | Observación actual | Criterio requerido |
|---|---|---|
| Valor terminado en espacio + `\`, seguido de otra declaración | Sustituye el primer valor con la barra literal y trata la línea siguiente como otra declaración | Rechazar continuación de valor no soportada |
| Valor terminado en ` + \`, seguido de otra declaración | También se sustituye como valor plano | Rechazar la variante de continuación con salto duro |
| `:party:` y `:PARTY:` con valores diferentes | Acepta ambas declaraciones como únicas y elige la minúscula | Definir casing canónico y rechazar o detectar el alias duplicado |

AsciiDoc reconoce [continuaciones de valores](https://docs.asciidoctor.org/asciidoc/latest/attributes/wrap-values/) con espacio y barra final, incluida la variante de salto duro. Sus [nombres de atributo](https://docs.asciidoctor.org/asciidoc/latest/attributes/custom-attributes/) se almacenan en minúsculas. No se exige añadir un intérprete: la corrección apropiada para este perfil acotado es rechazar sintaxis no soportada y fijar una política de nombres, por ejemplo sólo nombres canónicos minúsculos. No deben plegarse líneas o resolver aliases por inferencia silenciosa.

Reproducción mínima sin red ni datos privados:

```python
from testing.D5.import_contract import resolve_literal_attribute
resolve_literal_attribute('Keep {party}.', ':party: Example\n:PARTY: Different\n', 'party')
# Actual: 'Keep Example.'; no detecta el alias de una misma entrada AsciiDoc.
```

Los tres casos también pasan `reconstruct_candidate` y `validate_candidate` con una **base sintética nueva, explícitamente re-pinneada**, que incluye el contexto modificado. El resultado continúa siendo RECONSTRUCTED_NOT_ADMITTED y write_permitted=false. No se presenta esto como bypass del pin de I391: modificar el contexto de la base original sin actualizar su pin confiable sigue rechazándose. La brecha es que el helper aplica el rótulo de contexto plano cerrado a una gramática todavía incompleta.

La captura real no tiene continuaciones ni aliases de casing. Los seis requisitos y siete locators originales siguen válidos en esta revisión puntual; no se atribuye al dato real una corrupción observada sólo en caracterización sintética. El hallazgo afecta al contrato/helper de contexto y debe resolverse antes de concluir la reparación completa de F389-02 o adoptar ese subconjunto para otros contextos.

## Precondiciones conservadas y validación

Catálogo/ownership D2, aceptación del proyecto y perfiles, handler de revisión/aplicación con recibo/intención durable, aprobación exacta y garantías remotas de campos/defaults/unicidad/condición siguen pendientes. Los GET de I389 no se refrescan ni se reinterpretan como prueba de capacidades de escritura. Cambiar read_only por sí solo no resolvería esos pendientes. No se crean hallazgos nuevos por la mera existencia de estas limitaciones ya declaradas.

`python3 -m unittest testing.D5.test_import_contract testing.D5.test_source_locator testing.D5.test_import_reconstruction -q`: **24 pruebas existentes pasan**. Se caracterizan aparte 4 rechazos históricos, 3 aceptaciones residuales indebidas y 15 rechazos de mutación sobre el candidato real. No se suman como 22 pruebas unitarias nuevas ni se reejecuta sin motivo la campaña previa de 56. Los tres nuevos contextos se guardan como evidencia de fallo de perfil, no como PASS funcional.

El paquete privado conserva la revisión y el pin de I391; la publicación sólo incluye este dictamen saneado y datos sintéticos. Candidatos I389/I391, capturas, ledger, textos reales, UUIDs, endpoints y credenciales quedan intactos y fuera de Git. No hay peticiones nuevas a servicios del usuario, consultas/escrituras D2, writes Plane, cambios de cuotas/configuración/YAML, admisión I122/PJC115-R2 o cierre D5.

Siguiente corrección concreta: rechazo de continuaciones y política canónica de nombres en el contexto, con las tres regresiones y nueva revisión íntegra conservando las identidades. No se abre otro ciclo de adquisición documental. Retirar informe/JSON I392 revierte únicamente esta revisión; no hay efectos D2/Plane que deshacer.
