# Inventario de dashboards, reportes y presentaciones de Sales Academy

Fecha de auditoría: 2026-08-13

## Resumen ejecutivo

Se revisaron proyectos locales bajo `/Users/newproject/Documents/GitHub`, documentos y descargas; se contrastaron sesiones históricas y Google Drive. El activo que mejor coincide con “el dashboard para presentar casos de uso o flujos” es:

`/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-inventory/flows-dashboard.html`

Título interno: **VCSA Flow Dashboard**.

Verificación visual: confirmada. Contiene 7 flujos principales, 14 subflujos declarados, 40 pantallas y estados de madurez. Los 7 flujos son Entry & Access, Learning Core, Community & Live, Performance & Planning, Leadership & Teams, Admin & Content Ops y White-label Builder.

Existe un segundo candidato muy relevante, orientado más a presentación comercial que a documentación técnica:

`/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-showcase/index.html`

Título interno: **VCSA Showcase | Screenshots y Casos de Uso**.

Verificación visual: confirmada. Expone 5 casos de uso explícitos: nuevo rep, pre-tour readiness, Coach AI táctico, post-tour debrief y manager visibility.

## Criterios de estado

- Confirmado: archivo existente e inspeccionado.
- Recuperado/histórico: activo restaurado o con nomenclatura VCSA anterior; requiere actualización antes de uso externo.
- Propuesta: contiene hipótesis, escenarios o métricas no aprobadas como oferta vigente.
- Duplicado: copia idéntica de otro archivo.
- Referencia histórica no localizada: documentada en sesiones previas, pero ausente en el filesystem actual.

## A. Dashboards y experiencias HTML locales

| Prioridad | Activo | Propósito | Ruta | Estado | Recomendación |
|---|---|---|---|---|---|
| 1 | VCSA Flow Dashboard | Mapa navegable de flujos, subflujos, pantallas, rutas, fuentes, APIs y madurez | `/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-inventory/flows-dashboard.html` | Confirmado; recuperado; visualmente verificado | Es el dashboard buscado con mayor confianza. Renombrar públicamente a Sales Academy y revisar nomenclatura antes de compartir. |
| 2 | VCSA Showcase | Presentación visual del producto con screenshots y 5 casos de uso explícitos | `/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-showcase/index.html` | Confirmado; recuperado; visualmente verificado | Mejor opción para una demo comercial. Traducir UI/copy mixto y sustituir VCSA por Sales Academy. |
| 3 | Investor Dashboard | Simulación ejecutiva de inversión, capital, runway, pilotos, MRR y pipeline | `/Users/newproject/Documents/GitHub/vcsAcademy/dashboard/index.html` | Confirmado; propuesta; visualmente verificado | No es el dashboard de flujos. No usar cifras como oferta o hechos sin aprobación. |
| 4 | Investor Experience Pro | Variante visual avanzada del dashboard para inversión | `/Users/newproject/Documents/GitHub/vcsAcademy/dashboard/pro/index.html` | Confirmado; propuesta | Mantener como material de fundraising, separado del demo de producto. |
| 5 | MVP Control Center | Centro de control del estado del MVP y activos recuperados | `/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-inventory/mvp-control-center.html` | Confirmado; recuperado/interno | Útil para operación e inventario; no presentarlo como producto al cliente sin depuración. |
| 6 | Investment Proposal HTML | Propuesta de inversión interactiva VCSA | `/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-showcase/proposal.html` | Confirmado; recuperado; histórico | Actualizar marca, supuestos y claims antes de uso. |

## B. Presentaciones locales

| Activo | Formato | Propósito | Ruta | Estado | Duplicados/recomendación |
|---|---|---|---|---|---|
| Sales Academy Investor Deck | PPTX, 16 slides | Tesis, problema, solución, inversión, roadmap, GTM, arquitectura y riesgos | `/Users/newproject/Documents/GitHub/vcsAcademy/outputs/sales-academy-investor-deck.pptx` | Confirmado; propuesta | Copia exacta en `/Users/newproject/Downloads/sales-academy-investor-deck.pptx`; SHA-256 idéntico. Conservar la copia del proyecto. |
| Sales Academy Investor Deck Pro | PPTX, 15 slides | Versión más visual y bilingüe para inversión | `/Users/newproject/Documents/GitHub/vcsAcademy/outputs/sales-academy-investor-deck-pro.pptx` | Confirmado; propuesta | Copia exacta en `/Users/newproject/Downloads/sales-academy-investor-deck-pro.pptx`; conservar la copia del proyecto. |
| Presentación al Cliente VCSA MVP | Markdown | Guion completo para presentación del MVP, implementación y Q&A | `/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-showcase/CLIENT_PRESENTATION.md` | Confirmado; recuperado/histórico | Contiene marca antigua y posibles placeholders/claims históricos; requiere normalización. |
| Paquete histórico presentación/dashboard/demo | Markdown de referencia | Especificación histórica del paquete solicitado | `/Users/newproject/hermes-transfer-p2p-20260705_222253/stage/skills/productivity/sales-collateral-production/references/sales-academy-presentation-dashboard-demo-pack.md` | Confirmado; referencia histórica | No es el entregable final; sirve para reconstruir intención y criterios. |
| Propuesta Club Vacacional | PDF + HTML | Propuesta premium negro/dorado de aproximadamente 10 páginas | Rutas históricas: `/Users/newproject/Documents/GitHub/vcsAcademy/Sales_Academy_Propuesta_Club_Vacacional.pdf` y `.html` | Referencia histórica no localizada | La sesión del 2026-05-09 confirmó su creación, pero los archivos ya no existen en la ruta reportada. Buscar/restaurar desde respaldo si se necesitan. |

