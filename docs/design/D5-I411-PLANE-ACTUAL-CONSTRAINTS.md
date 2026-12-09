# I411 — Catálogo real de Plane inspeccionado en sólo lectura

**El catálogo confirma que `issues` no tiene unicidad de la pareja externa ni
triggers de usuario en el alcance examinado.** Esto concreta la base de la
reparación; no concede ninguna garantía remota ni levanta el bloqueo de las seis
intenciones. D5/I122/PJC115-R2/E01–E05 siguen no admitidos.

Fecha: 2026-12-09, Europe/Madrid. Base: `3f8c736`.
[Consulta reproducible](../../dev/d5/plane_patch/catalog_readonly.sql) ·
[Resultado sanitizado](../validation/D5-I411-actual-constraints.json).

| Lectura real | Resultado y límite |
|---|---|
| PostgreSQL | 16.16; `transaction_read_only=on` |
| Cinco tablas principales | 102 columnas, 49 índices y propiedad/estado RLS inspeccionados |
| Constraints | 64 definiciones en las cinco tablas y referencias directas a `issues`; ocho FK salientes de `issues` |
| Unicidad de `issues` | Sólo la PK sobre `id`; ningún índice único para namespace/external_source/external_id |
| Triggers de usuario | Cero en las cinco tablas consultadas; no se afirma haber inspeccionado los triggers de todas las tablas dependientes |
| Dependencias | 22 tablas con FK directa hacia `issues`, contando su autorreferencia |
| Rol de aplicación | No superuser/createrole/createdb/replication/bypassrls; dueño de las cinco tablas inspeccionadas |

Se usó la administración SSH localizada desde la fuente privada indicada por el
usuario, sin publicar direcciones, identidades de personas, credenciales, IDs de
contenedores o contenido de negocio. La primera conexión SQL no ejecutó la consulta:
el rol PostgreSQL `postgres` no existe en ese despliegue. Una repetición explícita
con el rol de aplicación documentado completó la lectura. No hubo retries ocultos.
Se conservaron ambos resultados privados, incluido el fallo inicial.

La consulta usa `BEGIN TRANSACTION READ ONLY`, un SELECT de `pg_catalog` y
`ROLLBACK`. No consulta filas de requisitos/issues ni secretos o variables de
entorno. No hizo DDL, DML, cambios de roles, cuotas/configuración, migraciones,
reinicios o envíos Plane. No vuelve a importar D2 ni ejecuta componentes I122.

## Consecuencia concreta para el parche

La clave externa necesita enforcement en base. La revisión debe participar en
cada mutación relevante. Separar sólo una función de aplicación no basta si el
rol habitual conserva propiedad de las tablas y capacidad de alterar sus guardas.
El parche candidato debe revisar también propiedad de esquema/base y permisos;
este inventario **no leyó su propiedad ni todas las membresías de roles**.

El árbol de FK incluye relaciones, actividades y otras dependencias; eximirlas
por intuición abriría un camino sin revisar. Una guarda conservadora puede
rechazar operaciones actuales, por lo que su instalación requiere integrar y
comprobar antes UI, workers, imports y rutas nativas. La inspección no autoriza
la instalación ni adopción automática de correlaciones existentes.

B1 avanza con datos reales de columnas/constraints; no se declara completado el
binding íntegro de la instancia/API, todos los bytes, políticas y escritores.
Los demás pendientes globales no desaparecen. No se repiten las cabeceras que
I406 ya encontró inefectivas como sustituto de una reparación.

Verificación: JSON, enlaces, lectura READ ONLY, counts y hash del artefacto privado.
No se ejecutan pruebas de escritura en Plane. Retirar consulta/informe/JSON y su
entrada sólo retira este inventario; no hay efectos de negocio que compensar.
