# Sales Academy — síntesis durable de producto y negocio

> **Propósito:** base de conocimiento consolidada para producto, posicionamiento, customer journey, paquetes, implementación, Smart Agent, Smart GoalSheet, Training Roadmap y white-label.
>
> **Leyenda:**
> - **Confirmado:** respaldado por reglas estables, documentación actual del producto o decisiones reiteradas.
> - **Propuesta de trabajo:** marco útil planteado, pero no aprobado todavía como alcance contractual o especificación final.
> - **Por resolver:** decisión pendiente; no debe presentarse como compromiso.

## 1. Reglas de marca y lenguaje

### Confirmado

- Nombre público: **Sales Academy**.
- Idioma predeterminado para materiales y conversaciones visibles al cliente: **español**.
- Usar **plataforma**, no “app”, en comunicación comercial.
- Usar **rep** o **representante**, no “comercial”.
- Los nombres oficiales de interfaz pueden permanecer en inglés: **Smart Agent**, **Smart GoalSheet** y **Training Roadmap**.
- Tono: premium, claro, directo y humano; evitar exageraciones y promesas baratas.
- Sales Academy no debe describirse como un LMS genérico, un chatbot ni una herramienta de generación de leads.

### Propuesta de trabajo

- Identidad visual premium basada en negro, dorado, blanco y charcoal.
- Líneas de posicionamiento usadas o propuestas:
  - “Train faster. Coach smarter. Sell better.”
  - “Menos multitarea para las personas. Más flow para el equipo.”
  - “Deja que los agentes hagan la multitarea. Tú, quédate en el flow.”

### Por resolver

- Arquitectura de marca definitiva entre el nombre Sales Academy y marcas heredadas como VCSA.
- Tagline oficial único.
- Alcance exacto de materiales bilingües.

## 2. Definición y posicionamiento del producto

### Confirmado

Sales Academy es una **plataforma B2B de entrenamiento, coaching, organización del conocimiento y desempeño comercial**, centrada en un Smart Agent. Convierte el proceso, los recursos, los scripts, las objeciones, la cultura y las mejores prácticas de una empresa en un sistema estructurado que ayuda a entrenar, guiar y medir a sus representantes.

La promesa durable se expresa en tres niveles:

- **Representantes:** mejor preparación, práctica y acceso al conocimiento sin depender siempre de la disponibilidad de un manager.
- **Líderes:** mayor visibilidad sobre progreso, necesidades de coaching y puntos de falla.
- **Organización:** conocimiento interno convertido en un sistema más consistente, medible y escalable.

Sales Academy apoya a los líderes; **no los reemplaza**. El resultado comercial debe presentarse como consecuencia potencial de mejor preparación y ejecución, nunca como garantía.

En clubes vacacionales, marketing y ventas son divisiones distintas: marketing lleva al cliente a la presentación; el rep convierte la oportunidad recibida. El desempeño del rep se evalúa por la calidad y control de la presentación, diagnóstico, transición de regalo a valor, manejo de objeciones, intento de cierre y recuperación del no-sale, no por prospección.

### Propuesta de trabajo

- Categoría ampliada: un ecosistema híbrido donde la plataforma organiza estructura y medición, mientras los agentes ayudan a ejecutar, buscar, practicar, resumir y dar seguimiento.
- Metáfora útil: **la plataforma es el mapa; el agente ayuda a recorrerlo**.
- Posicionamiento sugerido: “Sales Academy combina una plataforma estructurada con agentes inteligentes para que los equipos de ventas trabajen con más enfoque, menos saturación y mejor ejecución.”
- Mercados inicialmente considerados: clubes vacacionales, resorts, hospitalidad, bienes raíces, call centers, equipos high-ticket y organizaciones con procesos de venta repetibles.

### Por resolver

- Categoría comercial final: sales enablement, academia inteligente, plataforma de desempeño o ecosistema de agentes.
- Segmento inicial definitivo fuera de clubes vacacionales.
- Claims cuantitativos y métricas de ROI que podrán utilizarse después de validación real.

## 3. Componentes del producto

### Confirmado: MVP documentado

La documentación del MVP actual describe cuatro áreas:

1. **Smart Agent / Agente de Sales Academy:** asistente conversacional y punto de entrada central.
2. **SmartBook:** goal sheet diario con métricas y notas.
3. **Biblioteca:** recursos de entrenamiento como cursos, entrenamientos, scripts, videos, PDF y ebooks.
4. **Coaching:** sesiones en vivo, roleplays, Q&A, masterclasses y eventos.

Capacidades documentadas del MVP:

