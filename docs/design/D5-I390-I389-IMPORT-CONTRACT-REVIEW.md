# I390 — I389 requiere tres correcciones antes de admitir aplicación

**Dictamen: CHANGES_REQUIRED; no admisión mantenida.** La revisión confirma el sello, capturas, identidades y seis mappings actuales, pero detecta una codificación D2 sin definir, contextos de atributo no rechazados y una precondición de reconstrucción semántica incompleta. No se altera el contrato privado sellado ni se escribe en D2/Plane.

English: review of the I389 candidate and D2/remote prerequisites. Three contract findings remain open; current private data reconstructs correctly. No original-approval bypass, SQL execution failure or deployed vulnerability is claimed.

Fecha: 2026-12-08, Europe/Madrid. [Contrato revisado I389](D5-I389-REQUIREMENT-IMPORT-MAPPING-CONTRACT.md) · [Resultados y casos sintéticos](../validation/D5-I390-I389-contract-review.json).

## Hallazgos

| ID | Hallazgo | Evidencia y reparación concreta |
|---|---|---|
| F389-01 · P2 | Frontera de tipo de los localizadores sin definir | Los 7 `source_links_candidate.source_locator` son objetos; [D2](../../migrations/V1__core_domain.sql) declara `source_locator text NOT NULL`. El contrato debe fijar codificación textual canónica, versión, pin y espacio de coordenadas antes de llamar a un handler. |
| F389-02 · P2 | El helper de atributos acepta contextos fuera del subconjunto literal | Cuatro reproducciones sintéticas sustituyen un valor después de anularlo, dentro de comentario de bloque o en un condicional no evaluado. Debe validar un contexto literal cerrado o rechazar construcciones no soportadas, sin ejecutar un intérprete. |
| F389-03 · P2 | Falta una precondición normativa de reconstrucción semántica completa | El preflight exige hashes de captura/contexto y aprobación de manifiesto, pero debe exigir reconstrucción de fuente→normalización→D2→Plane y comparación íntegra. El candidato actual concuerda; la regla es necesaria para revisiones futuras y el handler aún pendiente. |

**F389-01:** mantener el locator estructurado en la preparación es razonable, pero no define qué texto persiste ni qué hash/comparación usa D2. La reparación candidata propuesta en el paquete privado es JSON canónico como string, con schema, captura y coordinate_space. Se distinguen líneas del archivo completo A, filas del fragmento HTML observado B y declaración del archivo de contexto. No se afirma que un INSERT haya fallado: no se ejecutó SQL ni existe un handler de esta importación. Los locators propuestos no se aplican o aprueban en I390.

**F389-02:** `resolve_literal_attribute` busca una declaración con regex sin validar el contexto. Acepta tanto `:party!:` como `:!party:` después de una asignación, una asignación dentro de `////` y una dentro de `ifdef`. Las [anulaciones](https://docs.asciidoctor.org/asciidoc/latest/attributes/unset-attributes/) y [condicionales](https://docs.asciidoctor.org/asciidoc/latest/directives/conditionals/) tienen semántica propia; una declaración encontrada no acredita un atributo efectivo. Las [entradas dentro de bloques](https://docs.asciidoctor.org/asciidoc/latest/attributes/attribute-entries/) tampoco deben tratarse como una declaración plana válida. Para el helper acotado, el criterio recomendado es rechazar contexto no soportado, no intentar resolverlo por inferencia. El archivo real observado en I389 no contiene los casos probados: se mantiene su comprobación puntual, sin elevarla a soporte general.

Reproducción mínima, sin red ni datos privados:

```python
from testing.D5.import_contract import resolve_literal_attribute
resolve_literal_attribute('Keep {party}.', ':party: Example\n:party!:\n', 'party')
# Actual: 'Keep Example.'; el subconjunto acotado debe rechazar este contexto.
```

**F389-03:** se cambió sólo un título D2 en una copia en memoria. Los pins de captura/contexto permanecieron iguales y pudo calcularse un nuevo digest canónico, pero título normalizado y mapping dejaron de concordar. El digest nuevo **no coincide con el pin/aprobación original**: esto no demuestra un bypass de I389. Demuestra que hashes de entradas y serialización, por sí solos, no verifican la derivación antes de revisar/admitir una versión nueva. La regla de reconstrucción debe fijar inputs, versión de perfil/normalización, ledger, locators y destino/estado observados, comparar todos los campos y exigir nuevo pin/revisión cuando cambie cualquiera. El hash original no se modifica.

## Comprobaciones positivas y precondiciones pendientes

Se verificaron sello canónico y pin de I388, tres capturas, ausencia de colisiones entre UUIDs candidatos, claves cualificadas, siete referencias proyecto/documento/revisión y seis derivaciones de título/mapping. La clave `(project_id, proposal_id)` está separada del hash del payload; el replay con hash distinto se especifica como conflicto. Las fuentes y contextos no se sustituyen, fusionan o publican. Estas comprobaciones son locales sobre capturas, no pruebas de un handler o transacción desplegados.

| Precondición D2/remota | Disposición I390 |
|---|---|
| Catálogo D2, ausencia y ownership de fuentes/aliases | No comprobados; no hay binding a una base D2 disponible y no se consulta producto |
| Proyecto y política D2 | Sólo propuesta nueva PAUSED; no creado ni aceptado como registro existente |
| Perfiles y grado de captura | Experimentales; B sigue siendo fragmento observado, sin bytes originales completos/revisión inmutable |
| Handler, recibo, atomicidad e intención durable | Especificación pendiente de implementación y evidencia, no garantía probada |
| Plane, estado y defaults | Observación GET de I389, no refrescada; campos nativos/defaults pendientes de comprobación desplegada |
| Unicidad/correlación y condiciones remotas | No acreditadas; un external_id o marcador de texto no prueba deduplicación, y GET+PATCH no es CAS |
| Modo sólo lectura y no admisión | Conservados; las tres correcciones no bastarían por sí solas para levantar A58 |

No se repiten llamadas al modelo o servicios del usuario: no podrían resolver estos defectos de contrato ni demostrar condiciones atómicas por lectura. Los pendientes ya declarados en I389 se conservan como pendientes; no se convierten en defectos nuevos ni se marcan cerrados por publicar esta revisión.

## Validación, alcance y continuación

`python3 -m unittest testing.D5.test_import_contract -q`: **9 pruebas existentes pasan**. Se caracterizan aparte **4 contextos que deberían rechazarse y actualmente se sustituyen**; no se presentan como cuatro PASS funcionales ni se suman a la campaña previa de 41. Se comprueban 7 tipos de locator y 6 derivaciones privadas. Las copias mutadas permanecen en memoria; el contrato/ledger I389 y las capturas quedan intactos.

El paquete privado de revisión conserva los siete locators textuales candidatos, pin de I389 y caracterizaciones. La publicación sólo contiene dictamen saneado y casos sintéticos; excluye fuentes/textos reales, ledger, UUIDs, claves, endpoints y YAML. No se cambian cuotas/configuración ni se ejecutan SQL, modelos, writes Plane, scheduler o I122/PJC115-R2. D5 y la no admisión permanecen abiertos.

Siguiente corrección concreta: codificación normativa de locators, contexto de atributo cerrado y reconstrucción semántica obligatoria, conservando el ledger de I389 y sometiendo cualquier revisión al nuevo pin íntegro. No se inicia otro plan de adquisición o cadena de autoridad. Retirar informe/JSON I390 revierte sólo esta revisión documental; no altera I389 ni hay efectos D2/Plane que deshacer.