Nota: los decks de inversión contienen cifras y escenarios como `$500k`, pilotos, clientes pagados y MRR. Deben tratarse como propuesta de trabajo, no como hechos, precios u oferta vigente.

## C. Reportes, informes e inventarios locales

| Activo | Propósito | Ruta | Estado | Recomendación |
|---|---|---|---|---|
| Análisis completo del sistema VCSA | Diagnóstico técnico y problemas de configuración | `/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-inventory/ANALISIS_COMPLETO_SISTEMA.md` | Confirmado; histórico | Mantener interno; validar cada problema contra el estado actual antes de actuar. |
| Navigation Dashboard | Documentación de biblioteca/navegación interactiva | `/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-inventory/NAVIGATION_DASHBOARD.md` | Confirmado; recuperado | Complemento documental del control center. |
| Web Modules and Links | Inventario de módulos web/API y enlaces | `/Users/newproject/Documents/GitHub/vcsAcademy/recovered-vcsa-inventory/WEB_MODULES_AND_LINKS.md` | Confirmado; recuperado | Fuente técnica principal del Flow Dashboard. |
| Knowledge Base de Sales Academy | Fuente de verdad vigente, producto, ventas, marca, decisiones y fuentes | `/Users/newproject/Documents/GitHub/vcsAcademy/knowledge-base/` | Confirmado; vigente | Usar como referencia canónica antes de actualizar activos históricos. |

## D. Activos relevantes en Google Drive

### 1. Reportes técnicos

Carpeta:

https://drive.google.com/drive/folders/1QHVlwIRRUS3uaT5nmc9z8EV4slJGrRMR

Contiene tres formatos del mismo reporte:

| Nombre | Formato | Enlace | Estado |
|---|---|---|---|
| Reporte_Tutor_Omni_Sales_Academy_2026_Roger.pdf | PDF | https://drive.google.com/file/d/1JNoDv3gza1cg4VUm_UvX58jhmlLoAEVY/view?usp=drivesdk | Confirmado; versión de distribución |
| Reporte_Tutor_Omni_Sales_Academy_2026_Roger.html | HTML | https://drive.google.com/file/d/10vNreyKs8DCDJxDeeZkAmaUQH__x_nqp/view?usp=drivesdk | Confirmado; versión editable/renderizable |
| Reporte_Tutor_Omni_Sales_Academy_2026_Roger.md | Markdown | https://drive.google.com/file/d/1338rRO_oT4osi7yuwY5IE4ob-fPhOU9o/view?usp=drivesdk | Confirmado; fuente editable |

Los tres son variantes del mismo informe, no tres reportes independientes.

### 2. Propuestas y planes en Drive

| Nombre | Formato | Enlace | Estado/recomendación |
|---|---|---|---|
| propuesta_minimalista_sales_academy.pdf | PDF | https://drive.google.com/file/d/1e_Yl3IAKMsdR42VMoUsyanGltfjRhwxo/view?usp=drivesdk | Confirmado; propuesta histórica. Revisar oferta, precios y marca antes de compartir. |
| 07_business_plan_master_sales_academy (3).pdf | PDF | https://drive.google.com/file/d/1shrEz9Xx2PKEjAnFHk3ATwfn2AndUnZQ/view?usp=drivesdk | Confirmado; plan maestro histórico. No asumir vigencia de pricing o paquetes. |
| Sales Academy - Lista de Clientes Potenciales - Actualizada | Google Sheet | https://docs.google.com/spreadsheets/d/12ZwrEITOmi9K48SnOB-bdl--34cUcUQVCpnBb-h0qp0/edit?usp=drivesdk | Confirmado; tracker operativo, no dashboard de producto. |

