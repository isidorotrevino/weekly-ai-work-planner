# I389 — Contexto resuelto y contrato candidato concreto D2/Plane

Se encontró una declaración literal única del atributo en el archivo de contexto de la carpeta autorizada. Su sustitución acotada hace coincidir A:1 con B:1 sin modificar la fuente ni fusionar documentos. Se prepara un proyecto D2 nuevo como propuesta aislada, con identidades propias, y un contrato privado completo de importación y espejos Plane. **No se afirma un binding D2 existente ni se admite su aplicación.**

English: observed attribute context resolved; concrete private project/identity ledger and REQUIREMENT import/Plane mirror contract prepared for review. No database or remote write, quota/configuration change or operational admission.

Fecha: 2026-12-08, Europe/Madrid. [Revisión I388](D5-I388-ENTRY-PROFILE-APPLICATION-REVIEW.md) · [Resumen saneado](../validation/D5-I389-import-mapping-contract.json) · [Helpers y garantías](../../testing/D5/import_contract.py).

## Contexto y procedencia

La fuente A contiene un include literal del archivo de atributos. Se localizó ese archivo en la misma carpeta mediante metadatos Drive y se capturaron sus 487 bytes. La declaración seleccionada es única, literal y sin referencia recursiva. El helper resuelve sólo ese atributo desde los bytes observados: no ejecuta AsciiDoc, includes, macros, URLs ni código. Se conserva el texto original y se registra separadamente el título normalizado con hash del contexto.

A:1 normalizado coincide con B:1; eso no demuestra el build histórico del HTML ni una revisión conjunta inmutable. Ahora los tres pares coinciden en texto bajo la normalización propuesta, pero siguen siendo seis entradas cualificadas por fuente, no tres identidades canónicas inferidas. A mantiene bytes completos; B sólo una tabla observada, ahora materializada como fragmento UTF-8 con hash propio. No se convierte ese fragmento en el HTML original ni se extienden perfiles aprobados.

## Proyecto e identidades D2 concretos

El ledger privado reserva UUID nuevos para un proyecto piloto propuesto, tres documentos, tres revisiones de captura y seis requisitos. El proyecto propone DRIVE_PLANE y estado PAUSED; no existe una consulta al catálogo D2 que confirme ausencia o presencia y no se crea nada. Es una propuesta aislada elegida para preparar el contrato con los datos disponibles, no un proyecto de negocio existente identificado por inferencia. Su UUID es distinto al UUID de Plane; tampoco se reutilizan IDs de Drive como claves primarias.

Cada requisito conserva un UUID candidato y una clave `<document_uuid>:<source_id>`, independientes de línea, revisión, texto y posición A:n/B:n. Las identidades se guardan una vez en el ledger privado; revisiones futuras deben reutilizarlas o tramitar un cambio explícito, sin regenerarlas silenciosamente. No se deduplica por título o ID local compartido. El catálogo deberá comprobar también aliases/propiedad del archivo Drive antes de insertar, porque [source_documents](../../migrations/V1__core_domain.sql) impone unicidad de fuente.

Las seis filas candidatas son REQUIREMENT/DRAFT, nunca tareas activas. Se proponen siete vínculos de procedencia: uno por requisito y uno adicional para el contexto de A:1. Proyecto, documento, revisión y requisito deberán coincidir conforme a [V7](../../migrations-proposed/V7__sources_pools_and_snapshots_draft.sql). Las referencias de contenido son URN candidatas por SHA-256, no blobs o revisiones ya persistidos en D2.

## Contrato de importación candidato

