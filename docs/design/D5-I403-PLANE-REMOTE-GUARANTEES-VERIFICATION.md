# I403 — Verificación remota preparada; cinco garantías aún sin verificar

**Preparados cinco casos verificables y vinculados al handoff I402, sin ejecutarlos.** Plane mantiene cero intentos permitidos, las seis intenciones continúan bloqueadas dentro del alcance autorizado y D5 sigue no admitido. No se crean fixtures ni solicitudes de transporte.

Fecha: 2026-12-08, Europe/Madrid. [Casos y plantilla de evidencia](../../testing/D5/PLANE-REMOTE-VERIFICATION-I403.json) · [Resultado de preparación](../validation/D5-I403-plane-remote-verification-preparation.json) · [Revisión I402](D5-I402-BLOCKED-PLANE-HANDOFF-REVIEW.md).

## Casos, evidencia y criterio de salida

| Caso | Verificación concreta | Qué permitiría sostener la garantía |
|---|---|---|
| RG01 — despliegue y destino | Vincular instancia/workspace/proyecto/backlog a release o build exacto, contrato desplegado y alcance autenticado | Evidencia coincidente del despliegue real; una ruta v1, OPTIONS o una página v2 no bastan |
| RG02 — campos/defaults/permisos | Cotejar los cinco campos aprobados, límites y estado; en un futuro fixture autorizado, leer todos los valores y defaults y probar rechazos | Contrato y comportamiento desplegados compatibles con el mapping exacto, sin traducciones silenciosas |
| RG03 — creación atómica | Repetir clave/payload, cambiar payload, enfrentar escritores independientes y perder la respuesta de creación | Mecanismo servidor comprobado y observaciones adversariales que preserven una sola identidad y rechacen conflictos |
| RG04 — actualización condicionada | Leer versión A, editar con otro actor y usar A; enfrentar dos actualizaciones; comprobar campos ajenos | El servidor compara la condición dentro de la escritura y rechaza la versión obsoleta sin sobrescribir |
| RG05 — lookup e incertidumbre | Filtrar por namespace y ambas claves; completar páginas/visibilidad; distinguir objeto exacto, duplicado, payload distinto y resultado incierto | Identidad/efecto confirmado o prueba terminal de no efecto; una búsqueda vacía tras timeout no basta |

Cada caso incluye escenarios, evidencias exigidas, condición de aceptación y motivo de parada en el JSON. Empieza por RG01 y por identificar el mecanismo de RG03 antes de planificar escrituras de prueba. Si el mecanismo falta o no está acreditado, registra UNPROVEN/UNSUPPORTED y detén esa vía; no hace falta gastar escrituras intentando convertir una suposición en garantía.

