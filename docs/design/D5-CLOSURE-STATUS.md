# D5 — Estado real del cierre

**D5 global sigue abierto y no admitido.** Fecha: 2026-12-08, Europe/Madrid.
Este estado consolida resultados verificables; no crea otro ciclo de adquisición,
no cambia el alcance aprobado y no convierte un piloto en cierre global.

## Avances materiales del corte actual

- [I396](../validation/D5-I396-d2-integration-database.json): PostgreSQL persistente
  solicitado por el usuario, con Compose propio, V1–V11 y catálogo real inspeccionado.
  Las fuentes no tienen propietario registrado en este destino nuevo y vacío.
  No es evidencia sobre otras bases ni sobre autoridad/propiedad externa de Drive.
- [I397](../validation/D5-I397-html-structure-repair.json): seis ambigüedades HTML
  reparadas; 76 pruebas pertinentes pasan y el candidato privado conserva sus datos.
- [I398](../validation/D5-I398-plane-readonly-capabilities.json): proyecto y backlog
  Plane actualizados por lectura. OPTIONS 405 no acredita condiciones de escritura.
- [I399](../validation/D5-I399-atomic-first-import-results.json): importador atómico
  preparado, cinco pruebas unitarias y ocho casos PostgreSQL. El lote real pasa una
  simulación SQL con rollback. El destino continúa sin datos de negocio.

- [I400](../validation/D5-I400-full-html-original-verification.json): HTML original
  completo y revisión exacta cotejados con hashes del proveedor. El fragmento
  revisado está incluido literalmente; no se altera el pin ni el ámbito del candidato.

El lote revisable contiene un proyecto PAUSED, prioridad P2, deferral deshabilitado,
tres fuentes, seis requisitos DRAFT, siete vínculos y seis intenciones BLOCKED_REVIEW.
El JSON completo, el resumen de seis textos y el SQL están fuera de Git. No hay
aprobación registrada ni aplicación: el hash demuestra integridad, no autoridad.
La revisión del lote exacto sigue siendo una precondición del contrato, tal como
conserva [I394](D5-I394-CANDIDATE-03-REVIEW.md). No se sustituye por pruebas sintéticas.

## Qué impide afirmar cierre global

| Criterio de [I21](D5-I21-SCOPE-AUDIT.md) | Evidencia actual y obligación pendiente |
|---|---|
| G01: formatos/routing | Perfiles experimentales acotados; no aceptación del formato Gentle-AI/routing completo |
| G02: Drive incremental/procedencia | Original HTML completo y revisión cotejados en I400; el plan conserva el fragmento anterior. Faltan retención/garantías de revisión y ciclo incremental aceptado |
| G03: Plane sincronización/conflictos | Destino accesible; faltan condiciones remotas, deduplicación, recuperación de incertidumbre y sincronización aceptadas. El YAML conserva sólo lectura |
| G04: proveedores/capacidad real | Hay pruebas LiteLLM previas; no prueban cuotas comerciales, contratos de servicio ni adaptadores automáticos Claude/Codex de suscripción |
| G05: extracción/grooming | Seis requisitos propuestos y preview D2; no aplicación aceptada del pipeline completo de requisitos/épicas/tareas |
| G06: aceptación integrada | No se ha aceptado el conjunto global ni una reducción de alcance; no se elimina un requisito para declarar cierre |
| G07: ciclo integrado real | Falta evidencia del ciclo comprometido Drive→extracción→D2→Plane con sus condiciones, no sólo pruebas aisladas o rollback |

I122/PJC115-R2 conservan la no admisión; la base nueva no resuelve sus garantías de
heap/CPU/900 segundos ni acepta E01–E05 o los gates de prelaunch. No se han ejecutado
sus componentes ni cambiado sus límites. D1–D4 y sus evidencias históricas conservan
sus propios perímetros.

El próximo efecto concreto revisable es aplicar únicamente el lote DRAFT local,
tras aprobar su contenido y digest exactos. Plane permanece bloqueado. Esa aprobación
no cerraría D5 por sí sola ni resolvería las garantías remotas pendientes de la tabla.
