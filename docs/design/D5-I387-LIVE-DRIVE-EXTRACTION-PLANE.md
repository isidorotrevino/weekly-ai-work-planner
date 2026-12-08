# I387 — Drive y extracción reales; Plane verificado en sólo lectura

**Primer tramo real observado:** las dos fuentes Drive seleccionadas por el usuario producen la extracción esperada de tres requisitos por muestra. Plane responde al proyecto configurado y su catálogo de estados. Se prepara un paquete privado de seis entradas, separadas por fuente, sin escribir en D2 o Plane ni declarar admisión o cierre D5.

English: real Drive reads, bounded provider extraction and read-only Plane target verification. Private source contents and remote bindings are excluded from publication. No external delivery, quota/configuration change or operational admission is claimed.

Fecha: 2026-12-08, Europe/Madrid. [Antecedente I386](D5-I386-PROJECT-SAMPLES-INTEGRATION.md) · [Resultados saneados](../validation/D5-I387-live-read-only-results.json) · [Preparación de revisión](../../testing/D5/integration_handoff.py).

## Lo observado

| Tramo | Evidencia actual | Límite |
|---|---|---|
| Drive | Dos listados de metadatos de la carpeta y lectura de los dos archivos seleccionados | Sin feed incremental, cursores o revisión inmutable acreditada |
| Fuente A | 16.005 bytes observados, AsciiDoc servido como octet-stream | No se resuelven includes ni atributos; perfil experimental |
| Fuente B | Tabla seleccionada del HTML devuelto como texto por el conector | No se poseen/verifican los bytes originales completos; sin ejecutar HTML |
| Extracción A | HTTP 200; 3 requisitos exactos; 6,904 s; uso reportado 483/397/880 | Comparación con esperado independiente de esa muestra |
| Extracción B | HTTP 200; 3 requisitos exactos; 6,106 s; uso reportado 895/320/1215 | Texto de celdas con entidades decodificadas y blancos normalizados |
| Plane | GET proyecto y estados: 200; UUID coincide; 5 estados; sin más páginas reportadas | Compatibilidad observada de rutas v1, no release verificada ni capacidad de escritura |
| Revisión | 6 entradas, 3 por fuente; IDs cualificados por fuente | No son seis requisitos distintos acreditados ni tareas aprobadas |

Se usó la autorización `allow_selected_text_to_litellm=true` para enviar únicamente las tablas seleccionadas. Dos peticiones a Muse, `max_tokens=768`, `reasoning_effort=none`, sin streaming, secuenciales y un intento cliente por muestra. TLS verificado, sin redirecciones/reintentos/fallback cliente; timeout de socket 30 segundos y lectura máxima 65.536 bytes. Las dos respuestas finalizaron con stop y reportaron cero reintentos y fallbacks. La gratuidad y política global conservan la procedencia y límites de I383–I385, sin verificación contable o administrativa independiente.

Los esperados se derivaron directamente de los IDs y columnas explícitos antes de consultar el modelo. Se conservan las referencias de atributo literales en AsciiDoc; el HTML usa la regla declarada de texto visible de celda. No se ejecutan scripts, includes, macros, URLs ni instrucciones de las fuentes. Se mantienen `null` para dependencias y cuota desconocidas. El modelo es una comprobación diagnóstica, no autoridad de contenido o permisos.

Los metadatos MIME y modified_time coinciden antes/después. Eso no prueba captura atómica ni revisión inmutable: fuente A conserva hash de bytes observados; B conserva sólo la observación de texto y tabla. No se inventan bytes originales de HTML, exportación fijada a revisión o equivalencia de archivos. Las dos fuentes contienen IDs compartidos; el paquete mantiene namespaces separados y no deduplica por ID, título o similitud.

## Frontera Plane y revisión pendiente

El YAML establece `read_only=true`; se conserva sin cambios. Las consultas GET usan la API key privada indicada y no publican endpoint, workspace, UUID, nombre del proyecto o estados privados. La respuesta del proyecto coincide con el UUID configurado; los grupos de estados observados incluyen backlog. No se crean, actualizan, relacionan o comentan elementos y no se cambia configuración. La documentación oficial de [consulta de proyecto](https://developers.plane.so/api-reference/project/get-project-detail) y [estados](https://developers.plane.so/api-reference/state/list-states) fundamenta las rutas consultadas; no acredita CAS o unicidad remota.

El paquete privado conserva cada requisito, su fuente/pin, los resultados y el destino verificado. El helper carece de transporte y fija `external_write_permitted=false` y `D2_write_permitted=false`, incluso con extracción PASS y destino accesible. Rechaza resultados inciertos/truncados, IDs repetidos dentro de una fuente, pins ausentes y dependencias/cuotas inferidas. No asigna identidad persistente de tarea a los namespaces de esta captura.

AsciiDoc y HTML no pertenecen a los perfiles de ingesta aprobados por A57. Se validan como muestras experimentales expresamente seleccionadas, sin extender esos perfiles, sustituir A54 o aplicar D2. Faltan revisión de formatos y contenido, mapping/aprobación D2 y alcance/capacidades de escritura Plane según [A58](D5-I23-GLOBAL-INTEGRATION-DESIGN.md). Cambiar read_only por sí solo no resolvería estos requisitos. No se crea una nueva cadena de planes o solicitudes de autoridad.

## Efecto para D5 y validación

G02 obtiene primera observación de fuentes reales seleccionadas, G04/G05 evidencia real acotada de extracción y G03 verificación de destino por lectura. No se completan ingesta incremental, sincronización/conflictos/conciliación externa, grooming integrado o [G01–G07](D5-I21-SCOPE-AUDIT.md). E01–E05, I122/PJC115-R2 y D5 mantienen sus pendientes y la no admisión. No se ejecutan SQL, scheduler, entorno dev o componentes I122 ni se cambian cuotas/reservas/configuración.

`python3 -m unittest testing.D5.test_integration_handoff testing.D5.test_litellm_validation testing.D5.test_project_samples -v`: **23 pruebas offline pasan**, incluidas 8 nuevas de la frontera de revisión. Se reconstruyen además los dos PASS y seis entradas desde los artefactos privados. La publicación incluye sólo código genérico, fixtures sintéticos de las pruebas y resumen saneado; las fuentes, textos, esperados reales, URLs/IDs, credenciales y paquete completo quedan fuera de Git.

Rollback documental/local: retirar informe/JSON I387 y helper/pruebas de revisión no afecta I383–I386 ni revierte lecturas, solicitudes o posible consumo ya producido. No hay efectos Plane/D2 que deshacer. El siguiente paso material es revisar las seis entradas privadas y los perfiles experimentales, manteniendo sólo lectura hasta resolver las precondiciones indicadas.
