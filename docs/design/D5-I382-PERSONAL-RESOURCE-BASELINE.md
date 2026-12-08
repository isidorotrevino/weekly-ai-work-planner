# I382 — Recursos reales para el proyecto personal

**Contexto e inventario de acceso recibidos del usuario.** El objetivo actual es aprovechar eficientemente las suscripciones existentes y los modelos disponibles, con calidad suficiente y sin gasto adicional automático. Este registro permite concretar G04; no declara integración validada, capacidad disponible, admisión de PJC115-R2 o cierre de D5.

English: user-reported personal resource baseline. Subscription access, interfaces and unknown capacity are recorded separately. No provider session, API call, quota change or operational admission is performed.

Fecha: 2026-12-08, Europe/Madrid. Procedencia: aclaraciones del usuario en esta tarea; no se publica una transcripción ni información de cuentas, hosts o credenciales.

## Inventario actual

| Recurso comunicado | Acceso comunicado | Tratamiento inicial | Pendiente de comprobar |
|---|---|---|---|
| Claude Max | Claude Desktop | Trabajo asistido por el usuario | Modalidad exacta de Max, equipo, cuenta, límites observados y acceso CLI efectivo |
| Otra suscripción Claude Pro | Claude Desktop | Trabajo asistido por el usuario | Equipo, cuenta, límites observados y acceso CLI efectivo |
| Codex con suscripción | IDE | Trabajo en el IDE | IDE/extensión, modalidad y límites observados; CLI no comunicado |
| Gemma4 — `gemma4:31b` | LiteLLM en servidor externo; Open WebUI o API | Backend gratuito según el usuario; candidato API | Versión/backend efectivos, capacidades, coste verificado y límites observados |
| Muse Glimmer — `muse-glimmer:30b-q4_K_M` | LiteLLM en servidor externo; Open WebUI o API | Backend gratuito según el usuario; candidato API | Versión/backend efectivos, capacidades, coste verificado y límites observados |

Los alias exactos y la gratuidad de sus backends han sido comunicados por el usuario. No se deducen calidad, tool calling, tamaño efectivo, contexto, capacidad ilimitada o coste efectivo verificado de esos nombres. El servidor externo no se supone local ni administrado por el usuario. Acceso comunicado no equivale a conectividad o autenticación verificadas.

El [inventario estructurado](../validation/D5-I382-personal-resource-inventory.json) es descriptivo y no lo consume el scheduler ni activa recursos. No asigna UUIDs de cuentas físicas, saldos, reservas, ventanas o cuotas. Sustituye la necesidad de volver a pedir el contexto inicial de proyecto; las afirmaciones históricas de desconocimiento se conservan como historia, sin convertir este dato en prueba retroactiva de autoridad, plataforma o aceptación.

## Opciones de integración verificadas documentalmente

Claude Pro y Max incluyen acceso a Claude Code; Claude y Claude Code comparten límites de uso. La documentación advierte que una API key puede seleccionar facturación API. Es una opción de integración futura, no una instalación o sesión comprobada en tus equipos. [Documentación oficial de Anthropic](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan), consultada el 2026-12-08.