1. Preparar manifiesto canónico cerrado con proyecto/identidades, capturas, grado de procedencia, contexto, texto derivado, requisitos, vínculos y mapping. El SHA-256 del manifiesto completo es el pin de revisión; variar contexto, destino, texto o política invalida la aprobación anterior.
2. Verificar catálogo, ownership y ausencia de IDs/claves/URIs; no adoptar, mover entre proyectos o sobrescribir un registro existente por coincidencia. El modo inicial es create-only. Una propuesta de proyecto nuevo no demuestra ausencia real.
3. Revisar el manifiesto y el estado esperado. Aplicar proyecto aprobado, documentos/revisiones, seis requisitos, siete vínculos, recibo e intenciones durables de proyección en una única transacción local. Ninguna llamada Plane ocurre dentro de esa transacción.
4. Clave de comando: `(project_id, proposal_id)`; hash del payload almacenado por separado. Mismo comando y hash devuelve el recibo original; hash distinto produce conflicto. Commit incierto exige consultar el recibo autoritativo antes de repetir. La intención de proyección debe quedar durable junto al efecto local.
5. Despachar sólo después, con aprobación y precondiciones remotas vigentes. UNKNOWN requiere conciliación por correlación acreditada, no retry ciego ni asumir que cero resultados eventuales significa ausencia. GET+PATCH no sustituye CAS; edición remota abre conflicto.

Es una especificación candidata, no un endpoint, esquema de recibos/outbox o handler implementado. El [adaptador actual](../../source_ingest/postgres.py) y V33 no se reutilizan como importador de requisitos. No se añade ni ejecuta SQL, se inventa una aprobación o se presenta esta preparación como aplicación D2.

## Mapping Plane fijado para revisión

Se refrescaron por GET el proyecto y estados: ambos 200, UUID configurado coincidente, cinco estados y un único backlog observado. Cada UUID de requisito se propone como identidad de un **espejo descriptivo** en WORK_ITEM; eso no crea una entidad TASK en D2 ni presume un tipo personalizado Requirement en Plane.

Campos candidatos: `name` con prefijo `[REQ]` y título revisado, `description_html` escapado con procedencia/identidad/correlación, `state` con UUID del backlog observado, `external_source` del planner y `external_id` del requisito. La [documentación oficial de Plane](https://developers.plane.so/api-reference/issue/add-issue) describe esos campos; no demuestra que la versión desplegada admita la correlación nativa ni que imponga unicidad. La verificación GET tampoco prueba capacidades de escritura.

La correlación adicional incluye proveedor, instancia/workspace/proyecto explícitos, tipo y UUID interno; no cambia si sólo cambia el texto. No se crean labels, assignees, prioridades, parent o tipos. Antes de crear debe verificarse también el comportamiento de defaults del servidor. No hay truncamiento silencioso de títulos. La correlación por convención no basta para deduplicación: se mantiene A58 y `read_only=true`, con `write_permitted=false` y `http_request=null` en los borradores.

## Validación y pendientes reales

`python3 -m unittest testing.D5.test_import_contract testing.D5.test_source_profile_review testing.D5.test_integration_handoff testing.D5.test_litellm_validation testing.D5.test_project_samples -v`: **41 pruebas offline pasan**, incluidas 9 nuevas de atributo/identidad/mapping. Se verifican además los tres hashes de captura, ledger/keys/UUIDs sin colisiones, siete vínculos, seis borradores y sello del manifiesto privado. No se hacen nuevas llamadas al modelo.

Siguen pendientes adopción de perfiles/grados de captura, aceptación del proyecto y política D2, comprobación del catálogo, implementación/revisión del contrato, aprobación del manifiesto y garantías remotas de condición/correlación. El contexto del atributo deja de ser un dato ausente; la identidad y el mapping dejan de ser casillas vacías y quedan como propuesta concreta. Eso no habilita I122/PJC115-R2 ni cierra D5. No se cambian cuotas, reservas, YAML o configuración ni se escriben D2/Plane.

La publicación excluye atributos/textos reales, ledger, UUIDs privados, fuentes, destinos, claves y manifiesto completo. Retirar informe/JSON I389 y helpers/pruebas de contrato revierte esta unidad local sin alterar I387/I388; no hay efectos D2/Plane que deshacer. Los artefactos privados se conservan para revisar la propuesta concreta, sin abrir otra cadena documental de adquisición.
