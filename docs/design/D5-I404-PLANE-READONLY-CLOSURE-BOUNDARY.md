# I404 — Lecturas reales completadas; cierre global todavía bloqueado

**El YAML permite conectar correctamente. D5 global no tiene evidencia suficiente para cerrarse con el alcance y las restricciones actuales.** La instancia declara 1.4.2; proyecto y backlog coinciden, y los campos de lectura están presentes. No se han acreditado creación atómica, actualización condicionada o conciliación de efectos inciertos. Plane y las seis intenciones siguen fuera del alcance de envío autorizado.

Fecha: 2026-12-08, Europe/Madrid. [Resultados](../validation/D5-I404-plane-readonly-contract-results.json) · [Plan I403](D5-I403-PLANE-REMOTE-GUARANTEES-VERIFICATION.md) · [Estado global](D5-CLOSURE-STATUS.md).

## Qué se leyó y qué demuestra

| Lectura | Resultado observado | Límite |
|---|---|---|
| Información pública de instancia | 200; current_version=1.4.2 | Es una versión declarada, sin equivalencia demostrada con imagen, parches o esquema reales |
| Esquema v2 documentado | 404 | No se obtuvo OpenAPI por esa ruta; no se infiere inexistencia de cualquier mecanismo alternativo |
| Proyecto y estados v1 | 200; identidad configurada y backlog de I402 coincidentes | Demuestra estas lecturas, no permisos de escritura ni condiciones de concurrencia |
| Esquema de la ruta candidata v1 | 404 | No se cambia configuración para activarlo |
| Página de work items | 200; diez filas y continuación; siete campos solicitados exactos | Página parcial; ninguna de sus diez filas tiene ambas claves externas, sin control positivo para lookup por correlación |
| Detalle de una fila ya observada | 200; mismo ID y siete campos; sin ETag ni Last-Modified | Un timestamp observado no demuestra CAS; faltar esas cabeceras no prueba ausencia de otro mecanismo |

Se hicieron **8 intentos GET**: siete respuestas conservadas y una respuesta de detalle no conservada por un error local de formato. Se corrigió el colector y se repitió esa lectura una vez, explícitamente registrada. No hubo retries automáticos de HTTP ni escrituras. Se usaron TLS verificado, redirecciones desactivadas, una lectura acotada por respuesta y timeout de socket de 30 segundos, que no se presenta como deadline absoluto.