- Inicio de sesión con Google.
- Home con avatar, estadísticas y acceso a módulos.
- Chat en español con historial multi-turn.
- SmartBook con datos guardados localmente en el dispositivo.
- Biblioteca y agenda de coaching alimentadas desde backend.
- Diseño responsive.

Limitaciones confirmadas del MVP:

- SmartBook no sincroniza todavía con backend.
- No existe interfaz administrativa dedicada; ciertas operaciones se realizan por API.
- Roles avanzados, analytics históricos, CRM, calendarios y notificaciones figuran como roadmap, no como funciones confirmadas.

### Propuesta de trabajo: arquitectura objetivo

Una narrativa de cinco capas:

1. **Base de plataforma:** login, roles, dashboards, módulos, GoalSheet, roleplay y analytics.
2. **Base de conocimiento:** procesos, scripts, documentos, videos, objeciones, cultura y prácticas de top producers.
3. **Smart Agent:** asistencia contextual según usuario, rol, progreso, metas e información de la empresa.
4. **Agentes especializados:** Training, Roleplay, Follow-up, Manager, Knowledge y Goal Agent.
5. **Flow layer:** recomendaciones y próximos pasos que reducen la coordinación mental del usuario.

### Por resolver

- Nomenclatura final entre **SmartBook** y **Smart GoalSheet**. La documentación técnica actual usa SmartBook; la comunicación comercial estable usa Smart GoalSheet.
- Alcance y prioridad de agentes especializados.
- Arquitectura final de roles, permisos, tenancy, analytics e integraciones.
- Qué funciones son núcleo, add-ons o exclusivas de paquetes superiores.

## 4. Smart Agent

### Confirmado

El Smart Agent se posiciona como un **coach y asistente comercial con IA entrenado en la operación del cliente**, no como IA genérica. Puede aprender de:

- Procesos y metodología de ventas.
- Scripts y objeciones.
- Materiales de entrenamiento.
- Cultura y políticas autorizadas.
- Métodos de top producers.
- Casos, documentos, videos y conocimiento interno aprobado.

Usos durables:

- Responder preguntas sobre procesos y materiales.
- Recomendar recursos, scripts, videos o sesiones.
- Crear drills, roleplays, checklists y apoyo práctico basado en la operación real.
- Ayudar a preparar una presentación o practicar una objeción.
- Reforzar consistencia cuando managers no están disponibles.
- Ayudar al líder a estandarizar coaching y entrenamiento.

La comparación correcta es con **ChatGPT o IA genérica**, no con “chatbot”: la diferencia es el contexto específico del cliente, sus permisos, su metodología y su conocimiento autorizado.

### Propuesta de trabajo

- Conectar el Smart Agent con progreso, metas, módulos, historial de roleplays y score individual.
- Dar feedback casi en tiempo real, recomendar la siguiente práctica y resumir gaps al manager.
- Convertir materiales cargados en módulos, quizzes, scripts y contenido localizable.
- Desarrollar una familia de agentes especializados coordinados por un agente principal.

### Por resolver

- Fuentes exactas que podrá ingerir en producción y flujo de aprobación de contenido.
- Límites de acceso por rol, retención de conversaciones y controles de privacidad.
- Modelo de scoring, guardrails, trazabilidad y revisión humana.
- Funciones incluidas por paquete y posible add-on de IA.
- SLA, disponibilidad y lenguaje contractual sobre respuestas del agente.

## 5. Smart GoalSheet

### Confirmado

El concepto durable de Smart GoalSheet conecta metas y actividad diaria con ejecución, seguimiento y coaching.

El MVP equivalente, llamado **SmartBook** en la documentación técnica, registra:

- Parejas calificadas.
- Parejas en queue/cola.
- Ventas realizadas.
- Meta diaria.
- Progreso diario.
- Notas de seguimiento.

Calcula progreso, guarda datos localmente y alimenta estadísticas del home. En el MVP actual no existe sincronización con backend ni visibilidad gerencial histórica confirmada.

### Propuesta de trabajo

Ampliar el Smart GoalSheet para registrar:

- Objetivos diarios o por presentación.
- Asignaciones de entrenamiento.
- Acciones de seguimiento.
- Compromisos personales y áreas de mejora.
- Notas de coaching.

Para managers, se ha propuesto visibilidad de cumplimiento, actividad, tendencias, necesidades de apoyo y conversaciones pendientes.

### Por resolver

- Nombre final en producto: SmartBook o Smart GoalSheet.
- Campos estándar frente a campos configurables por cliente.
- Sincronización, historial, métricas, permisos y edición por managers.
- Relación entre metas, score, roleplays, Training Roadmap y resultados reales.
- Integraciones con CRM, hojas de producción o dashboards externos.