Codex distingue acceso por suscripción mediante ChatGPT y acceso por API key con facturación API. Aquí se registra IDE con suscripción, sin deducir saldo API o ejecución desatendida disponible. [Autenticación oficial de Codex](https://learn.chatgpt.com/docs/auth), consultada el 2026-12-08.

LiteLLM ofrece routing, cooldowns, fallbacks y reintentos. Esa disponibilidad no demuestra la configuración de tu servidor: un adaptador deberá conocer la política efectiva para evitar solicitudes o costes duplicados. No se configura ni se prueba el servidor. [Routing oficial de LiteLLM](https://docs.litellm.ai/docs/routing), consultado el 2026-12-08.

## Criterio práctico propuesto

La siguiente selección concreta el objetivo de eficiencia; es una propuesta para el adaptador y no cambia las políticas aprobadas D1–D3:

1. Filtrar por capacidad necesaria, contexto, calidad observada, disponibilidad, permisos, autonomía y límites vigentes. Mantener bloqueada la asignación automática si falta capacidad exigible; una cuota desconocida no es ilimitada.
2. Entre rutas elegibles, minimizar gasto incremental y retrabajo esperado, considerando latencia y esfuerzo de revisión. No dar por mejor ni peor un modelo por ser gratuito, de suscripción o remoto: faltan observaciones comparables de tus tareas.
3. Reservar las tareas complejas y revisiones que lo requieran para recursos que demuestren calidad suficiente. Probar primero la aptitud de los modelos vía LiteLLM para tareas acotadas cuando haya autorización de validación; no asumir su equivalencia.
4. Conservar cuentas y dimensiones separadas. Desktop y un eventual Claude Code de la misma suscripción no crean dos bolsas de capacidad. La identidad y posible solapamiento entre cuentas siguen pendientes; no sumar ni fusionar saldos por nombre del proveedor.
5. Si se agota una ruta, diferir el trabajo o reevaluar otra ruta ya autorizada y elegible. No activar fallback de pago, reintentos ilimitados o compra de créditos. Conservar intentos y resultados inciertos para conciliación antes de repetir.

Mantener sesiones breves y contextos por tarea con fuentes seleccionadas, objetivo y criterio de aceptación. No enviar el histórico completo de auditorías a cada modelo ni repetir una revisión sin cambios o incertidumbre nuevos. Toda configuración real de fallback, retry y facturación se verificará antes de usarla; no se modifica ahora.

## Siguiente trabajo material

El primer adaptador de servidor candidato es el acceso API existente a LiteLLM. Necesita un contrato por alias: identidad/versionado, capacidades requeridas, modalidad de coste, límites/ventanas observados, política de retry/fallback, formato de resultado y comportamiento ante timeout o uso desconocido. Endpoint y secretos se configurarían fuera de Git y del contexto del modelo. No se requieren credenciales en el chat.

Primer experimento propuesto y aún no ejecutado: una petición secuencial por alias, con el mensaje sintético `Return exactly D5_GATEWAY_OK.`, `max_tokens=16` y `stream=false`. Los dos cuerpos concretos constan en `proposed_first_probe.requests` del inventario. El límite de salida es sólo un parámetro de la petición propuesta, no una cuota cambiada o una cota verificada del servidor.

Antes de ejecutarlo hace falta levantar expresamente la restricción vigente de no ejecutar producto/componentes para esas peticiones, disponer de configuración privada fuera de Git/chat y revisar el retry/fallback/facturación efectivos del proxy. Se confirma la compatibilidad del endpoint y campos; no se presume la configuración de LiteLLM. Sin retry cliente o fallback autónomo. Timeout/respuesta perdida conserva outcome/uso desconocidos, sin repetir o asumir no consumo. Un smoke así sólo comprobaría ruta y forma de respuesta/uso; no calidad general, cuota, garantías de plataforma o admisión de D5.

Claude Desktop y Codex IDE permanecen como accesos asistidos comunicados. Una ruta CLI se añadirá sólo tras verificar su disponibilidad y modo de autenticación; no se automatizan interfaces gráficas ni se reutilizan sesiones o credenciales por inferencia.

Para avanzar hacia D5 global siguen visibles [G01–G07](D5-I21-SCOPE-AUDIT.md): contrato Gentle-AI/routing, ingesta Drive, sincronización Plane, adaptadores/cuotas, extracción/grooming, perímetro integrado y evidencia real. El hito local ya aceptado no necesita volver a aceptarse. Este registro no modifica D1 ni redefine un hito parcial como cierre global.

La ruta experimental I122/PJC115-R2 conserva su no admisión y sus garantías pendientes. El inventario personal no aporta pruebas de heap/CPU/900 segundos, plataforma, atomicidad, autoridad de firma o aceptación independiente. No se reinicia IPD01 ni se crea otro ciclo de adquisición documental.

## Validación y publicación

Sólo lectura de fuentes, documentación pública oficial y validación documental de este registro. Sin ejecutar producto/componentes, iniciar sesión en proveedores, consultar cuentas o servidor, consumir cuotas, cambiar configuración, reservas o certificados. Harness runtime: **N/A**. JSON y enlaces locales comprobados; publicación conserva los 37 avisos históricos sin patrones configurados nuevos propios, no es PASS global ni escáner exhaustivo.

Una unidad documental, sin PR solicitado, en la cadena `main` autorizada. Rollback: retirar este documento y `docs/validation/D5-I382-personal-resource-inventory.json`. El commit publica el inventario; no activa un recurso ni admite ejecución.
