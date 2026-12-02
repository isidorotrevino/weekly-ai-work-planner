# I326 — Revisión IPD03: destinatarios canónicos, contacto y reentrada

**Sin defecto documental nuevo encontrado; IPD03 sigue pendiente y se mantiene la no admisión.** I325 conserva la separación entre identidad, función legítima de contexto/custodia y facultad propia de contacto. No identifica destinatarios, aprueba roster o autoriza contacto. La primera pista legítima puede preceder la aprobación DB01/IPD; IPD01/IP01/DB01 pendientes, IP02 sin iniciar y SD01 activo.

Fecha documental: 2026-12-02, Europe/Madrid. Base: `042aa53fdebd96ab1251be0314d1467e20a24607`. Metadato de revisión, sin acreditar vigencia o recepción.

Se contrasta [I325](D5-I325-IPD03-RECIPIENTS-CONTACT-EVIDENCE.md) con la acción IPD03 de [I319](D5-I319-IPD-GENUINE-EVIDENCE-PLAN.md), la unidad original I291 y antecedentes [I297](D5-I297-IPD03-CANONICAL-RECIPIENTS-CONTACT-LEGITIMACY.md)/I298. Se conservan las fronteras de emisor I321/I322 y continuidad de [I324](D5-I324-I323-IPD02-OPERATOR-ELIGIBILITY-REENTRY-REVIEW.md). La [reconstrucción separada](../validation/D5-I326-I325-source-reconstruction.json) fija fuentes y 28 criterios; el [dictamen estructurado](../validation/D5-I326-I325-documentary-review.json) registra resultados y 96 mutaciones rechazadas. El [sello](../validation/D5-I326-integrity.json) conserva los históricos.

## Acción, dependencia y cobertura

Acción I319 y unidad/requisito I291 íntegros por hash/pointer. Dependencia material exactamente IPD01: acción/material del emisor y referencias I321/I322 con subject coherente, sin fuente/cadena genuina o correspondencia de contacto revisada atribuidas a esos documentos. Los campos reales de cadena/facultad y review de correspondencia siguen null; aprobación previa IPD01/IPD09 para pista o preparación vacía=false. I297/I298 son bases documentales, sin sustitución o aprobación genuina.

| Cobertura | Frontera conservada |
|---|---|
| R01 humano/aliases | Lista finita suministrada de claims canónicos/aliases completos y ambigüedades, distinta de cuentas de servicio; Git/cuenta/string/clave/título/endpoint no identifica humano o legitima contacto, sin fusión de aliases por coincidencias |
| R02 contexto/custodia | Fuentes existentes de conocimiento legítimo del contexto o custodia de registros relevantes por candidato; función no es appointment EA01/R06/R08 o aceptación, ni requisito de roles finales para aportar pista |
| R03 facultad/IPD01 | Fuente/cadena/provenance/cláusulas genuinas de contacto IP01 y límites propios del emisor, o gap. Identidad o disponibilidad de registro no autoriza contacto/acceso privado, sin lookup/contacto/fetch para completar legitimidad |
| R04 scope/canal/payload | Mapping finito propuesto humano/función/contacto/scope y payload exacto; IPD04 conserva evidencia de canal/endpoints/custodio, IPD09 aprueba destinatarios/canal/payload conjuntamente sin grant anterior para preparar mapping |
| R05 inventario/ambigüedades | Candidatos/fuentes realmente suministrados, aliases/conflictos/gaps/límites originales. Lista recibida vacía no es ausencia externa o roster aprobado; sin nombres/digests/conteos únicos predictivos, dedup por string o regla general de personas distintas |
| R06 vigencia/revocación | Fuentes genuinas de identidad/función/contacto/scope/currentness/revocación coherentes con IPD01; sin fecha host/hash/afirmación nueva, plazo inventado, polling/probes o freshness supuesta |
| R07 disponibilidad/custodia | Originales/locators/cuerpos/bytes/digests alegados/provider/custodio/base propia de acceso/antecedentes/desconocimientos; integridad distinta de autenticidad/humano canónico/facultad/currentness/aceptación, sin crypto o publicación privada automática |
| R08 review propia | Review genuina competente bajo facultad propia de mappings finitos humano/aliases/función/fuentes/contacto/IPD01/scope/currentness y razones/cuerpo/provenance. Asistente/PASS no sustituye review o aceptación R08; aprobación final IPD09 |

Ocho IDs/topics/fuentes exactos y material/fronteras históricos íntegros. Todos los actual_material_received/actual_genuine_own_review null y provided/verified=false. R01–R08 son etiquetas locales de cobertura, no nombramientos de roles, nuevos bindings/gates o inventario genuino completo. Se revisa I325 y su continuidad, sin ejecutar auditorías históricas o afirmar nueva review semántica completa de I297/I298.

## Reentrada y legitimidad de contacto

