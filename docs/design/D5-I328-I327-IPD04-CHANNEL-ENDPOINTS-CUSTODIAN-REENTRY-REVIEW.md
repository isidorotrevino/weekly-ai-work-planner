# I328 — Revisión IPD04: canal, endpoints únicos, custodio y reentrada

**Sin defecto documental nuevo encontrado; IPD04 sigue pendiente y se mantiene la no admisión.** I327 conserva la separación entre canal propuesto, unicidad de endpoints, custodio/facultad de uso y restricciones realmente exigibles. No selecciona/provisiona canal, aprueba endpoints o verifica cabida. IPD01/IPD03/IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-12-03, Europe/Madrid. Base: `199e3dc44ecd0f7cb489ac5a661ed7ccb958e0c1`. Metadato de revisión, sin acreditar vigencia o recepción.

Se contrasta [I327](D5-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-EVIDENCE.md) con IPD04 de [I319](D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md), la unidad original I291 y antecedentes [I299](D5-I299-IPD04-CHANNEL-UNIQUE-ENDPOINTS-CUSTODIAN.md)/I300. Se conservan las fronteras de emisor I321/I322, destinatarios I325/I326 y continuidad de [I326](D5-I326-I325-IPD03-RECIPIENTS-CONTACT-REENTRY-REVIEW.md). La [reconstrucción separada](../validation/D5-I328-I327-source-reconstruction.json) fija fuentes y 28 criterios; el [dictamen estructurado](../validation/D5-I328-I327-documentary-review.json) registra resultados y 104 mutaciones rechazadas. El [sello](../validation/D5-I328-integrity.json) conserva los históricos.

## Dependencias y cobertura comprobadas

Acción I319 y unidad/requisito I291 íntegros por hash/pointer. Dependencias materiales exactamente IPD01/IPD03, con acciones/materiales y referencias I321/I322 e I325/I326 cuyos subjects coinciden con sus candidatas. Son bases documentales, sin cadena genuina, mapping de contacto o review de correspondencia atribuidos. Campos reales de fuentes/mappings/reviews null; aprobación previa IPD01/IPD03/IPD09 para pista o preparación vacía=false. I299/I300 permanecen íntegros, sin sustitución o aprobación genuina.

| Cobertura | Frontera conservada |
|---|---|
| C01 canal/scope | Identificador/tipo de canal existente y referencias de política/uso/scope o gap. Etiqueta/disponibilidad no es permiso o garantía; sin selección/provisión de servicio/backend/path/provider, credenciales/enrollment/configuración/cuotas/reservas |
| C02 endpoints únicos | Lista finita propuesta de endpoints exactos por destinatario/canal/custodio/fuente. Conservar aliases/duplicados/ambigüedades; deduplicar sólo identidad genuinamente establecida, sin normalización/conjetura de direcciones/DNS-probe o persona inferida desde endpoint. Sin expansión de ruta/redirect/destinatarios supuestos |
| C03 custodio/uso | Identidad/función/facultad propias genuinas y cuerpos/antecedentes/provenance/acciones/scope/límites. Nombre/título/Git/credencial no es autoridad; sin custodio asignado, ledger/custodia operacional/durabilidad creados o contacto/acceso a credenciales para rellenar gaps |
| C04 IPD01/IPD03/scope | Emisor/facultad y humano/función/contacto genuinos con límites coherentes por endpoint/canal/custodio/payload. Candidatas/PASS no son esa evidencia; dependencia de material no es aprobación previa para pista/guía vacía. Aprobación exacta conjunta IPD09 |
| C05 restricciones | Fuentes genuinas existentes de límites requeridos de encoding/envelope/expansión/conteo/tipo/tamaño/uso/costes/servicio y supuestos. Bytes brutos/repeticiones no prueban transporte/Reader/capacidad/900; requerido desconocido mantiene entrega diferida, sin alterar payload/cuota, añadir servicio o probar rendimiento para hacerlo caber |
| C06 vigencia/revocación | Fuentes genuinas de currentness/revocación/intervalos/scope de canal/custodia/uso/contacto coherentes con IPD01/IPD03. Sin fecha host/hash/afirmación nueva, plazo inventado, polling/probes o endpoint activo supuesto |
| C07 fuentes/custodia privada | Originales/locators/cuerpos/bytes/digests alegados/provider/custodio/base propia de lectura-suministro y desconocimientos. Integridad distinta de autenticidad/identidad/unicidad/facultad/currentness/aceptación; sin crypto, publicación privada automática o backend/Reader input nuevo |
| C08 review propia | Review genuina competente bajo facultad propia de fuentes y correspondencia destinatario-endpoint-canal-custodio/uso/unicidad/restricciones/scope/currentness/IPD01/IPD03, razones/gaps/provenance. Asistente/PASS no sustituye review/R08; aprobación exacta IPD09, sin satisfacción/selección/grant/dispatch automáticos |

