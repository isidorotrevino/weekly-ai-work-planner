# I410 — Reparaciones contractuales confirmadas; falta el backend real

**F407-01 queda reparado en la especificación y F407-02 en la especificación y el
núcleo local.** No se encontraron defectos adicionales en ese alcance. No es una
revisión de una implementación transaccional o despliegue: ambos siguen pendientes.
Las seis intenciones continúan bloqueadas y D5 no admitido.

Fecha: 2026-12-09, Europe/Madrid. Base: `3f8916c`.
[Candidata I409](D5-I409-PCC407-02-RECEIPTS-AND-TOKENS.md) ·
[Dictamen y hashes](../validation/D5-I410-pcc407-02-review.json).

## Resultado por hallazgo

| Hallazgo | Evidencia revisada | Frontera que se conserva |
|---|---|---|
| F407-01 | Orden sobre → reserva/replay → dominio → finalización. Tabla explícita de rechazos, alias, conflicto de UUID y excepciones. El recibo antiguo no se reinterpreta con el dominio nuevo | La tabla es normativa; ningún handler o constraint de base remota se ha implementado/probado aquí |
| F407-02 | Proyección exacta con tipos; sets de labels/assignees ordenados; token ligado a contrato/namespace/recurso/revisión/contenido; parser sin claves duplicadas o floats; vector fijo | Sólo núcleo Python local; no incrementa revisiones, toma locks o controla otros escritores |
| Token HTTP | La candidata 02 utiliza campos de aplicación, sin anunciar ETag/If-Match | No cambia cabeceras ni comportamiento de la API actual |
| Solicitud original | JSON canónico conserva orden de listas y HTML; sólo los sets de la proyección se ordenan | No se modifica la aprobación, hash o payload congelado de las seis intenciones |

Las siete pruebas de I409 cubren el contramodelo A02, cambios de los doce campos,
namespace/ID/revisión, esquema/tipos inválidos, vector fijo y JSON ambiguo. Se
revisaron código y casos; no se repite la suite sin cambios ni se suman subcasos
como nuevos tests. Las trazas de recibos quedan corregidas por reglas explícitas;
todavía deben ejecutarse contra el backend y sus transacciones.

## Siguiente trabajo material y condición para continuar

Ya no hace falta otra preparación/revisión documental de los mismos dos hallazgos.
Corresponde identificar el código y base reales de Plane y preparar allí el parche
B1–B3: persistencia, permisos, dependencias mutables y cobertura de todos los
escritores. Después, dos conexiones independientes y failpoints deben verificar
las doce pruebas remotas y las ramas adicionales de I409. Todas siguen pendientes.

El usuario confirma que administra Plane. El YAML disponible proporciona acceso
a la API, pero no una referencia de administración/despliegue adicional. Se ha
solicitado cómo accede al servidor (SSH, panel o Docker local), sin pedir claves.
No se identifica un host de administración por suposición a partir de la URL API,
ni se aplican migraciones a la base D2 como sustituto de la base Plane.

La restricción de no cambiar configuración sigue vigente: preparar y revisar un
parche no autoriza instalarlo. Tampoco una respuesta sobre el acceso al servidor
levanta el bloqueo de las seis intenciones. Para instalar y realizar la aceptación
de punta a punta habrá que resolver esas fronteras explícitamente, con el cambio
real preparado para revisión. No se altera el alcance D5 para simular su cierre.

Las otras brechas globales G01/G02/G04/G05/G06/G07 conservan sus obligaciones;
corregir F407-01/F407-02 no acepta proveedores/cuotas, grooming, ciclo incremental,
E01–E05 ni cierre global. No se abre otro ciclo de adquisición documental.

## Verificación y efectos

Hashes de I409 cotejados con `3f8916c`; flags sin ejecución/dispatch/admisión, JSON,
enlaces locales y whitespace verificados. El scanner conserva 37 hallazgos
históricos, sin hallazgos nuevos en el alcance revisado; no pasa globalmente.
No se hicieron solicitudes a Plane/D2/Drive/proveedores, ni cambios de cuotas,
configuración o datos. La única ejecución nueva de I409 fue el test local del
núcleo; no se arrancaron producto ni componentes I122. Retirar informe/JSON I410
y su enlace retira este dictamen, sin compensación remota y sin borrar fixtures.