Las rutas de esquema se fundamentaron en la [documentación v2](https://developers.plane.so/api-reference/v2/introduction) y el [router oficial de v1.4.2](https://github.com/makeplane/plane/blob/5f7d92784c403f76284f0f16718f320221dc7fec/apps/api/plane/urls.py). Este último publica el esquema condicionalmente; el 404 no autoriza a activar esa opción. Las respuestas y contenidos existentes quedan sólo en archivos privados modo 0600, sin publicar nombres, HTML, IDs, endpoints ni credenciales.

## Contraste con código candidato, no con una imagen certificada

Se identificó el [release oficial v1.4.2](https://github.com/makeplane/plane/releases/tag/v1.4.2), commit `5f7d92784c403f76284f0f16718f320221dc7fec`. Su código sirve como candidato para investigar la versión declarada; no se afirma que la instancia ejecute exactamente esos bytes.

En los [métodos POST/PATCH revisados](https://github.com/makeplane/plane/blob/5f7d92784c403f76284f0f16718f320221dc7fec/apps/api/plane/api/views/issue.py#L449), el POST comprueba existencia antes de guardar. El PATCH examinado carga y actualiza sin una condición de versión visible en ese método. Esto no es una auditoría de todos los middlewares ni de la instancia privada.

El [modelo Issue](https://github.com/makeplane/plane/blob/5f7d92784c403f76284f0f16718f320221dc7fec/apps/api/plane/db/models/issue.py#L174) adquiere un bloqueo por proyecto durante la asignación de secuencia. No vuelve a comprobar allí la pareja externa; la Meta examinada no declara su unicidad. No se han inspeccionado las constraints reales ni todas las migraciones, que podrían cambiar la conclusión sobre el despliegue.

El interleaving que exige descartar RG03 es concreto: A comprueba ausencia, B comprueba ausencia, A toma el lock de secuencia y guarda, después B toma ese lock y guarda. Sin una protección adicional, la serialización de secuencia no evita dos creaciones de la misma correlación. Es un riesgo del camino candidato, no una carrera ejecutada ni un duplicado observado en la instancia.

El [serializer candidato](https://github.com/makeplane/plane/blob/5f7d92784c403f76284f0f16718f320221dc7fec/apps/api/plane/api/serializers/issue.py#L78) procesa y sanea HTML y valida pertenencia del estado al proyecto. El roundtrip de los payloads propios sigue pendiente; no se aplica una normalización local nueva ni se modifica el mapping aprobado para hacer coincidir una hipótesis.

## Disposición de RG01–RG05

| Caso | Dictamen actual |
|---|---|
| RG01 | Parcial: identidad/backlog y versión declarada; build y enforcement no vinculados |
| RG02 | Parcial: campos de lectura y serializer candidato; escritura/defaults/roundtrip propios sin comprobar |
| RG03 | No probado: riesgo check-then-save en el código candidato; falta mecanismo real acreditado |
| RG04 | No probado: sin condición visible en el método candidato; comportamiento real de versión obsoleta no probado |
| RG05 | Parcial: página y detalle leídos; paginación/visibilidad completas, lookup positivo y respuesta perdida no probados |

**Ninguno de los cinco casos obtiene PASS de garantía remota.** Los éxitos GET no elevan la evidencia a prueba de escritura. Tampoco una búsqueda vacía tras una respuesta perdida justificaría reenviar. Las filas existentes leídas no se adoptan ni se relacionan con los seis requisitos D2.

## Qué falta para poder cerrar

Para continuar el cierre global hace falta un mecanismo de integración compatible con las garantías exigidas y evidencia de su comportamiento real. El cierre de punta a punta incluye Plane; mientras el alcance prohíba sus escrituras, ese tramo no se puede validar. Los demás pendientes G01/G02/G04/G05/G06 del estado global tampoco desaparecen por estas lecturas.

El YAML no necesita nuevos campos para repetir lo ya observado. Información del despliegue, modificaciones del servidor o pruebas de mutación serían alcances diferentes; ninguno queda autorizado o inventado aquí. Si se eligiera un MVP con intervención manual o un cierre parcial, tendría que acordarse explícitamente y conservar las brechas globales visibles. No se reduce D5 unilateralmente ni se declara cerrado un hito parcial como si completara el alcance original.

Esta es una frontera técnica concreta. Se detiene la promoción por falta de evidencia, manteniendo la no admisión; no se abre otra cadena de formularios o aprobaciones de autoridad.

## Verificación y efectos

Se cotejaron los artefactos privados, siete respuestas guardadas, identidad/backlog, campos y límites de captura. Se conservaron extractos privados con commit, blob SHA y rangos de las fuentes candidatas. No se arrancaron servicios ni se ejecutaron suites del producto o carreras de mutación; se leyeron endpoints del servicio ya existente. No hay tests unitarios nuevos ni reejecución de campañas históricas por un informe de diagnóstico.

Cero POST/PATCH/PUT/DELETE, cero envíos de intenciones, cero bindings, cero cambios de cuotas/configuración y cero operaciones D2. Los archivos de configuración y los artefactos anteriores conservan sus bytes; el error de formato no cambió datos remotos. Se verifica privacidad/enlaces/JSON/whitespace; el scanner mantiene 37 hallazgos históricos, sin hallazgos nuevos en este alcance.

Rollback: retirar informe/resultado I404 y su enlace. No hay efecto de negocio remoto que compensar y no se elimina ni se reimporta el lote D2. D5, I122/PJC115-R2 y E01–E05 mantienen su no admisión.


## Aclaración posterior del alcance

Tras estas lecturas, el usuario permite pruebas con elementos ficticios manteniendo
bloqueadas las seis intenciones reales. Las pruebas nuevas se registrarán aparte;
no convierten retrospectivamente estos GET en pruebas de escritura ni autorizan
configuración, cuotas, envío de producto o admisión. La configuración general sigue
sólo lectura; la excepción queda limitada a fixtures de prueba separados.
