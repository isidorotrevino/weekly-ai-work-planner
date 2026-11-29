# I291 — Plan para resolver los doce bindings IPD de I289

**Plan documental concreto preparado; doce bindings pendientes y no admisión mantenida.** Se fijan material esperado, funciones sin asignar, acciones condicionadas, resultados, revisión propia y paradas para IPD01–IPD12. No se obtiene evidencia genuina, identifica autoridad, concede permiso o envía solicitud/handoff. IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha: 2026-11-29, Europe/Madrid. Base: `0629bd4df63c4f2d4afa8236c6a8701ff6c075ad`.

Revisar primero la secuencia y la frontera de IPD11, después las doce fichas completas del [plan estructurado](../validation/D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json). Se conservan [I289](D5-I289-IP01-HANDOFF-DELIVERY-AUTHORIZATION-REQUEST.md) y su [dictamen I290](D5-I290-I289-IP01-DELIVERY-AUTHORIZATION-REVIEW.md), sin modificar sus archivos, requisitos o estados.

## Primera aportación y orden concreto

El primer material genuino pendiente es contexto existente de proyecto/organización y una referencia a fuente preexistente de autoridad/mandato/delegación o función del custodio legítimo, con procedencia y base conocida de lectura/suministro, o una carencia concreta. El aportante puede proponer una pista antes de DB01/IPD01 o esta solicitud aprobados, sin tener identificado al emisor o reunir toda la prueba final. No se repite una petición genérica de aprobar huecos/nominar personas.

Se usarán sólo documentos existentes legítimamente aportados o referencias bajo base propia; una consulta externa/contacto/fetch/acceso privado/verificación adicional requiere autoridad independiente y ámbito exacto propios de actor/fuente/canal/finalidad/datos/costes/acceso. Sin esa base, parar esa ruta y registrar la carencia. La cuenta Git/licencia/título/usuario/asistente/fecha host no acredita humano, facultad o vigencia. Crear una declaración/gobernanza nueva sería trabajo prospectivo separado, nunca prueba retroactiva.

| Grupo de preparación | Trabajo condicionado | Salida para revisión propia |
|---|---|---|
| 1 | IPD01 fuente de facultad; en paralelo IPD05 payload y reglas IPD08/IPD10/IPD11/IPD12 | Fuentes genuinas o gaps; bases documentales exactas para payload/denegaciones/cambios/trace/faltantes |
| 2 | IPD02 operador, IPD03 destinatarios e IPD07 vigencia, con facultad IPD01 disponible para su revisión | Mappings propuestos y evidencia de identidad/eligibilidad/contacto/scope/validez, o gaps |
| 3 | IPD04 canal/endpoints/custodio con fuentes IPD01/IPD03 | Lista finita propuesta, legitimidad de uso y restricciones disponibles, sin aprobar/provisionar canal |
| 4 | IPD06 acción con destinatarios/endpoints/payload propuestos | Una tentativa por endpoint único, denegaciones y manejo de incertidumbre; sin aprobación previa inventada |
| 5 | IPD09 decisión genuina conjunta con material/reglas IPD01–08/IPD10–12 | Autorizar sólo alcance completo exacto, rechazar o aplazar bajo autoridad propia; ninguna acción automática |

Este orden es de preparación de evidencia/reglas, no de flags ya satisfechos, permisos o fases nuevas de entrada. Las pistas no verificadas pueden aportarse antes de completar IPD01; su dependencia en las fichas indica la base necesaria para revisión/decisión del binding de entrega. IPD09 puede expresar conjuntamente aprobaciones de bindings y lista exacta de endpoints: no exige una aprobación anterior de sí mismo o la entrega ya realizada. Ningún grupo está ejecutado.

## Doce fichas de resolución

Cada ficha estructurada fija por hash/pointer el requisito I289 íntegro, dependencias de material, función responsable sin persona asignada, material requerido, acción condicionada, resultado, revisión genuina y parada. Valores reales de persona/material/review/decisión nulos; performed/completed/binding_satisfied falsos.

