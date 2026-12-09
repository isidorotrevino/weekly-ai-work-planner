# I409 — PCC407-02 precisa recibos e implementa el núcleo de token

**PCC407-SERVER-TX-02 corrige el contrato de F407-01/F407-02.** Incluye un núcleo
Python probado fuera de línea para JSON/proyección/token. No implementa el backend
transaccional, ni conecta ese núcleo con Plane o D2. Las seis intenciones continúan
bloqueadas y D5/I122/PJC115-R2/E01–E05 no admitidos.

Fecha: 2026-12-09, Europe/Madrid. Sustituye sólo las reglas de recibos y token de
[PCC407-01](D5-I407-PLANE-CONCURRENCY-SOLUTION.md), que permanece intacto.
[Hallazgos I408](D5-I408-PCC407-CONCURRENCY-RECOVERY-REVIEW.md) ·
[Núcleo](../../dev/d5/plane_revision_contract.py) ·
[Pruebas](../../dev/d5/test_plane_revision_contract.py) ·
[Contrato estructurado](../../testing/D5/PLANE-CONCURRENCY-CANDIDATE-02-I409.json).

## F407-01: orden obligatorio y resultado de cada rama

El backend futuro seguirá este orden, sin respuestas anticipadas que dejen una
reserva incompleta. Mantiene los bloqueos operation → identidad → recurso de I407.

1. Autenticar y comprobar permisos actuales antes de revelar cualquier recibo.
   Validar sólo el sobre: contrato, namespace autorizado, operation_uuid canónico,
   método/destino, actor derivado de autenticación y JSON UTF-8 no ambiguo. Un
   cuerpo con campo extra sigue siendo canonizable, aunque luego se rechace.
2. Abrir transacción, insertar/resolver operation_uuid mediante constraint única
   y leer tras esperar al ganador. Guardar la solicitud canónica completa, incluido
   el token esperado, sin normalizar HTML o listas de la solicitud. Una repetición
   idéntica devuelve el recibo existente después de la autorización actual, sin
   ejecutar otra validación mutable, efecto o evento. Una solicitud distinta con
   el mismo UUID devuelve 409 y no altera el recibo anterior.
3. Sólo para una operación nueva, adquirir los bloqueos pertinentes y validar
   campos/dominio. Validar estado/pertenencia y dependencias con una vista coherente
   y protección frente a cambios concurrentes; la implementación debe fijar cómo
   bloquea o versiona esas dependencias, no sólo la fila de recurso.
4. Finalizar la operación nueva según la tabla. Guardar resultado y, si corresponde,
   recurso/identidad/evento en la misma transacción; responder sólo tras commit.
   Un chequeo diferido debe impedir commit de una reserva sin resultado terminal.

| Rama | Recibo de la operación nueva | Efecto / evento |
|---|---|---|
| Sobre ilegible, UUID ausente/inválido, JSON ambiguo/no UTF-8 o tipos fuera del canon (floats) | Fuera del protocolo recuperable; sin reserva. No afirmar recibo ni resultado de una operación anterior | Ninguno |
| Autenticación/autorización denegada | Sin consulta/revelación del recibo; no se promete persistencia para un actor no autorizado | Ninguno |
| Campos extra, tipo de dominio o estado no válido | Terminal 400 con razón estable | Ninguno |
| PATCH sin token o token mal formado | Terminal 428 / 400 respectivamente | Ninguno |
| PATCH con token obsoleto o de otro recurso | Terminal 412 | Ninguno |
| Recurso inexistente o tombstone | Terminal 404 / 410 | Ninguno |
| CREATE con K ocupado y solicitud inicial distinta | Terminal 409 | Ninguno |
| CREATE nuevo UUID, K y solicitud inicial idénticos | Recibo propio 200 con referencia al recibo de creación original e ID estable | Ninguno |
| CREATE nuevo UUID contra tombstone | Terminal 410, sin reasignar identidad | Ninguno |
| CREATE ganador o PATCH fresco válido | Terminal 201 / 200 con ID, revisión y snapshot resultantes | Un cambio y evento(s) únicos |
| Excepción, deadlock o fallo antes de commit | Rollback conjunto; el cliente conserva UNKNOWN sin evidencia terminal independiente | Ningún efecto comprometido por esa transacción |