## 6. Training Roadmap

### Confirmado

Training Roadmap es el nombre oficial de una ruta estructurada de aprendizaje y preparación. Su propósito durable es indicar:

- Qué debe aprender cada rep.
- En qué etapa se encuentra.
- Qué módulos, prácticas o certificaciones le faltan.
- Si está preparado para operar con mayor autonomía.

Debe adaptar el contenido a la metodología del cliente, no imponer un proceso universal.

### Propuesta de trabajo

Para equipos de clubes vacacionales se propusieron temas como:

- Fundamentos de empresa y producto.
- Proceso de ventas.
- Descubrimiento y creación de valor.
- Presentación de membresía.
- Enganche y financiamiento.
- Manejo de objeciones.
- Handoff al TO/cerrador.
- Urgencia profesional.
- Recuperación de presentaciones difíciles.
- Certificación y readiness.

Cada módulo podría incluir objetivo, conductas, talk track, preguntas, psicología del cliente, errores comunes, roleplays, quizzes, ejercicios y checklist gerencial.

### Por resolver

- Esquema técnico final de módulos, checkpoints, scores y prerequisitos.
- Reglas de certificación y quién tiene autoridad para aprobar.
- Contenido estándar de Sales Academy frente a contenido propio del cliente.
- Métricas que demuestran readiness y transferencia del entrenamiento al desempeño.

## 7. Framework de 11 pasos para clubes vacacionales

### Propuesta de trabajo identificada; no es verdad universal del producto

El repositorio del proyecto de clubes vacacionales documentó un **Blueprint of the Sale** de 11 pasos:

1. Meet & Greet
2. Agenda
3. Breakfast / F.O.R.M.
4. Discovery / Survey
5. Break and Remake the Pact
6. Property Tour
7. Model Suite
8. Wall Tour / Touchscreen / Flower
9. Point of Confirmation
10. Programs / Gems / Pricing
11. Turn Over / T.O.

Este Blueprint debe tratarse únicamente como **framework de un proyecto/operación de clubes vacacionales** que puede organizar entrenamiento, roleplay, evaluación y certificación. No define el proceso universal de Sales Academy ni debe imponerse a otros clientes.

Nota de cumplimiento propuesta: “Break and Remake the Pact” debe manejarse como conversación estructurada de compromiso, sin lenguaje manipulador, engañoso o irrespetuoso.

### Por resolver

- Propiedad, autorización de uso y versión canónica del Blueprint.
- Qué organización lo adoptará y qué modificaciones necesita.
- Estándares legales y de cumplimiento aplicables a cada jurisdicción.

## 8. Customer journey

### Propuesta de trabajo

Se ha planteado un customer journey B2B de siete etapas:

1. **Validación / discovery:** entender equipo, proceso, entrenamiento, materiales, sistemas, dolores, objetivos y necesidad de white-label o IA.
2. **Compra / acuerdo:** seleccionar plan, usuarios, configuración, branding, IA, contenido y cronograma.
3. **Onboarding y configuración:** recopilar marca, usuarios, roles, proceso y materiales.
4. **Lanzamiento y activación:** preparar managers, activar reps y establecer hábitos iniciales.
5. **Adopción:** medir uso, finalización, práctica y participación.
6. **Optimización:** detectar gaps, enfocar coaching y ajustar contenido.
7. **Expansión:** nuevas ubicaciones, funciones, integraciones, agentes, contenido o analytics.

Preguntas de discovery propuestas:

- ¿Cuántos reps y líderes participarán?
- ¿Cómo es el proceso de ventas actual?
- ¿Cómo entrenan y miden preparación hoy?
- ¿Dónde se rompe la consistencia?
- ¿Qué materiales, scripts, videos y conocimiento existen?
- ¿Qué sistemas usan?
- ¿Qué resultado se prioriza: onboarding, preparación, visibilidad, cumplimiento, cierre o retención?
- ¿Qué grado de branding y personalización necesitan?
- ¿Quién será owner interno y cómo se medirá el piloto?

### Confirmado

No existe evidencia en las fuentes revisadas de que este journey sea todavía un proceso contractual final. Debe usarse como marco operativo, no como compromiso cerrado.

### Por resolver

- Criterios obligatorios de entrada y salida por etapa.
- Owners, SLA, dependencias, mecanismos de aceptación y soporte.
- Proceso de renovación, expansión, offboarding y portabilidad de datos.

## 9. Implementación y piloto

### Propuesta de trabajo

Se ha usado repetidamente un piloto o lanzamiento de **30 días**:

