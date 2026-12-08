# I386 — Muestras del repositorio validadas; destinos Drive/Plane pendientes

Se probaron dos fragmentos públicos del proyecto con Muse vía LiteLLM. La tabla sin cabecera falla; restaurar su contexto permite copiar las tres obligaciones exactas. La guía narrativa devuelve cero elementos, sin convertir comandos en tareas. **El ciclo real Drive→extracción→Plane todavía no se ha ejecutado**: faltan fuentes inequívocas y destino de pruebas.

English: real provider validation on pinned public repository excerpts, with metadata-only Drive discovery. No Drive capture, Plane effect, quota/configuration change or operational admission is claimed.

Fecha: 2026-12-08, Europe/Madrid. [Antecedente I385](D5-I385-LITELLM-TASK-EXTRACTION.md) · [Resultados](../validation/D5-I386-project-sample-results.json) · [Muestras y esperados](../../testing/D5/fixtures/project_samples).

## Resultado de las tres peticiones

| Muestra | Resultado | Segundos | Tokens prompt/salida/total reportados |
|---|---|---|---|
| Tres filas G01–G03 sin cabecera | FAIL: copia la columna de efecto, no la obligación | 8,069 | 633 / 475 / 1108 |
| README, guía narrativa y comandos | PASS: items vacío, quota_tokens null | 2,828 | 667 / 129 / 796 |
| G01–G03 con cabecera y columna 2 explícita | PASS: obligaciones exactas, dependencias null | 7,435 | 678 / 435 / 1113 |

Un único envío por caso, secuencial, `max_tokens=768`, `reasoning_effort=none` y sin streaming ni retry/fallback cliente. Las tres respuestas fueron HTTP 200, finalizaron con stop y reportaron cero reintentos y fallbacks. Se mantienen los límites de transporte y las limitaciones de política/consumo descritos en I385; no se verifican capacidad o facturación independiente.

El defecto de preparación fue omitir la cabecera de una tabla con varias columnas semánticas. La revisión conserva la fuente y el esperado e incluye la cabecera real y el nombre/posición de la columna. El fallo original no se borra ni se atribuye exclusivamente al modelo. Cada muestra conserva hash del archivo, fragmento, prompt y esperado independiente.

Los elementos G01–G03 son brechas GAP, no tareas aprobadas para Plane. El modelo sólo aporta una observación diagnóstica comparada con el esperado; no sustituye la extracción determinista ni la revisión aprobadas en [A54/A58](D5-I23-GLOBAL-INTEGRATION-DESIGN.md). No se ejecutan los comandos que aparecen como datos en el README. Estas muestras pertenecen al repositorio, pero su representatividad respecto al corpus Drive sigue sin aceptación.

## Descubrimiento y continuación concreta

Se hicieron cuatro búsquedas acotadas de metadatos en el conector Drive. No se identificó un archivo inequívoco de este proyecto; no se afirma ausencia global ni búsqueda exhaustiva. No se leyeron documentos de otros ámbitos ni se enviaron a LiteLLM. La lectura incremental, paginación, cursores y captura/revisión Drive siguen sin verificar.

No hay conector Plane disponible ni `.plane.toml` en el repositorio o sus directorios padre. La habilidad Plane tiene herramienta de escritura, pero no un destino configurado para este proyecto. No se supone otra instancia, workspace o proyecto ni se hacen peticiones Plane. El usuario pidió añadir los campos pendientes al YAML privado para completarlos; se añadió `project_integration` con comentarios, sin alterar sus secciones existentes ni publicar el archivo.

Los datos pendientes son enlaces de fuentes/carpeta Drive, permiso para enviar el texto seleccionado a LiteLLM, base de Plane, workspace, UUID del proyecto de pruebas y referencia privada de autenticación/configuración existente. La sección empieza en sólo lectura. Completarla no acredita condición atómica, correlación, aceptación de contenidos o permiso operativo general.

Una vez identificados: capturar la fuente autorizada con procedencia y límites, validar extracción contra muestra revisable y comprobar destino/capacidades Plane por lectura. Conforme a A58, las escrituras permanecen bloqueadas hasta acreditar condiciones atómicas/correlación y revisar el payload concreto. No se simula una entrega externa exitosa ni se crea un binding inventado para cerrar el paso.

G01/G04/G05 reciben evidencia parcial de fidelidad de extracción, sin cierre. G02/G03/G06/G07, E01–E05, I122/PJC115-R2 y D5 conservan sus pendientes y la no admisión. No se ejecutan producto, SQL, scheduler o componentes I122 ni se cambian cuotas, reservas o configuración de servicios.

Validación: `python3 -m unittest testing.D5.test_project_samples testing.D5.test_litellm_validation -v`; reconstrucción de hashes, fragmentos, esperados y veredictos registrados, comprobación de enlaces y control de publicación. Los resultados incluyen sólo contenidos públicos ya presentes en este repositorio: sin URLs/IDs de Drive ajeno, endpoints privados, credenciales o YAML privado. La unidad de rollback abarca informe/JSON I386, fixtures project_samples y sus pruebas; retirarla no deshace solicitudes ya realizadas ni la ampliación privada pedida por el usuario.