La primera aportación útil sigue siendo contexto existente de proyecto/organización y referencia preexistente de mandato/delegación/appointment/gobernanza o función de custodio legítimo, con provenance y base propia conocida de lectura/suministro/custodia, o gap concreto. Puede ser pista no verificada antes de DB01/IPD/solicitud aprobados, sin emisor identificado o prueba final completa. No se exige appointment EA01/R06/R08, formulario, nominación, aprobación de blancos o fase nueva. Los cinco campos de contexto no sustituyen los cinco grupos genuinos DB01/full A01.

Identidad humana, función de contexto/custodia y facultad de contacto se revisan por fuentes propias; ninguna se infiere automáticamente de las otras. Una referencia o descripción de acceso no es fuente recibida ni permiso de consulta externa/contacto/fetch/acceso privado/verificación adicional. Esa ruta exige autoridad independiente exacta propia de actor/fuente/canal/finalidad/datos/costes/acceso, no el grant faltante; sin ella se detiene. No se buscan destinatarios/directorios/endpoints ni contactan desconocidos.

La respuesta previa de autoridad todavía no identificada es nota conversacional. Inventario externo desconocido/null no es cero, respuesta UNKNOWN/NOT_AVAILABLE, ausencia global o inviabilidad demostrada. No se inventan humano, alias, fuente, cuerpo, calendario, razón humana o conteo único. Tampoco se fusionan aliases o infiere persona por igualdad de string/cuenta/endpoint. Nueva gobernanza sería prospectiva separada, sin autoridad retroactiva.

## Guías e inventario vacíos

Guía de fuentes I319 exacta: nueve campos null y registro creado/recibido/verificado/aceptado=false. Guía destinatario-contacto: diez campos null para humano/aliases/ambigüedades, función contexto/custodia, cuerpo/cadena o gap, cláusula/IPD01/scope, mapping finito/fuentes/duplicados no resueltos, vigencia, provenance/custodia/acceso, bytes/digest/claims de autenticidad, afectados/cambios y review propia. Registro creado/recibido/verificado/aceptado=false y opcionalidad=true.

Son guías opcionales de conservación, no schema operacional, recepción, intake obligatorio, roster aprobado o gate/lote/RT/protocolo/fase de aceptación. Una decisión positiva sigue exigiendo todos los cuerpos/antecedentes/cadena/identidad/función/facultad/scope/currentness/restricciones realmente necesarios y review competente genuina propia. Opcionalidad no dispensa suficiencia. Claims brutos/digest suministrado, eventual recálculo autorizado y claims canónicos/encoding/firma separados, sin codec/crypto/firma/keygen o verificación operacional.

Inventario de contacto conserva dos listas vacías de candidatos y mappings. Lista aprobada, inventario/conteo externo y review genuina null, contacto concedido=false y prohibición de inferencias de aliases/personas desde strings/cuentas/endpoints=true. Lista finita propuesta no es lista aprobada; una lista recibida vacía no demuestra inexistencia externa.

Las cuatro disposiciones I319 permanecen exactas, performed=false/actual_result=null: conservar pista/gap bajo base propia como no verificados; mantener pendiente/no grant/no send/SD01 ante faltante exigible; sólo actor genuino decide suficiencia/IPD09 conjuntamente; conservar originales e invalidar A01–A08 afectados ante cambios antes de avanzar con review/decisión nueva. No son decisiones genuinas del asistente de rechazo/defer/concesión o nuevas fases. IPD09 puede aprobar destinatarios/canal/payload conjuntamente sin grant anterior de sí mismo, flags satisfechos o evento futuro previo.

## Estado y continuidad

Contexto/humanos-aliases/cuerpos de contexto-custodia-contacto/provider-custodio-provenance/acceso/identidad-función-facultad-scope-currentness verificados/reviewer-cuerpo/inventario externo reales null; cuatro listas reales de fuentes/reviews/decisiones/gaps-cambios vacías. IPD03_satisfied/IPD03_completed/I319_action_performed/IPD09_grant/envíos/IP01_completed/IP02_started=false; otros satisfechos/intentos cero y SD01 activo. No recepción/verificación de fuentes o trabajo material genuino I319/I291 declarado realizado/completado. Mismo asistente/revisión/PASS no acredita independencia de actor, review competente genuina o aceptación R08.

Diecisiete secciones heredadas/estado negativo I319 exactos, 33 controles, dieciocho fronteras críticas y catorce exclusiones/preparadores intactos. IPD03 no satisface IPD01/otros IPD/DB01–DB12/autoridad EA/RT01/full A01 ni habilita RQ02. RT02–RT05/doce criterios/tres entregables/tres salidas y decisiones genuinas R06/R08 siguen exigidos. Sin nominación/enrollment EA, adopción de scope/intake/verificación/aceptación, W02 aceptado/roster futuro/CE10 como dependencia inversa o separación general nueva R01/R02.

Payload I289 intacto: nota UTF-8/LF 2505 bytes y ocho archivos completos 839704, total bruto 842209 contando repeticiones. Se contrastan hashes/bytes exactos; sin añadir I325/I326, revisiones recientes, extractos/exportación/dedup/compresión/fragmentación/transcodificación o ruta nueva. Disponibilidad no prueba transporte/envelope/encoding/expansión, Readers/capacidad/CPU/servicio900. IPD11 regla/facultad/scope propios previos siguen exigidos; outcome/recibo/ID-tiempo/retorno futuros sólo después de entrega separadamente autorizada y realizada, sin gap previo/requisito nuevo del primer grant/entrada/prelaunch.

