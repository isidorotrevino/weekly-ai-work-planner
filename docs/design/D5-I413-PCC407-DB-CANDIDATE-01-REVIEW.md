# I413 — Tres hallazgos impiden aceptar PCC407-DB-CANDIDATE-01

**Dictamen: REQUEST_CHANGES.** Se reprodujeron dos defectos SQL y una debilidad
de la prueba de permisos. La candidata original permanece intacta. Las seis
intenciones siguen bloqueadas y D5/I122/PJC115-R2/E01–E05 no admitidos.

Fecha: 2026-12-09, Europe/Madrid. Base: `4d145ba`.
[Candidata](../../dev/d5/plane_patch/README.md) ·
[Contraejemplos](../../dev/d5/plane_patch/test_review_i413.py) ·
[Dictamen y hashes](../validation/D5-I413-candidate-01-review.json).

## F412-01 — Una creación rechazada puede consolidar una identidad (P1)

Ubicación: `001_concurrency.sql`, identidades/recibo diferido, líneas 44–54,
84–92 y 210–243. La FK de identidad valida sólo remote_id. El commit exige un
recibo terminal, pero no una creación efectiva exitosa ni correspondencia completa
con namespace/clave del recurso. `finish_operation(400)` permite finalizar un
contexto sin tocar el recurso; la identidad queda permanente si ese ID ya existe.

CE01 usa filas sintéticas preexistentes, sembradas como legado antes del protocolo.
Después sólo llama a los helpers previstos, sin desactivar guardas ni editar las
tablas internas: reserva operación, reserva identidad con el ID existente y
finaliza 400. La identidad persiste; una operación posterior obtiene alias 200.
Con namespace coincidente, otra actualización por el protocolo llega a mutar ese
legado sin backfill aprobado. Con namespace distinto también persiste la asociación
incorrecta y devuelve alias 200, aunque la guarda posterior bloquea su mutación.

La preparación privilegiada del legado ocurre sólo en el fixture, igual que en
los tests de preflight originales. No se afirma un exploit HTTP ni un bypass del
rol normal del servidor: el defecto está en la integridad de los helpers internos.

Reparación requerida: distinguir reserva pendiente de identidad consolidada.
Un rechazo puede guardar su recibo, pero debe liberar la reserva sin adoptar un
recurso. La identidad consolidada debe demostrar en base correspondencia completa
con el recurso y un INSERT efectivo de esa creación exitosa, o un backfill separado
explícitamente revisado. `touched=true` y status 201 por sí solos no prueban INSERT.
Probar también reutilización de un ID legado, namespace ajeno y reserva cancelada.

## F412-02 — La regla permanente afecta a filas no protegidas (P2)

Ubicación: `001_concurrency.sql`, líneas 108–118. La condición sobre deleted_at
se ejecuta fuera de `IF protected`. Una fila con ambas claves externas NULL puede
ser borrada lógicamente por el rol `plane`, pero al restaurarla recibe
`PCC407_TOMBSTONE_PERMANENT`. CE02 reproduce ese rechazo con una conexión real
como rol no privilegiado. Contradice la conservación del DML ordinario fuera del
perímetro protegido; no es una observación del Plane instalado.

Reparación requerida: limitar la permanencia al ámbito protegido. Comprobar que
la restauración no protegida funciona e incrementa su revisión, que no permite
introducir/reasignar una identidad y que el tombstone protegido sigue siendo
permanente. Cualquier ampliación de esa política necesitaría otro contrato explícito.

## F412-03 — El test de permisos puede pasar por NOT NULL (P2)

Ubicación: `test_postgres.py`, líneas 182–189 y helper `sql(fail=True)`.
El intento contra `operations` inserta siete NULL y acepta cualquier error. Por
tanto no demuestra que la denegación se deba a permisos.

CE03 concede SELECT/INSERT deliberadamente **sólo en el fixture**, ejecuta el test
original sin modificarlo y éste sigue pasando. A continuación una fila válida
como rol `plane` sí se compromete. La concesión es un mutante de prueba, no una
concesión presente en la migración ni un bypass observado de sus permisos actuales.
Se revoca al terminar el contraejemplo y se elimina todo el fixture.

Reparación requerida: payload válido, comprobación explícita de privilegios y de
SQLSTATE de autorización, control positivo como escritor autorizado y mutantes que
la prueba corregida deba detectar. No basta sustituir NULL por otro valor inválido.

## Pruebas y alcance del dictamen

```bash
PCC407_PG_IMAGE=postgres:16 python3 -m unittest dev.d5.plane_patch.test_review_i413 -q
```

Resultado: **3 expected failures**, con observaciones CE01/CE02/CE03 impresas y
cotejadas. Son criterios de reparación que actualmente fallan; no son tres PASS
de seguridad. Una reparación los convierte en unexpected successes hasta retirar
sus marcas en una revisión posterior. CE01 contiene dos variantes; no se cuentan
como tests adicionales. CE03 llama de forma dirigida a un test original; no se
reejecuta ni suma la campaña completa de 13 pruebas de I412.

La prueba usa PostgreSQL 16.15 local, esquema mínimo y datos sintéticos. No acredita
el backend exacto 16.16 ni defaults/HTML/auth/routing. Se preservan las partes
coherentes de la propuesta —unicidad, locks, separación de roles, cierre diferido,
outbox— sin dar sus obligaciones de integración por satisfechas.

JSON, hashes contra `4d145ba`, enlaces y whitespace verificados. El scanner conserva
37 hallazgos históricos, sin hallazgos nuevos en el alcance; no pasa globalmente.
Cero conexiones a Plane/D2/Drive/proveedores, DDL/DML remotos, migraciones instaladas,
cambios de cuotas o configuración de servicios existentes. Se elimina el contenedor
local propio. Retirar test, informe/JSON y entrada I413 retira esta revisión sin
compensación remota. I414 prepara las reparaciones sobre otra candidata, sin
reescribir estos resultados históricos ni la candidata original.