Ocho IDs/topics/fuentes exactos y material/fronteras históricos íntegros. Todos los actual_material_received/actual_genuine_own_review null y provided/verified=false. Son fichas de cobertura, no nuevos bindings/gates o prueba completa exigida antes de proponer pista legítima. Se revisa I327 y su continuidad, sin ejecutar auditorías históricas o afirmar nueva review semántica completa de I299/I300.

## Reentrada, guías e inventario

La primera aportación útil sigue siendo contexto existente de proyecto/organización y referencia preexistente de mandato/delegación/appointment/gobernanza o función de custodio legítimo, con provenance y base propia conocida de lectura/suministro/custodia, o gap concreto. Puede preceder DB01/IPD/solicitud aprobados, sin emisor identificado o prueba final completa. No se exige IPD01/IPD03 satisfechos, IPD09 concedido, formulario, nominación EA o aprobación de blancos para una pista o preparación vacía. Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01; sin gate/lote/RT/protocolo/fase de aceptación nuevos.

Guía de fuentes I319 exacta: nueve campos null y registro creado/recibido/verificado/aceptado=false. Guía de canal: diez campos null para canal/política o gap, mapping finito/fuentes, aliases/duplicados/equivalencia, custodio/facultad preexistente, correspondencia IPD01/IPD03, restricciones/unknowns, vigencia/provenance/base propia de acceso, bytes/digest/claims de autenticidad-unicidad, afectados/cambios y review propia. Registro creado/recibido/verificado/aceptado=false y opcionalidad=true.

Son guías opcionales de conservación, no schema operacional, recepción, intake obligatorio o roster aprobado. Una decisión positiva sigue exigiendo todos los cuerpos/antecedentes/cadena/mappings/facultad de uso/unicidad/scope/currentness/restricciones realmente necesarios y review competente genuina propia. Opcionalidad no dispensa suficiencia. Claims brutos/digest suministrado, eventual recálculo autorizado y claims canónicos/encoding/firma separados, sin codec/crypto/firma/keygen o verificación operacional.

Inventario de canal conserva dos listas vacías de endpoints y mappings. Lista aprobada, inventario/conteo externo, review genuina e inventario de restricciones reales null. Uso/entrega concedidos, canal seleccionado/provisionado y cabida de transporte verificada=false. No se deduplica/normaliza o infiere equivalencia desde strings/direcciones/cuentas. Una lista recibida vacía no es ausencia externa o lista aprobada; no se fabrican endpoints, providers, custodios, restricciones, garantías, fechas o conteos únicos.

Identidad/etiqueta/disponibilidad/credenciales o referencia esperada no conceden facultad de uso, contacto/acceso privado o garantía de servicio. Consulta externa/contacto/fetch/acceso privado/verificación adicional exige autoridad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante; sin ella se detiene. No se accede a credenciales, busca directorio/endpoints, consulta DNS/red, sigue redirect o prueba servicios. La autoridad todavía no identificada es nota conversacional; desconocido no es cero, respuesta UNKNOWN/NOT_AVAILABLE, ausencia global o inviabilidad demostrada.

## Payload y disposiciones

Payload I289 intacto: nota UTF-8/LF 2505 bytes y ocho archivos completos 839704, total bruto 842209 contando repeticiones. Se contrastan hashes/bytes exactos; sin añadir I327/I328, revisiones recientes, extractos/exportación/dedup/compresión/fragmentación/transcodificación o ruta nueva. Ese total bruto no acredita encoding/envelope/expansión, conteo/tipo/tamaño efectivos o garantías/restricciones/costes exigibles. Toda restricción realmente requerida desconocida conserva gap y entrega diferida. Sin servicio/provisión/probes/cuota o payload alterado para hacerlo caber; un cambio de scope exige refijación y decisión propia nueva, sin concederla aquí.

Las cuatro disposiciones I319 permanecen exactas, performed=false/actual_result=null: conservar pista/gap bajo base propia como no verificados; mantener pendiente/no grant/no send/SD01 ante faltante exigible; sólo actor genuino decide suficiencia/IPD09 conjuntamente; conservar originales e invalidar A01–A08 afectados ante cambios antes de avanzar con review/decisión nueva. No son decisiones genuinas del asistente de rechazo/defer/concesión o nuevas fases. IPD09 puede aprobar destinatarios/endpoints/canal/payload conjuntamente sin grant anterior de sí mismo, flags satisfechos o entrega real previos.

Acción explícita separada genuinamente autorizada antes de dispatch sigue exigida, sin envío automático tras recopilar/revisar/decidir/anotar. Una tentativa por endpoint único explícitamente aprobado en lista finita y sólo payload exacto no concede la tentativa. Incertidumbre/parcial/fallo/expiración/conflicto exige decisión nueva exacta antes de otra acción, sin éxito/no entrega/reset presumidos, replay/retry/followup/forward/fetch gratis o garantía intrínseca de transporte/atomicidad/durabilidad/ledger. Acuse no es autoridad/autenticidad/recibo operacional/intake/contexto verificado/aceptación.