| IPD | Material/resultado genuino o documental necesario | Función, comprobación y parada |
|---|---|---|
| 01 emisor | Humano/aliases y cuerpo preexistente completo/cadena de facultad de este contacto, competencia/scope/vigencia/revocación/provenance/custodia | Proveedor/custodio legítimo y reviewer competente propios sin asignar. Sin fuente/antecedentes/facultad/currentness, gap y parada externa; no autoridad por Git o autoafirmación |
| 02 operador | Actor canónico, appointment/delegación/eligibilidad, acciones documentales y fuente/validez | Autoridad legítima/operador sin asignar; verificar coherencia con IPD01. Sin actor o ámbito, no asignar/enrolar |
| 03 destinatarios | Lista finita de humanos/aliases, función de contexto/custodia y legitimidad de contacto con provenance | Custodio/reviewer propio sin asignar; separar candidatos de mappings revisados. Sin legitimidad/alias claro, pendiente; no roles EA01/R06/R08 impuestos o nominados |
| 04 canal | Propuestas de endpoints únicos finitos vinculados a destinatarios, canal/custodio/provenance/facultad y restricciones conocidas | Custodio/autoridad propios sin asignar; verificar uso/scope y restricciones necesarias, sin discovery/probes/configuración. Desconocidos requeridos, deferir; no cuota nueva o cabida supuesta |
| 05 payload | Nota exacta 2505 bytes y ocho archivos 839704 bytes, IDs/paths/digests íntegros | Custodio/reviewer propio sin asignar; bytes ya fijados son base disponible, no autorización. Cambio o archivo faltante exige refijar/revisar scope, sin extracto/dedup gratis |
| 06 acción | Mapa propuesto finito destinatario/endpoint/payload; una tentativa por endpoint, sin retry/followup/forward/extra/fetch automático | Actor de decisión/operador sin asignar; coherencia con IPD03–05. Incertidumbre/parcial/fallo/expiración requiere decisión nueva exacta; sin lista finita o ámbito cerrado, deferir |
| 07 vigencia | Fuentes genuinas para ventana/scope/currentness/revocación consistentes con actores/canal | Autoridad/custodio propio sin asignar; no fecha host/plazo inventado/clock probe. Unknown/expirado/incompatible mantiene pendiente |
| 08 denegaciones | Alcance negativo I289 íntegro, sin nomination/EA/intake/verificación/aceptación/ejecución/crypto/probes/configuración/cuotas/auto-publicación | Autoridad/operador/custodio sin asignar; revisar leaks/ambigüedades y deferirlos; preparar cláusula no la aprueba |
| 09 decisión propia | Todos los materiales y reglas realmente necesarios en mismo scope, con cuerpos/razones/provenance, payload/endpoints/actor/intervalo exactos | Autoridad humana preexistente competente sin asignar; autorizar/rechazar/aplazar genuinamente. Sin binding/facultad/cuerpo suficiente, no conceder; PASS/booleano/aprobación genérica no sustituyen |
| 10 cambios | Regla de originales/antes-después, afectados A01–A08, invalidación y decisión nueva antes de actuar | Autoridad/custodio propios sin asignar; no sobrescritura, transferencia/supersession automática o rebind. Cambio sin decisión nueva detiene afectados |
| 11 outcome | Antes de IPD09: regla de trace/custodia/provenance/incertidumbre. Después de entrega genuina autorizada y realizada: sólo outcome real | Custodio/operador bajo autoridad propia sin asignar; no inventar ID/fecha/recibo/outcome. Falta de evento futuro no bloquea primera autorización; falta de regla/ámbito propios sí deja pendiente |
| 12 faltantes | Inventario por binding de material faltante/rechazado/incompatible, razón, fuente/base de acceso y dependientes | Proveedor/custodio/decisor propios sin asignar; requerido desconocido mantiene no concedido/no enviado/SD01. No confundir outcome futuro aún no debido con evidencia previa faltante |

No se presuponen disponibilidad, personas, canales, tiempo de resolución, cuerpos externos completos o sus tamaños. Rechazo/aplazamiento genuinos necesitan actor/cuerpo/razón propios; este plan sólo describe sus condiciones. La ausencia de rechazo no equivale a aprobación. El inventario íntegro externo sigue desconocido/null y los contadores cero sólo describen trabajo realizado.

## Frontera crítica: IPD11 antes y después

La regla de IPD11 y su autoridad/alcance deben poder revisarse antes de una decisión positiva IPD09. El evento real de entrega/acuse/outcome sólo puede existir después de una entrega separadamente autorizada y efectuada; permanece null/diferido. No se lo exige para conceder la primera autorización, resolver una dependencia del plan o completar entrada/prelaunch. IPD12 aplica a fuentes/bindings realmente exigidos antes de decidir, sin convertir un resultado futuro aún no debido en gap previo. La regla original I289 se conserva íntegra, no se elimina el requisito de trace ni su revisión propia.

El plan no entrega aunque llegase a existir una decisión genuina: no crea ejecutor, endpoint, mecanismo, canal, recibo/ledger/custodia intrínseca o acción automática. Un acuse/transporte no acredita autoridad/autenticidad/contexto verificado/aceptación. Cualquier outcome incierto/parcial/fallido/expirado necesita decisión nueva exacta antes de otro intento; sin garantía de atomicidad/durabilidad ni retry gratuito.

## Bases disponibles y estado que se conserva