El actor forma parte de la solicitud inicial; otro actor autorizado con el mismo K
pero solicitud canónica distinta recibe 409. No se convierte en adopción automática.
Un UUID ya comprometido se resuelve en el paso 2, antes de examinar tombstone o
dominio actuales. El recibo histórico es inmutable; estado actual y marcador de
tombstone se devuelven en otro sobre, sin reescribir el recibo o su token histórico.
Los rechazos no guardan una revisión resultante ficticia: usan null para el efecto
y pueden guardar una observación versionada por separado.

Los recibos, identidades y referencias no tienen TTL en este contrato. No se purgan
para liberar capacidad sin revisar el protocolo. Una consulta vacía, réplica con
retraso, timeout, 429/5xx o falta de permisos no prueban NO_EFFECT. No hay replay
automático de red. Un nuevo UUID no sirve para resolver una operación incierta.

## F407-02: token de aplicación y proyección exacta

El candidato 02 usa `expected_revision_token` en la solicitud PATCH y
`revision_token` en la respuesta GET; **no los anuncia como ETag/If-Match HTTP**.
Son campos de la API propuesta, no ajustes de la API actual. La solicitud y recibo
declaran contrato PCC407-SERVER-TX-02; los tokens 01 no se aceptan como 02.

La proyección exacta está implementada en `projection`: contrato, workspace UUID,
proyecto UUID, remote_id UUID, revisión BIGINT positiva y los doce campos obligatorios
de `FIELDS`. UUIDs canónicos; texto literal; prioridad enumerada; parent/type UUID
o null; fechas ISO o null; archived/deleted booleanos. labels/assignees son conjuntos
de UUIDs únicos ordenados por ID. Campos desconocidos o ausentes se rechazan.

`canonical` ordena claves JSON, conserva orden de listas y texto literal, emite
UTF-8 sin escapes Unicode innecesarios y excluye floats/tipos ajenos a JSON. El parser
rechaza claves duplicadas a cualquier profundidad. Sólo la proyección de relaciones
ordena los conjuntos: no cambia la solicitud, su hash aprobado ni su HTML.
`token` emite `pcc407-02.` seguido de SHA-256 de la proyección canónica.

El backend debe tomar GET de un snapshot coherente y recalcular la misma proyección
bajo lock al actualizar, comparando el token completo. Todos los escritores
incrementan la revisión del agregado por cualquier mutación relevante, incluso
en campos/relaciones no proyectados. Un cambio de schema exige otro contrato.
Reiniciar/reusar revisiones, restaurar una base antigua o cambiar el universo de
escritores requiere detener escrituras y recualificar; el núcleo no lo detecta solo.

## Evidencia local y próximo límite material

Siete tests locales verifican vector fijo, orden de conjuntos sin mutar inputs,
cambio de cada campo, namespace/ID/revisión, entradas inválidas y JSON ambiguo.
El contramodelo A02 de I408 pasa ahora con token idéntico bajo relaciones reordenadas.
Las ramas de recibos están especificadas, no ejecutadas contra una base: F407-01
queda corregido a nivel contractual, no probado como persistencia remota.

```bash
python3 -m unittest dev.d5.test_plane_revision_contract -q
```

No se ejecutan los doce escenarios remotos ni se cambian servidores, YAML, Compose,
cuotas o las seis intenciones. B1–B5 de I407 siguen pendientes: hace falta el backend
real para integrar persistencia, permisos, cobertura de escritores y outbox. Este
núcleo no es un parche desplegable ni concede permiso de dispatch o cierre D5.
Retirar núcleo, tests y documento retira sólo la candidata local, sin efectos remotos.
