# I405–I406 — Condiciones de escritura insuficientes para admitir Plane

**D5 permanece abierto y no admitido.** Las pruebas autorizadas con dos registros
ficticios aportan un bloqueo reproducible: las dos condiciones HTTP probadas no
impidieron sobrescribir un nombre. Las seis intenciones reales siguen bloqueadas.
Fecha del informe: 2026-12-09, Europe/Madrid.
[Resultados sanitizados](../validation/D5-I405-I406-synthetic-plane-results.json).

## Resultados observados

| Ensayo | Peticiones y resultado | Alcance de la conclusión |
|---|---|---|
| I405, creación concurrente con la misma correlación sintética | 2 POST: 201 y 409; 4 GET; un registro creado y lookup positivo | Esta muestra no produjo duplicados; no demuestra unicidad atómica universal ni recuperación tras pérdida de respuesta |
| I405, HTML propio leído después de crear | El servidor añadió exactamente un `<div>` exterior sin atributos | Los bytes originales completos permanecen dentro; no se prueba equivalencia de cualquier HTML ni se cambia el mapping aprobado |
| I406, actualización secuencial y condición If-Match no coincidente | 200 y nombre cambiado, confirmado por GET | Esa condición no se impuso en esa petición; el token de prueba no fue un ETag emitido por el servidor |
| I406, If-Unmodified-Since anterior a la actualización | 200 y segundo nombre cambiado, confirmado por GET | Esa condición tampoco rechazó la escritura obsoleta en la ruta probada |

I406 usó 1 POST, 3 PATCH y 6 GET. Los PATCH cambiaron sólo el nombre de su
registro ficticio; los demás campos comparados permanecieron iguales. No se afirma
que estén ausentes todos los mecanismos posibles de control de concurrencia.
No se ejecutó una carrera PATCH simultánea ni una prueba de respuesta perdida.

Los journals privados registran los intentos antes de red. Sus conteos coinciden
con los resultados completos. Una primera invocación I406 falló al importar el
módulo local, antes de emitir solicitudes; la invocación corregida terminó. Al
retomar se concilió su resultado guardado, sin repetir escrituras. No hubo retries
HTTP automáticos. Permanecen dos registros ficticios para revisión; no se borraron.

## Corrección local acotada del diagnóstico HTML

`dev/d5/plane_html_observation.py` clasifica cadenas idénticas o exactamente un
wrapper literal `<div>…</div>`. Cualquier diferencia adicional queda UNVERIFIED,
incluidos atributos, entidades reescritas, espacios, contenido extra o wrappers
adicionales. No es un sanitizador ni acepta HTML arbitrario como seguro.

Se aplicó sólo fuera de línea a la respuesta privada ya guardada de I405:
SINGLE_LITERAL_DIV_WRAPPER. El resultado histórico de igualdad exacta sigue siendo
false. No se reescriben el payload congelado, hashes, aprobación, runner I405 ni
filas D2; el clasificador no concede permisos ni está conectado al dispatch.

## Consecuencia concreta para continuar

RG02 incorpora un roundtrip propio parcial y RG05 un lookup positivo. RG03 sigue
sin prueba de unicidad atómica. RG04 tiene evidencia negativa para las dos vías
HTTP probadas. **GET antes de PATCH, un lock local o retries no reparan este
problema frente a otro escritor remoto.** Tampoco el 409 de una muestra permite
reenviar una creación cuyo resultado sea incierto.

La siguiente reparación requiere un mecanismo exigible en el destino que rechace
actualizaciones obsoletas y garantice creación única, o una aceptación explícita
de otro alcance de sincronización. No se cambia el servidor ni se adopta un
alcance menor bajo la restricción vigente de configuración. No se repiten pruebas
idénticas esperando obtener una garantía distinta. Las demás brechas G01–G07 del
[estado global](D5-CLOSURE-STATUS.md) conservan sus obligaciones; este informe no
declara cerrado el conjunto ni abre otro ciclo de adquisición documental.

## Verificación y límites de retirada

Once pruebas locales de guardas y clasificación pasan. El análisis nuevo no hace
peticiones remotas. Las comprobaciones posteriores a cada ensayo confirmaron el
snapshot D2 y las seis intenciones BLOCKED_REVIEW sin cambios, y los hashes de
configuración/artefactos protegidos iguales. Cero envíos reales, bindings, cambios
de cuotas o configuración; I122/PJC115-R2 y E01–E05 mantienen la no admisión.
Los resultados y contenidos identificables permanecen privados. El scanner de
publicación conserva 37 hallazgos históricos, sin hallazgos en los archivos nuevos;
no se presenta como un PASS global. JSON, enlaces locales y whitespace verificados.

Se puede retirar clasificador, tests e informe sin cambiar importador ni dispatch.
Retirar código no elimina los dos fixtures ni los journals; su eliminación sería
otra operación remota. La evidencia histórica conserva lo que realmente ocurrió.
