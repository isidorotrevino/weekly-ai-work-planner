# I383 — LiteLLM responde; la salida útil sigue pendiente

Las dos peticiones sintéticas autorizadas alcanzaron los alias solicitados y devolvieron HTTP 200. Ambas terminaron por límite de salida con contenido visible vacío: **la comprobación `D5_GATEWAY_OK.` falla en las dos**. No se repiten ni se declaran aptas para trabajo automático.

Fecha: 2026-12-08, Europe/Madrid. Continuación del [inventario I382](D5-I382-PERSONAL-RESOURCE-BASELINE.md). [Resultados estructurados](../validation/D5-I383-litellm-smoke-results.json).

## Resultado real

| Alias solicitado | HTTP | Segundos | Tokens prompt/salida/total reportados | Contenido visible | Finalización |
|---|---|---|---|---|---|
| `gemma4:31b` | 200 | 3,089 | 290 / 16 / 306 | vacío | `length` |
| `muse-glimmer:30b-q4_K_M` | 200 | 2,724 | 289 / 16 / 305 | vacío | `length` |

Se envió exactamente una petición cliente por alias, secuencialmente, con `Return exactly D5_GATEWAY_OK.`, `max_tokens=16` y `stream=false`. Se verificó TLS, no se siguieron redirecciones ni se aplicaron reintentos o fallback cliente. Timeout cliente: 30 segundos; lectura de respuesta: hasta 65.536 bytes. Las dos respuestas se recibieron dentro de esos límites.

El uso de tokens procede de las respuestas; no es una medición independiente de consumo o facturación. No se interpreta el contenido vacío como éxito, ni se afirma que la causa sea razonamiento interno, configuración de plantilla o un defecto del modelo: la causa no está establecida. Tampoco se verificaron calidad general, contexto, herramientas, concurrencia o cuotas disponibles.

## Política y procedencia

La captura aportada por el usuario muestra ajustes globales: `num_retries=2`, timeout 180 segundos, allowed fails 3, cooldown 5 segundos, retry after 0, model group alias vacío y weighted failover desactivado. El usuario confirma que son globales y que no hay fallbacks. La gratuidad de los dos backends es una declaración previa del usuario, no una verificación contable.

`GET /config/list` y `GET /key/info` devuelven 403 con la credencial disponible: no hay verificación administrativa independiente de toda la política ni de excepciones por clave/equipo. `GET /model/info` devuelve 200 y anuncia los dos alias. No se infiere que un 403 pruebe ausencia de excepciones.

Para **estas dos llamadas**, las cabeceras `X-Litellm-Attempted-Retries` y `X-Litellm-Attempted-Fallbacks` reportan 0. Es evidencia observada para las llamadas, sin convertirla en garantía global de la configuración. El YAML privado todavía declaraba 10 reintentos: se conserva esa discrepancia histórica y se usa la captura y aclaración posterior como declaración global vigente. No se cambia el YAML, el servidor, sus cuotas o reservas.

## Efecto para D5

[G04](D5-I21-SCOPE-AUDIT.md) obtiene evidencia real parcial de conectividad, autenticación, selección de alias, formato de respuesta y uso reportado. La prueba de texto útil falla. No se declara cerrado G04, los demás gates globales, E01–E05, D5 o la admisión de I122/PJC115-R2. El hito local sintético conserva su aceptación anterior.

El siguiente experimento concreto candidato mantiene los dos cuerpos y aumenta únicamente `max_tokens` a 128, con un envío por alias y sin reintentos cliente. Está descrito en el JSON como **no autorizado y no ejecutado**. Sirve para comprobar si un mayor presupuesto de salida permite texto visible; no promete resolver la causa. Requiere autorización para dos peticiones adicionales, sin alterar cuotas o configuración. No se inicia otro ciclo documental de adquisición.

## Validación y límites de publicación

Se comprobaron los dos resultados, hashes de respuesta, cuerpos exactos, conteos, uso, finalización por límite, cabeceras reportadas y enlaces locales. No se importó ni ejecutó producto, SQL, componentes I122 o auditores históricos; la excepción de ejecución se limitó a las dos peticiones API y las consultas de lectura autorizadas. Los datos publicados excluyen endpoint, claves, cabeceras de autenticación, identidad de cuentas, configuración privada y cuerpos de error.

Una unidad documental: este informe y su JSON. Retirarlos revierte únicamente el registro local; no deshace solicitudes ya realizadas ni su posible consumo. I382 se conserva como registro histórico previo a la ejecución.