Ya están fijados en I289 la nota, ocho archivos completos, IDs/paths/bytes/digests y reglas candidatas de acción/denegaciones/cambio/trace/faltantes. Total bruto nota más archivos 842209 bytes; el contenido repetido sigue contado. No prueba canal/envelope/encoding/transporte, coste Reader/referencias globales/capacidad/servicio/900 segundos. No se selecciona/provisiona backend/storage/path/servicio/Reader input o se cambia cuota para hacerlo caber. IPD05 y demás reglas no quedan satisfechos por estar descritos; siguen necesitando incorporación al ámbito genuino de decisión.

IPD01–IPD12 son bindings de esta comunicación candidata, distintos de I277 DB01–DB12. Resolver un IPD o permiso de comunicación no satisface DB01/DB02–DB12, designa/enrola autoridad EA01/R06/R08, adopta scope, concede intake/verificación/aceptación, acepta RT01/full A01 o habilita RQ02. Los cinco campos de contexto no sustituyen los cinco grupos DB01 genuinos y RT02–RT05/criterios/entregables/salidas originales A01/reviews genuinas R06/R08 siguen exigidos. No se agrega lote/RT/fase de aceptación/gate entrada-prelaunch.

Se conservan exactamente solicitud/recipient requests/decisión descriptiva/listas vacías/límites I289, fichas I287, paquete I285 vacío, seis pasos no realizados, ocho HC pendientes y reentrada original. IP01 no realizado/completado, IP02 sin iniciar, SD01 activo. No recibido no es una declaración UNKNOWN/NOT_AVAILABLE. Claims/bruto/recálculo/canónico/firma siguen separados de autenticidad/identidad/facultad/currentness/independencia/aceptación; no se verifica evidencia real.

Dieciocho fronteras críticas y catorce exclusiones/preparadores intactos, sin W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02. Material privado/personal futuro exige custodia y revisión de contenido/publicación propias, sin auto-commit. Sin credenciales/cuerpos privados/conversaciones/logs publicados. Cambios de fuente/actor/body/scope/epoch/policy/validez invalidan afectados A01–A08 antes de avanzar, sin transferencia de pruebas/aprobaciones/aceptaciones o rebind activo.

Ambos Readers/costes globales/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o prueba de capacidad/servicio/900 segundos. CE12/recibo privado siguen diferidos/no autorizados; E06/Q/root/claim/spawn/recibo no son nuevas condiciones entrada/prelaunch, claim no es su propia precondición y no hay retry gratuito. I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. A01–A08, treinta gates y E01–E05 pendientes, sin cambio de cuotas/reservas/capture_inputs/bindings activos/autoridad/destinos/certificado.

## Comprobación y publicación

```text
python3 docs/validation/D5-I291-audit.py
PASS_STATIC_SOURCE_ONLY_IPD_BINDINGS_RESOLUTION_PLAN_PREPARED_GENUINE_AUTHORITY_MISSING_NOT_GRANTED_NOT_SENT_NOT_ADMITTED
```

El [control de preparación](../validation/D5-I291-preparation-check.json) comprueba doce fichas/requisitos exactos, orden acíclico en cinco grupos, separación regla/evento IPD11 y 36 mutaciones rechazadas; 1260 pins contra blobs del commit base y 945 archivos publicados preservados. Compara el contrato preparado y dependencias documentales, sin revisión semántica independiente o genuina competente de autoridad. No importa ni repite auditorías históricas. El [sello](../validation/D5-I291-integrity.json) fija los cuatro artefactos restantes.

Publicación global conserva exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I291. No es PASS global ni escáner exhaustivo; históricos intactos, sin copiar valores coincidentes. Se revisa el diff preparado.

Harness de runtime: **N/A**. Sólo JSON/Git/hashes/grafo/mutaciones documentales propios e higiene stdlib. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/qualificación/E06, codec/crypto positivos/firma/keygen/enrollment, contacto/fetch/servicios/acceso privado, provisión/configuración/probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart. Sin inspección/limpieza de dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única con exceso de 400 líneas declarado por doce fichas, frontera condicional, bases exactas, fuentes/pins, preservación y controles; sin PR solicitado. Rollback limitado a retirar exactamente:

- `docs/design/D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.md`
- `docs/validation/D5-I291-IPD-BINDINGS-RESOLUTION-PLAN.json`
- `docs/validation/D5-I291-preparation-check.json`
- `docs/validation/D5-I291-audit.py`
- `docs/validation/D5-I291-integrity.json`

Commit y push publican el plan candidato; no obtienen material, asignan funciones, conceden permisos, envían solicitud/handoff o cierran bindings/IP01/DB01/D5. La próxima aportación material útil sigue siendo la referencia/contexto legítimos o la carencia concreta descrita arriba.