Acción explícita separada genuinamente autorizada antes de dispatch sigue exigida, sin envío automático tras recopilar/revisar/decidir/anotar. Una tentativa por endpoint único explícitamente aprobado en lista finita y sólo payload exacto no concede la tentativa. Incertidumbre/parcial/fallo/expiración/conflicto exige decisión nueva exacta antes de otra acción, sin éxito/no entrega/reset presumidos, replay/retry/followup/forward/fetch gratis o garantía intrínseca de transporte/atomicidad/durabilidad/ledger. Acuse no es autoridad/autenticidad/recibo operacional/intake/contexto verificado/aceptación.

Cambios de fuente/actor/cuerpo/scope/epoch/política/validez conservan originales/desconocimientos/supuestos/dependencias e invalidan A01–A08 afectados antes de avanzar con refijación/review/decisión nuevas. Sin sobrescritura/supersession/transferencia automática de prueba/aprobación/aceptación/rebind. Material privado futuro exige facultad propia de custodia/revisión de contenido/publicación; sin auto-commit, credenciales/cuerpos privados/conversaciones/logs publicados o backend/Reader input/ledger/custodia intrínseca nuevos.

Ambos Readers/costes globales/freshness/identidad/crypto/IO/copias/registro-ledger/recibos/salidas duales/limpieza/caps/guards/outputs/cuotas/reservas intactos, sin inputs/trabajo gratis o fit/CPU/900 probados. CE12/recibo privado DEFERRED_NOT_AUTHORIZED; cuatro externos previos al claim y construcción protegida one-use como quinto antes del recibo conservados. Claim no es su propia precondición; tras admisión completa y antes de paths/spawn. E06/Q/root/claim/spawn/recibo no se añaden a entrada/prelaunch ni conceden retry gratuito.

I122 IMPLEMENTED_NOT_ADMITTED, CP07 falso, atomicidad correlacionada sin verificar, componentes/E06 NOT_RUN, PJC115-R2 sin habilitar, D5/H07 abiertos e IR03 NOT_READY. Doce IPD, A01–A08, treinta gates y E01–E05 pendientes. Sin SOURCE_CAPACITY_VERIFIED/certificado activo, ejecución autorizada o cambios de cuotas/reservas/capture_inputs/bindings activos/autoridad/destinos.

## Validación y publicación

```text
python3 docs/validation/D5-I326-audit.py
PASS_STATIC_SOURCE_ONLY_IPD03_CANONICAL_RECIPIENTS_CONTACT_REENTRY_REVIEW_NO_GENUINE_RECEIPT_GRANT_OR_ADMISSION
```

Control propio separado: 28 criterios, 96 mutaciones rechazadas, 1435 pins contra blobs Git de la base y 1120 archivos publicados preservados. Contrasta acción/unidad/fuentes/pointers, dependencia IPD01, ocho fichas/cláusulas, guías/inventario/disposiciones/estado, fuente legible y payload bruto. No importa/ejecuta auditorías históricas ni reproduce el generador exacto I325. No es evaluación genuina de identidad/contacto/facultad/suficiencia o aceptación independiente.

Publicación global mantiene exit 1 y los mismos 37 avisos históricos; cero patrones configurados nuevos en los cinco archivos I326. No es PASS global ni escáner exhaustivo de secretos. Históricos intactos; revisar diff preparado antes de publicar.

Harness de runtime: **N/A**. Sólo controles documentales propios stdlib JSON/Git/hash/texto/mutaciones e higiene de publicación. Sin importar/compilar/ejecutar producto/componentes, discovery/tests/build/benchmark/cualificación/E06, codec/crypto positivos/firma/keygen/enrollment, probes de plataforma/reloj/CPU/IO/ledger/procesos/endpoints/replay/crash/restart, contacto/fetch/servicios/acceso privado o provisión/configuración. Sin inspección/limpieza de dev/run_data/D4 o reanudación I86/I89/I92.

Unidad documental única; exceso de 400 líneas declarado por revisión IPD03/dependencia/cobertura/reentrada/inventario/fuentes/pins/preservación/controles, sin PR solicitado. Se conserva main de la cadena documental autorizada. Rollback limitado a retirar exactamente:

- `docs/design/D5-I326-I325-IPD03-RECIPIENTS-CONTACT-REENTRY-REVIEW.md`
- `docs/validation/D5-I326-I325-source-reconstruction.json`
- `docs/validation/D5-I326-I325-documentary-review.json`
- `docs/validation/D5-I326-audit.py`
- `docs/validation/D5-I326-integrity.json`

Commit y push publican esta revisión; no identifican/nombran destinatarios, obtienen fuentes/facultad/review/decisión genuinas, autorizan consulta/contacto/entrega o cierran IPD03/IP01/DB01/D5. La próxima aportación útil sigue siendo contexto/referencia/custodio/gap legítimos bajo base propia, sin aprobación previa añadida.