RG02 debe resolver la familia API antes de preparar cuerpos: el [contrato v1 de creación](https://developers.plane.so/api-reference/issue/add-issue) documenta `state`, mientras los contratos v2 usan `state_id`. El lote aprobado conserva sus campos. Cualquier adaptación debe quedar en un mapping nuevo revisado, con contenido y digest propios; este plan no adapta el lote ni su destino.

Distingue identidad del objeto (namespace y pareja external_source/external_id) de identidad de una solicitud cuando el mecanismo ofrezca replay idempotente. El conflicto de payload de RG03 se refiere a repetir una creación; una actualización posterior aprobada debe usar su propia condición RG04. No basta contar un objeto al final si antes se confirmaron dos creaciones o efectos duplicados.

## Dos detalles que cambian el diseño de las pruebas

La [documentación oficial de upsert v2](https://developers.plane.so/api-reference/v2/work-items/upsert-work-item) describe una carrera en la que dos llamadas simultáneas pueden crear dos objetos para la misma clave. **Ese upsert, por sí solo, no acredita creación atómica.** Serializar en un cliente no demuestra exclusión frente a escritores independientes ni resuelve automáticamente una respuesta perdida. Esta es una limitación del mecanismo documentado, no una afirmación sobre la versión o posibles modificaciones de la instancia privada, que todavía no se han identificado.

La [lista v2](https://developers.plane.so/api-reference/v2/work-items/list-work-items) excluye por defecto registros archivados; la visibilidad también afecta a drafts/triage. RG05 debe comprobar los filtros, el alcance visible y la paginación de la **versión desplegada**. No basta copiar parámetros de esa documentación a la instancia v1 observada. Un resultado vacío, un 403/404 o una página incompleta no prueba ausencia de un efecto pendiente.

No se encontró una condición If-Match en la página de [actualización v2](https://developers.plane.so/api-reference/v2/work-items/update-work-item) consultada. Eso **no prueba que el servidor carezca de un mecanismo equivalente**. RG04 exige identificarlo y comprobarlo; presencia de ETag o GET seguido de PATCH tampoco demuestran CAS.

## Cómo registrar evidencia útil

La plantilla conserva case_id, fingerprint del despliegue y namespace, instante de observación, mecanismo/cobertura, archivo privado de evidencia cruda con SHA-256, observaciones, limitaciones y decisión de revisión. Documentación, mocks y observaciones de la instancia son categorías distintas. La [fixture sintética existente](../../source_ingest/plane_fixture.py) declara capacidades asumidas: no puede rellenar pruebas de garantías reales ni sus tests convertirse en PASS remoto.

Una futura prueba de mutación necesitaría un alcance explícito para fixtures con identidades externas sintéticas distintas de las seis de producto. Debe fijar efectos, presupuesto de intentos y tratamiento de sus artefactos; aquí no se autoriza crear, archivar, borrar o limpiar nada. Pruebas sobre otro despliegue/proyecto no se trasladan sin acreditar la correspondencia de contrato, configuración relevante y permisos.

Conserva respuestas, cuerpos y marcadores útiles en privado, excluyendo claves y cabeceras de autenticación. Para resultados inciertos registra si el efecto quedó confirmado, en conflicto o UNKNOWN. No reenvíes ciegamente ni supongas que 429/5xx/timeout son rechazo sin efecto. No crees un binding con un ID remoto supuesto. Las muestras adversariales complementan la evidencia del mecanismo desplegado; no constituyen una prueba universal por sí solas.

## Preparación vinculada al lote existente

El paquete privado fija el SHA del handoff I401 cotejado en I402, el digest del lote aprobado sólo en D2, su recibo y el namespace/backlog independientes. Excluye las seis identidades de producto de los futuros fixtures y deja deployment_fingerprint=null y todas las evidencias vacías. La configuración actual coincide con el target ya observado y continúa sólo lectura. No se refrescan las observaciones remotas ni D2: esta operación prepara la verificación, no declara estado vivo comprobado de nuevo.

El archivo privado es un artefacto inerte, no configuración de servicio. No se toca el YAML, Compose, plan, aprobación, handoff, candidatos o ledger. Tampoco se transforma evidencia futura en permiso: aunque las cinco garantías se acreditaran, la instrucción actual sigue bloqueando Plane y la aprobación I401 sigue limitada a D2.

## Validación y límites del cambio

Se comprueban estructura JSON, cinco IDs únicos RG01–RG05, escenarios/evidencias/criterios/paradas completos, estado NOT_EXECUTED, evidencia vacía, transporte nulo y cero intentos enteros. El binding privado conserva las seis intenciones y los hashes previos. Se verifican enlaces y privacidad; el scanner global conserva 37 hallazgos históricos, sin hallazgos nuevos en este alcance.

No se crean tests que sólo repliquen el JSON ni se ejecutan suites de producto para una preparación documental. Runtime: N/A. No hay peticiones a la API configurada de Plane, Drive o LiteLLM, ni lecturas/escrituras nuevas D2. Sólo se consultan referencias públicas oficiales. No se cambian cuotas, configuración, permisos o estados. I122/PJC115-R2, E01–E05 y D5 conservan la no admisión.

Rollback: retirar plan público, paquete privado e informes I403 y sus enlaces de estado. No requiere compensación D2/Plane y no elimina los requisitos aprobados. Las seis intenciones permanecen fuera del alcance de envío de este plan.