- **Semana 1 — configuración:** proceso, materiales, roles, módulos, scripts, objeciones y conocimiento inicial del Smart Agent.
- **Semana 2 — activación:** reps piloto, Training Roadmap, preguntas al Smart Agent, roleplays básicos y medición de uso.
- **Semana 3 — práctica y metas:** escenarios reales, feedback, conexión con Smart GoalSheet y revisión del manager.
- **Semana 4 — resultados:** progreso, gaps, readiness, reporte final y roadmap de continuidad.

MVP de piloto propuesto:

- Login, roles y dashboard básico.
- Módulos o Training Roadmap inicial.
- Smart GoalSheet.
- Base de conocimiento con proceso, scripts y objeciones.
- Smart Agent conectado a ese conocimiento.
- Roleplay con feedback/scoring.
- Resumen semanal para managers.

Entregables de implementación considerados:

- Formulario de onboarding y solicitud de activos.
- Importación de usuarios y roles.
- Branding de la plataforma.
- Roadmap, GoalSheet, biblioteca y módulos iniciales.
- Capacitación de administradores/managers.
- Material de onboarding para reps.
- Reporte de uso y hallazgos.

### Confirmado

- El piloto gratuito de 30 días fue una **estrategia de validación propuesta**, no una condición permanente del producto.
- No debe llamarse descuento ni prueba genérica.
- No hay alcance contractual final ni métricas universales de éxito confirmadas.

### Por resolver

- Si el piloto gratuito sigue vigente, para cuántas empresas y bajo qué selección.
- Número de usuarios, módulos, roleplays y sesiones incluidos.
- Métricas base y criterios de éxito.
- Responsabilidades del cliente y de Sales Academy.
- Tratamiento de datos, soporte y continuidad al día 30.

## 10. Paquetes

### Propuesta de trabajo

Tres niveles conceptuales fueron planteados sin precios:

#### Launch

Para pilotos o equipos pequeños:

- Branding básico.
- Módulos principales.
- Configuración de usuarios.
- Smart GoalSheet.
- Reportes básicos.
- Soporte inicial de lanzamiento.

#### Growth

Para equipos activos:

- Personalización más completa.
- Dashboard de manager.
- Training Roadmap.
- Smart GoalSheet.
- Biblioteca comercial.
- Evaluaciones y seguimiento de progreso.
- Onboarding de managers.
- Revisión de uso posterior al lanzamiento.

#### Enterprise / White Label

Para organizaciones grandes o multiubicación:

- White-label completo.
- Estructura multiubicación.
- Permisos avanzados.
- Smart Agent.
- Analytics avanzados.
- Certificaciones y contenido personalizado.
- Planeación de integraciones.
- Implementación dedicada.

### Confirmado

- Estos paquetes son propuestas de empaque; no hay evidencia de catálogo comercial final aprobado.
- No se confirmaron precios, límites de usuarios, duración, SLA ni términos contractuales.

### Por resolver

- Nombres finales, inclusiones, límites y add-ons.
- Si Smart Agent es base, add-on o exclusivo de determinado paquete.
- Modelo de cobro: setup, mensualidad, usuario, equipo, ubicación o enterprise.
- Política de implementación, soporte, contenido, analytics e integraciones.
- Descuentos, renovación, cancelación y expansión.

## 11. White-label

### Confirmado

White-label significa que Sales Academy puede presentarse como la academia interna del cliente y adaptarse a:

- Su marca.
- Su proceso y metodología.
- Sus recursos y contenido.
- Su cultura.
- Su Smart Agent entrenado para su operación.

El principio central es **no imponer una metodología única**. Esto permite preservar identidad, reducir fricción política y hacer que la plataforma sea específica para cada organización.

La privacidad es parte del posicionamiento: cada empresa o líder debe operar en un workspace privado; no se deben mezclar datos, notas o conocimiento entre clientes. Solo se analizan fuentes autorizadas y se requiere visibilidad basada en roles.

### Propuesta de trabajo

- Configuración de logos, colores, dominio, nomenclatura, contenido, roles y permisos por tenant.
- Estructuras multiubicación y vistas separadas por equipo.
- Notas privadas de liderazgo separadas de reportes visibles para el equipo.

### Por resolver

- Alcance exacto de personalización por paquete.
- Dominio personalizado, correo, app stores, infraestructura dedicada y soporte de marca.
- Modelo técnico de tenancy y aislamiento de datos.
- Propiedad intelectual de contenido generado o transformado.
- Exportación, eliminación, retención y portabilidad de datos.

## 12. Funnel comercial y adopción

### Propuesta de trabajo

Funnel conceptual:

