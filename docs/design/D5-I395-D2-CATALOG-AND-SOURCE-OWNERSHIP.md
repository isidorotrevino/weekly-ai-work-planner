# I395 — Catálogo real D2 pendiente de conexión identificada

**No admisión mantenida.** La comprobación local del candidato 03 es consistente: tres documentos, seis requisitos y siete vínculos conservan las identidades y el proyecto reservado. No se ha verificado el catálogo ni la propiedad de las fuentes en una base real: falta identificar su conexión. La ausencia de acceso no prueba ausencia de filas.

Fecha: 2026-12-08, Europe/Madrid. [Revisión I394](D5-I394-CANDIDATE-03-REVIEW.md) · [Resultado estructurado](../validation/D5-I395-d2-catalog-review.json) · [Consultas preparadas](../../testing/D5/catalog/candidate-03-readonly.sql).

## Comprobado y pendiente

| Ámbito | Resultado |
|---|---|
| Sello del candidato y ledger I389 | Coinciden; archivos originales preservados |
| Capturas de A, B y contexto | Los tres hashes coinciden con el candidato |
| Proyecto/documento/revisión | Los siete vínculos apuntan a las identidades reservadas del mismo proyecto |
| Unicidad dentro del candidato | Tres URI y tres file IDs distintos; seis claves de requisito distintas |
| Proyecto y claves en D2 | Pendientes de lectura de la base identificada |
| Propietario de cada fuente, incluidas variantes de URI | Pendiente; no se atribuye al proyecto reservado |
| Constraints y visibilidad del lector en D2 | Pendientes; las migraciones versionadas no acreditan despliegue |

Se revisaron las claves disponibles del YAML privado, los nombres de variables de conexión del entorno, los nombres de archivos privados relacionados con D2 y las capacidades de conectores. No apareció una conexión D2 identificada. No se imprimieron valores de credenciales, no se buscaron secretos indiscriminadamente y no se cambió el YAML. Se solicitó la ruta de configuración privada existente o el nombre de un servicio PostgreSQL ya configurado; no hace falta pegar credenciales.

El [catálogo histórico](../../testing/D2/catalog-evidence.json) pertenece a `d2_baseline` y `d2_proposed`. Su [test de auditoría](../../testing/D2/src/test/java/audit/SchemaAuditTest.java) configura migraciones para esas bases de prueba. Esto no vincula ninguna de ellas al proyecto de importación actual. Tampoco los servicios de desarrollo o los adaptadores de laboratorio identifican una base real autorizada. No se arrancan ni reinician para fabricar esa evidencia.

## Reglas concretas de propiedad

La [base V1](../../migrations/V1__core_domain.sql) impone `UNIQUE(source_type, source_uri)` global. Filtrar por el proyecto candidato antes de buscar una fuente podría ocultar que pertenece a otro proyecto. Se debe consultar globalmente por UUID, tipo/URI y posibles variantes de identidad Drive. Un propietario diferente bloquea CREATE_ONLY: no se transfiere, adopta ni duplica la fuente automáticamente. Un propietario coincidente tampoco aprueba reutilizar una fila bajo este contrato de creación.

La búsqueda preparada por file ID detecta variantes comunes de URL mediante coincidencia conservadora de subcadena. Es una pista de revisión, no una política exhaustiva de canonicalización: puede dar falsos positivos y no acredita todos los aliases o IDs codificados. No se presenta un resultado vacío como prueba de propiedad libre. La política de aliases y la visibilidad completa del lector deben resolverse antes de certificar ausencia.

[V7 propuesta](../../migrations-proposed/V7__sources_pools_and_snapshots_draft.sql) añade FKs compuestas que atan requisito, documento y revisión al mismo proyecto; añade también namespace y unicidad de bindings externos. V1 no impone todas esas garantías. Deben comprobarse las definiciones, validación y columnas reales; ni el nombre de una migración ni el catálogo histórico bastan. Una revisión con igual hash en otro documento tampoco es, por sí sola, conflicto: se inspecciona su identidad y propietario.

## Lectura preparada para el candidato exacto

Se dejó fuera de Git un JSON privado reducido con el digest del manifiesto, proyecto reservado, tres fuentes y seis claves/UUIDs. No contiene títulos ni textos de requisitos. Su informe privado registra los cotejos locales y cero consultas D2. Ambos archivos tienen modo 0600; no son configuración activa y no alteran el candidato.

El SQL público requiere las variables psql `d2_schema` e `inspection_json`, además de una conexión elegida explícitamente. No tiene destino o esquema por defecto. Se ejecutaría con `psql -X`, salida a un archivo privado y credenciales mediante el mecanismo privado de conexión existente, nunca incrustadas en la línea de comandos. No se ha ejecutado ni validado contra PostgreSQL en I395.

La lectura usa una sola transacción REPEATABLE READ READ ONLY, límites locales de sentencia/bloqueo y ROLLBACK. Registra base, usuario, instante y aislamiento; enumera objetos, columnas, constraints e índices, y busca colisiones de proyecto, fuentes, revisiones, requisitos y vínculos. No devuelve títulos. Las URI y los localizadores del resultado sí son privados. No incluye DDL, DML, llamadas remotas ni aplicación de migraciones.

Una tabla ausente, error SQL, timeout, privilegio insuficiente, vista o RLS exige detener el dictamen de ausencia y revisar la visibilidad; no se convierte en un cero. El fichero no produce un veredicto automático de admisión. La lectura tampoco bloquea futuros cambios: el handler futuro debe volver a comprobar el estado y las condiciones de creación dentro de su transacción de aplicación.

## Validación y siguiente paso

Se cotejaron sello, ledger, tres hashes, identidades, unicidad local y siete vínculos contra los archivos privados existentes. Se revisó estáticamente el SQL contra V1/V7; no se afirma compilación SQL ni roundtrip con D2. No se repiten las 31 pruebas de I394: los helpers y sus contratos no cambiaron. Las verificaciones de publicación comprueban JSON, enlaces, privacidad y whitespace; el scanner global conserva sus 37 hallazgos históricos, sin hallazgos en estos archivos nuevos.

Para completar la verificación real falta la referencia de conexión D2 y el esquema objetivo, con lectura completa del catálogo y de las tablas relevantes. No hace falta otra ronda de planes. Hasta entonces, `D2_catalog_checked=false`, propiedad real no verificada, importación/Plane sin aplicación e I122/PJC115-R2/D5 sin admisión. También siguen pendientes las demás precondiciones conservadas en I394; una lectura satisfactoria no las sustituye.

Rollback documental: retirar los dos informes I395 y el SQL preparado; no hay efectos de base de datos que revertir. No se cambian cuotas, configuración de servicios ni YAML. No se realizan llamadas a Drive, LiteLLM o Plane ni consultas/escrituras D2.