## Estado y continuidad

Contexto/canal-endpoints-custodio/políticas-uso-contacto/provider-custodio-provenance/acceso/unicidad-facultad-restricciones-scope-currentness verificados/reviewer-cuerpo/inventario externo reales null; cuatro listas reales de fuentes/reviews/decisiones/gaps-cambios vacías. IPD04_satisfied/IPD04_completed/I319_action_performed/IPD09_grant/envíos/IP01_completed/IP02_started=false; otros satisfechos/intentos cero y SD01 activo. No recepción/verificación de fuentes o trabajo material genuino I319/I291 declarado realizado/completado. Mismo asistente/revisión/PASS no acredita independencia de actor, review competente genuina o aceptación R08.

Diecisiete secciones heredadas/estado negativo I319 exactos, 35 controles, dieciocho fronteras críticas y catorce exclusiones/preparadores intactos. IPD04 no satisface IPD01/IPD03/otros IPD/DB01–DB12/autoridad EA/RT01/full A01 ni habilita RQ02. RT02–RT05/doce criterios/tres entregables/tres salidas y decisiones genuinas R06/R08 siguen exigidos. Sin nominación/enrollment EA, adopción de scope/intake/verificación/aceptación, W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

IPD11 regla/facultad/scope propios previos siguen exigidos; outcome/recibo/ID-tiempo/retorno futuros sólo después de entrega separadamente autorizada y realizada, sin gap previo/requisito nuevo del primer grant/entrada/prelaunch. Cambios de fuente/actor/cuerpo/scope/epoch/política/validez conservan originales/desconocimientos/supuestos/dependencias e invalidan A01–A08 afectados antes de avanzar con refijación/review/decisión nuevas. Sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación/rebind. Material privado futuro exige facultad propia de custodia/revisión de contenido/publicación; sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o backend/Reader input/ledger/custodia intrínseca nuevos.

Ambos Readers/costes globales/freshness/identidad/crypto/IO/copias/registro-ledger/recibos/salidas duales/limpieza/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o fit/CPU/900 probados. CE12/recibo privado DEFERRED_NOT_AUTHORIZED; cuatro externos previos al claim y construcción protegida one-use como quinto antes del recibo conservados. Claim no es su propia precondición; tras admisión completa y antes de paths/spawn. E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch ni conceden retry gratuito.

I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. Sin SOURCE_CAPACITY_VERIFIED/certificado activo, ejecución autorizada o cambios de cuotas/reservas/capture_inputs/bindings activos/autoridad/destinos.

## Validación y publicación

```text
python3 docs/validation/D5-I328-audit.py
PASS_STATIC_SOURCE_ONLY_IPD04_CHANNEL_ENDPOINT_UNIQUENESS_CUSTODY_CONSTRAINT_REENTRY_REVIEW_NO_GENUINE_GRANT_OR_ADMISSION
```

Control propio separado: 28 criterios, 104 mutaciones rechazadas, 1445 pins contra blobs Git de la base y 1130 archivos publicados preservados. Contrasta acción/unidad/fuentes/pointers, ambas dependencias, ocho fichas/cláusulas, guías/inventario/disposiciones/estado, fuente legible y payload bruto. No importa/ejecuta auditorías históricas ni reproduce el generador exacto I327. No es evaluación genuina de identidad/unicidad/custodia/facultad/restricciones/suficiencia o aceptación independiente.

Publicación global mantiene exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I328. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios stdlib JSON/Git/hash/texto/mutaciones e higiene de publicación. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/cualificación/E06, codec/crypto positivos/firma/keygen/enrollment, probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin inspección/limpieza de dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por revisión IPD04/dependencias/cobertura/reentrada/inventario/restricciones/fuentes/pins/preservación/controles, sin PR solicitado. Se conserva main de la cadena documental autorizada. Rollback limitado a retirar exactamente:

- `docs/design/D5-I328-I327-IPD04-CHANNEL-ENDPOINTS-CUSTODIAN-REENTRY-REVIEW.md`
- `docs/validation/D5-I328-I327-source-reconstruction.json`
- `docs/validation/D5-I328-I327-documentary-review.json`
- `docs/validation/D5-I328-audit.py`
- `docs/validation/D5-I328-integrity.json`

Commit y push publican esta revisión; no seleccionan canal/custodio/endpoints, obtienen fuentes/facultad/review/decisión genuinas, autorizan consulta/contacto/entrega o cierran IPD04/IP01/DB01/D5. La próxima aportación útil sigue siendo contexto/referencia/custodio/gap legítimos bajo base propia, sin aprobación previa añadida.