### 3. Inventarios/reportes de producción en Drive

| Nombre | Formato | Enlace | Estado |
|---|---|---|---|
| SalesAcademy_Production_Hub_Drive_Index.json | JSON | https://drive.google.com/file/d/1rX3zdb1jcWdzpWKIAnt2fzTJ6wyAKbLq/view?usp=drivesdk | Índice técnico de producción |
| SalesAcademy_Production_Hub_README.txt | TXT | https://drive.google.com/file/d/1EW-27DgrnoVgi67elLbej1TMqo0TToec/view?usp=drivesdk | Guía del hub de producción |
| SalesAcademy_dolor_rough_v2_report.json | JSON | https://drive.google.com/file/d/1gqtij8mRsdMxLGdsH3ebwZl37Qmtx747/view?usp=drivesdk | Reporte QA/técnico de video |
| SalesAcademy_dolor_rough_v3_report.json | JSON | https://drive.google.com/file/d/177MKHnMgZqNcE34ZH9ALa9_xEQn17KKv/view?usp=drivesdk | Reporte QA/técnico de video |
| Sales_Academy_Numbered_Video_Library_By_Use_Case.csv | CSV | https://drive.google.com/file/d/1a31fRx-LiNDfG929pT8GY6u2CsT9KXpd/view?usp=drivesdk | Inventario de videos por caso de uso; útil como índice de activos, no como dashboard de producto |

### 4. Base de conocimiento en Drive

Carpeta vigente:

https://drive.google.com/drive/folders/18Cw7qQWnTcTgX27H6UZX8NiyUGbaZQOU

Contiene la fuente de verdad, producto/negocio, ventas/coaching/operación, marca/contenido/medios, decisiones abiertas, registro de fuentes, glosario, README y manifiestos. Es la referencia canónica para normalizar activos recuperados.

## E. Candidatos comparados

| Candidato | Casos de uso explícitos | Flujos/subflujos | Orientación | Veredicto |
|---|---:|---:|---|---|
| VCSA Flow Dashboard | 7 recorridos funcionales | Sí; 7 flujos, 14 subflujos declarados, 40 pantallas | Producto + arquitectura + operación | Coincidencia principal con “dashboard de flujos”. |
| VCSA Showcase | 5 casos de uso nombrados | Narrativa secuencial, no arquitectura exhaustiva | Demo comercial y visual | Coincidencia principal con “presentar casos de uso”. |
| Investor Dashboard | No | Solo pipeline comercial agregado | Inversión y validación de mercado | No es el solicitado. |
| MVP Control Center | Parcialmente | Estado de módulos/activos | Operación interna | Complementario, no principal. |

## F. Duplicados y limpieza recomendada

1. Las dos copias en Downloads de los investor decks son idénticas a las copias de `vcsAcademy/outputs` según SHA-256. Mantener como canónicas las del proyecto y eliminar las de Downloads solo con aprobación.
2. El reporte Tutor Omni existe en PDF, HTML y Markdown. Son formatos complementarios de un único contenido.
3. Los activos recuperados usan “VCSA” y, en algunos casos, “Vacation Club Sales Academy”. Para uso comercial nuevo, migrar a “Sales Academy”.
4. Separar tres bibliotecas para evitar confusión:
   - Demo comercial: Showcase.
   - Documentación funcional/técnica: Flow Dashboard + inventarios.
   - Fundraising: Investor Dashboard + decks.
5. No publicar ni compartir externamente métricas, pricing, retorno, términos de inversión, claims o condiciones de piloto sin revisión humana.

## Recomendación final

Para una presentación inmediata de Sales Academy:

1. Abrir el **VCSA Showcase** para contar los 5 casos de uso con producto visual.
2. Abrir el **VCSA Flow Dashboard** como anexo para demostrar profundidad, flujos y trazabilidad técnica.
3. No usar el Investor Dashboard durante una demo de casos de uso salvo que la audiencia sea inversionista.
4. Crear una versión consolidada y actualizada con marca Sales Academy que enlace Showcase, Flow Dashboard y documentación canónica.

## Alcance y limitaciones de la auditoría

- Se escanearon rutas locales de proyectos, Documents y Downloads por nombres y contenido relacionados con Sales Academy/VCSA y tipos de entregable.
- Se consultaron sesiones históricas para recuperar entregables reportados previamente.
- Se consultó Google Drive por términos de producto, dashboard, propuesta, reporte, informe, presentación y plan.
- Drive contiene muchos falsos positivos por búsqueda de texto completo; este inventario conserva solo los activos directamente relacionados y verificables.
- No se borró, movió ni publicó ningún archivo.