1. **Awareness:** contenido, referrals, outreach y eventos.
2. **Interés:** video corto, walkthrough y educación sobre Smart Agent, Smart GoalSheet, Training Roadmap y white-label.
3. **Evaluación:** discovery, score de fit, demo y definición del piloto.
4. **Conversión:** propuesta, alcance, cronograma y acuerdo.
5. **Implementación:** configuración, activación, uso y medición.
6. **Retención:** reportes, customer success, revisiones periódicas y expansión.

Outreach recomendado: corto, humano, sin venta agresiva; pedir permiso para enviar un video y presentar el piloto como selección limitada o validación.

Compradores considerados: propietarios, líderes de industria, VPs/directores de ventas, managers, trainers y líderes operativos.

### Confirmado

- Evitar prometer leads o resultados de ventas garantizados.
- La primera conversación debe educar y validar fit antes de sobrecargar al prospecto con propuestas largas.

### Por resolver

- ICP prioritario, buyer principal y proceso de compra real.
- Funnel oficial, activos definitivos y criterios de calificación.
- Caso de éxito validado, testimonios y benchmarks.

## 13. Métricas de éxito

### Propuesta de trabajo

Métricas de activación y aprendizaje:

- Usuarios activados y frecuencia de uso.
- Finalización de módulos.
- Roleplays completados y evolución de score.
- Uso de Smart Agent y Smart GoalSheet.
- Certificaciones/readiness.
- Tiempo de onboarding.
- Gaps repetidos y acciones de coaching.
- Feedback cualitativo de reps y managers.

Métricas operativas potenciales, cuando existan integraciones y atribución válida:

- Cumplimiento de presentación.
- Close rate, VPG y no-sale reasons.
- Follow-up recovery.
- Diferencia entre top producers y reps en desarrollo.

### Por resolver

- North Star Metric.
- Definición matemática y fuente de cada KPI.
- Línea base, target, frecuencia y owner.
- Reglas para atribuir cambios de desempeño a Sales Academy.

## 14. Decisiones abiertas prioritarias

1. Definir el **producto comercial canónico** frente al MVP actual.
2. Resolver **SmartBook vs Smart GoalSheet**.
3. Aprobar el alcance funcional de **Smart Agent** y sus permisos.
4. Convertir Launch, Growth y Enterprise/White Label en paquetes reales o descartarlos.
5. Definir pricing sin reutilizar cifras históricas no aprobadas.
6. Especificar el piloto de 30 días, si continúa vigente.
7. Definir tenancy, privacidad, seguridad, retención y propiedad intelectual.
8. Establecer Training Roadmap, readiness y certificación.
9. Determinar qué parte del Blueprint de 11 pasos pertenece a un cliente/proyecto específico.
10. Formalizar customer journey, implementación, soporte, SLA y términos legales.

## 15. Fuentes y nivel de autoridad

### Fuentes primarias actuales

- `/Users/newproject/salesacademyapp/FEATURES_AND_FLOWS.md` — funciones y flujos documentados del MVP.
- `/Users/newproject/salesacademyapp/memory/PRD.md` — visión, stack, funciones actuales y roadmap del MVP.
- Skill `chris-business-operator` — reglas estables de marca, posicionamiento, Smart Agent, coaching y privacidad.
- `chris-business-operator/references/uvc-training-materials.md` — reglas específicas de UVC y contexto del Blueprint.
- `chris-business-operator/references/rli-executive-detail.md` — fuentes conectadas, privacidad y marco de métricas/operación.

### Fuentes históricas o de propuesta

- Conversaciones resumidas del 9 y 24 de mayo y 24 de junio de 2026 — customer journey, paquetes, piloto, white-label y arquitectura híbrida.
- `sales-academy-30-day-pilot-workflow.md` — estrategia propuesta para piloto gratuito.
- `sales-academy-hybrid-agent-app-strategy.md` — narrativa de producto y arquitectura objetivo.
- `sales-academy-club-vacational-proposal.md` — estructura de propuesta y branding histórico.
- `/Users/newproject/Documents/GitHub/vcsAcademy/AGENTS.md` — citado históricamente como fuente del Blueprint de 11 pasos; debe verificarse directamente antes de tratarlo como especificación vigente.

### Regla de uso

Cuando exista conflicto:

1. Priorizar reglas estables explícitas y documentación actual del producto.
2. Tratar paquetes, pilotos, calendarios y arquitectura futura como propuestas hasta aprobación.
3. No inventar pricing, obligaciones legales, SLA, derechos de datos ni términos contractuales.
4. No convertir el Blueprint de clubes vacacionales en verdad universal de Sales Academy.
