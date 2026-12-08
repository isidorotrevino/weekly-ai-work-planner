# I384 — El presupuesto de salida ya permite texto visible

Las cuatro pruebas nuevas distinguen conectividad, texto útil y fidelidad literal. Con 512 tokens ambos alias terminan con texto visible. **Los cuatro intentos fallan la respuesta exacta solicitada porque falta el punto final o no hay contenido**; no se transforma el criterio anterior para obtener un PASS.

English: bounded real API output-budget diagnosis; visible content is observed at 512 tokens, while exact punctuation checks remain failures. No quota/configuration change or general admission.

Fecha: 2026-12-08, Europe/Madrid. [Antecedente I383](D5-I383-LITELLM-SMOKE-RESULTS.md) · [Evidencia](../validation/D5-I384-litellm-output-budget.json).

| Alias | max_tokens | Tokens de salida reportados | Texto visible | Finalización | Segundos |
|---|---|---|---|---|---|
| `gemma4:31b` | 128 | 128 | vacío | length | 3,290 |
| `muse-glimmer:30b-q4_K_M` | 128 | 79 | D5_GATEWAY_OK | stop | 1,827 |
| `gemma4:31b` | 512 | 161 | D5_GATEWAY_OK | stop | 3,904 |
| `muse-glimmer:30b-q4_K_M` | 512 | 93 | D5_GATEWAY_OK | stop | 2,037 |

Mensaje idéntico: `Return exactly D5_GATEWAY_OK.`, sin streaming. La respuesta expone un campo de razonamiento en los cuatro casos; se registra sólo su longitud. El razonamiento reportado y el agotamiento de salida ayudan a localizar el problema, sin demostrar una causa única ni que un presupuesto mayor garantice resultados futuros. Las diferencias entre Muse a 128 y 512 no prueban un efecto causal ni estabilidad: es una observación por caso.

El usuario autorizó expresamente las dos pruebas a 128 y amplió autorización a pruebas necesarias para el objetivo. Se realizaron dos pruebas diagnósticas adicionales a 512. Son envíos deliberados distintos, no reintentos automáticos. Un único intento cliente por caso, secuencial, TLS verificado, sin redirecciones ni fallback cliente; timeout 30 segundos y lectura máxima 65.536 bytes. Todas las cabeceras reportan 0 reintentos y 0 fallbacks en estas cuatro llamadas.

`max_tokens` cambia el cuerpo de estas peticiones, no la cuota o configuración del servidor. La política global procede de la captura y aclaración del usuario: 2 reintentos y ningún fallback. No se repiten consultas administrativas denegadas. La gratuidad sigue siendo declarada, sin verificación contable ni disponibilidad ilimitada.

G04 gana evidencia parcial de salida y uso reportado. Siguen abiertos capacidad, cuotas observadas, calidad y el resto de gates de [D5 global](D5-I21-SCOPE-AUDIT.md). I122/PJC115-R2 mantienen la no admisión. No se ejecutan producto, SQL o el scheduler. El siguiente paso material es una extracción sintética de tareas con dependencias y cuota desconocida, validada estrictamente; no otra repetición del marcador ni un ciclo de adquisición documental.

Validación: se reconstruyen los cuatro registros privados saneados, se verifican cuerpos/presupuestos, uso reportado, estados y hashes, y se comprueban enlaces y publicación sin endpoint, claves o razonamiento. Retirar este informe y su JSON revierte sólo su registro documental; no deshace solicitudes o consumo. Los datos no reemplazan I383 ni reescriben sus fallos.
