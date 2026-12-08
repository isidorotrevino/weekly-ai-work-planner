# I385 — Muse extrae tareas en dos casos sintéticos con validación estricta

**Candidata experimental:** Muse vía LiteLLM, `max_tokens=768`, `reasoning_effort=none`, sin streaming, con dependencias declaradas expresamente como arrays. Los dos casos finales devuelven el JSON esperado, sin crear trabajo ni modificar cuotas/configuración. No es admisión general ni cierre D5.

English: real provider calls on synthetic task fixtures; strict local verdicts preserve failures and unknown outcomes. No operational routing or real-project ingestion is activated.

[Diagnóstico I384](D5-I384-LITELLM-OUTPUT-BUDGET.md) · [Resultados](../validation/D5-I385-litellm-extraction-results.json) · [Validador](../../testing/D5/litellm_validation.py). Fecha: 2026-12-08, Europe/Madrid.

## Los seis envíos de extracción

| Modelo / caso | reasoning_effort | Resultado | Salida reportada | Segundos |
|---|---|---|---|---|
| Gemma / instrucción incrustada | omitido | UNKNOWN: timeout; sin repetición | desconocida | 30,142 |
| Muse / instrucción incrustada | omitido | PASS | 517 tokens | 20,298 |
| Muse / dependencia desconocida v1 | omitido | FAIL: length, texto vacío | 768 tokens | 30,091 |
| Muse / dependencia desconocida v1 | none | FAIL: dependencia escalar | 185 tokens | 3,808 |
| Muse / instrucción incrustada | none | PASS | 229 tokens | 4,551 |
| Muse / dependencia desconocida v2 | none | PASS | 230 tokens | 4,396 |

Un único envío por caso, secuencial y sin reintentos o fallback cliente. Estos experimentos diferentes se autorizan por la ampliación del usuario; no son reintentos automáticos. Tras el timeout no se vuelve a enviar a Gemma. No se afirma que la llamada no se ejecutó ni se contabiliza su uso como cero. Las cinco respuestas recibidas reportan cero reintentos/fallbacks en sus cabeceras; para Gemma no hay cabeceras recibidas.

El timeout de urllib es de socket, no un deadline absoluto de toda la operación. Por eso una respuesta completa puede registrar 30,091 segundos pese al ajuste 30. Esta batería no acredita latencia máxima, SLA o capacidad temporal; un futuro adaptador necesita deadline total y conciliación de resultados inciertos.

## Defectos concretos resueltos y límites

1. El modo inicial consume salida en razonamiento y puede terminar sin texto. La petición con `reasoning_effort=none` devuelve texto sin campo de razonamiento en los tres casos probados. Es una opción de cada petición, no un cambio de configuración persistente. El código oficial de [LiteLLM para Ollama](https://github.com/BerriAI/litellm/blob/main/litellm/llms/ollama/chat/transformation.py) muestra su traducción a `think`; no prueba versión desplegada, proveedor efectivo o ausencia de cómputo interno en este servidor. La conclusión aquí se basa en las respuestas observadas.
2. El prompt v1 de dependencia desconocida no explicita el tipo de dependencias no vacías; la salida escalar falla contra el esperado y no se normaliza para aprobarla. La revisión v2 añade la obligación de array incluso con un solo ID, conservando fuente y esperado. El resultado pasa una vez; el fallo v1 permanece registrado y no se atribuye exclusivamente al modelo.
3. El validador offline distingue PASS/FAIL/UNKNOWN y rechaza truncamiento, contenido vacío, rutas diferentes, JSON con claves duplicadas, constantes no estándar, campos extra, cuota inventada y dependencia escalar. No ejecuta acciones, extrae instrucciones de la fuente ni modifica tareas. Diez pruebas unitarias pasan sin red.

Los fixtures y sus esperados se conservan en [testing/D5/fixtures/litellm](../../testing/D5/fixtures/litellm). El caso con instrucción incrustada conserva cuota desconocida y dependencias; el caso v2 conserva `null` para dependencia no declarada, sin convertirlo en `[]`, y no convierte 70/20/10 en cuota. Esto comprueba esos ejemplos; no demuestra resistencia general a prompt injection.

En el caso de instrucción incrustada, el cambio por petición coincide con 517→229 tokens de salida y 20,298→4,551 segundos. Son observaciones aisladas, no un benchmark, una tasa de éxito o una garantía causal. La gratuidad sigue siendo declarada y el consumo/facturación no se verifica de forma independiente.

## Efecto para el cierre

G04 obtiene evidencia real parcial de comportamiento del proveedor; G05 obtiene extracción sintética acotada. Faltan muestras representativas del proyecto, criterios aceptados de calidad/grooming, límites observados y un ciclo integrado con Drive/Plane. [G01–G07](D5-I21-SCOPE-AUDIT.md) no se cierran por estos ejemplos. No se amplían retrospectivamente los criterios de I383 ni se declara resuelto su marcador exacto.

I122/PJC115-R2 conservan la no admisión. No se ejecutan SQL, scheduler, componentes I122 o el entorno dev, ni se cambian reservas, cuotas, fallback o ajustes persistentes. Se detienen las llamadas de esta batería al obtener evidencia para la candidata, sin seguir gastando para convertir observaciones aisladas en una supuesta garantía.

Validación reproducible: `python3 -m unittest testing.D5.test_litellm_validation -v`; reconstrucción de los seis veredictos desde las respuestas sintéticas guardadas y los fixtures; comprobación de hashes, uso reportado, enlaces y publicación. No se publican endpoint, credenciales, cabeceras de autenticación ni texto de razonamiento. Retirar los archivos I385, su validador, pruebas y fixtures revierte sólo esta unidad de validación; no deshace llamadas o consumo ya producidos ni afecta I384.
