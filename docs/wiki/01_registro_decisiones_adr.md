# 01 · Registro de Decisiones Arquitectónicas (ADR-001 a ADR-015)

> **Propósito:** Documentar las decisiones fundacionales de `academic-ops`, su contexto empírico y las restricciones operativas que imponen sobre el repositorio y los agentes.

---

## ADR-001 · Monorepo Local-First SSOT + Excepción de Repos Externos
- **Estado:** Aceptado.
- **Contexto:** En v1, duplicar el estado del plan entre scripts de PDF, dashboard HTML y JSONs locales provocó desincronizaciones graves y ediciones manuales frágiles en cada replanificación. Paralelamente, alojar laboratorios pesados de programación o simulación dentro del monorepo inflaría el historial Git.
- **Decisión:** Establecer `D:\Fundamentals` como monorepo Local-First SSOT en Windows nativo (`state\`, `logs\`, `courses\<SIGLA>\`, `docs\`, `.agents\`, `scripts\`). Mantener `vault_solutions\<SIGLA>\` aislado del agente de estudio. Permitir como única excepción repositorios externos para laboratorios pesados de código/simulación, siempre vinculados mediante `wbs_id` y DoD explícito en `state\wbs_backlog.json`.
- **Consecuencias:** Cero dependencia de red para consultar el estado real; trazabilidad determinista por archivos planos; menor fricción al ejecutar código pesado fuera del monorepo sin perder seguimiento WBS.

## ADR-002 · Salida Única en PDF vía Typst con Cero Errores Matemáticos
- **Estado:** Aceptado.
- **Contexto:** Entregar material en Markdown crudo o HTML sin validación expone al estudiante a fórmulas rotas, tablas partidas y tentación de editar fuentes durante bloques de estudio. En v1, la verificación automática de renderizado detectó escapes LaTeX rotos y tablas huérfanas antes de llegar al usuario.
- **Decisión:** Todo documento generado para estudio del usuario (cuadernillos, pistas graduadas, sets intercalados, guías 80/20 y simulacros) debe compilarse a PDF en `output_pdf\` mediante `python scripts\compile_pdf.py` usando Typst, exigiendo `0` errores matemáticos antes de entregar o cerrar revisión.
- **Consecuencias:** Lectura limpia y estable en cualquier dispositivo; separación física entre código fuente editable (`workspace\`) y entregable de estudio inmutable (`output_pdf\`).

## ADR-003 · Multi-Calendario, Regla de Doble Evento y Bloque YAML
- **Estado:** Aceptado.
- **Contexto:** La inspección directa del esquema MCP `google-calendar:create_event` confirmó la ausencia de `extendedProperties`, y las cuentas `@gmail.com` personales fallan al recibir `eventType: "FOCUS_TIME"`. Además, mezclar calendarios personales de referencia con calendarios operativos arriesga sobrescribir compromisos externos, y un evento único de certamen oculta disponibilidad o no bloquea la franja horaria exacta.
- **Decisión:**
  1. Clasificar explícitamente calendarios `read_only` (incluyendo `Planning, Efficiency`) y `read_write` (`FUNDAMENTALS`, `Horario`, `Ayudantias`) en `state\semester_state.json`.
  2. Usar `eventType: "DEFAULT"` con `availability: "AVAILABILITY_BUSY"` para bloques protegidos y código `colorId` semántico (`7/8/9/10/11`).
  3. Aplicar la **Regla de Doble Evento** en hitos Nivel 2: `<ID>-HITO-ALLDAY` (`allDay: true`, `AVAILABILITY_FREE`) + `<ID>-HITO-SLOT` (`AVAILABILITY_BUSY`, default `≥ 17:30` en I1/I2/controles; abortar y preguntar en I3/finales/horarios distintos).
  4. Anexar al pie de `description` el bloque YAML obligatorio (`wbs_id:`, `task_id:`, `course:`, `mode:`, `tier:`, `dod:`).
- **Consecuencias:** Conciliación determinista 1:1 con `wbs_backlog.json` sin `extendedProperties`, cero colisiones accidentales sobre calendarios ajenos y visibilidad simultánea de fecha límite y horario real de evaluación.

## ADR-004 · Operación Rolling Wave, Límites de Capacidad y Prioridad Extra por `T`
- **Estado:** Aceptado.
- **Contexto:** Los planes rígidos de semestre completo colapsan al primer imprevisto (falacia de planificación) y la saturación continua destruye la capacidad analítica por fatiga neurometabólica. Asimismo, en v1 se detectó que con pocos días restantes (`T ≤ 3`), estudiar material de `otros_semestres\` tiene bajo retorno frente a simulacros y ayudantías actuales.
- **Decisión:** Operar con planificación Rolling Wave en tres horizontes (Macro/Meso/Micro), limitando la carga semanal a `ρ ≤ 0.80` (`≤ 26 h/sem`), `WIP ≤ 3` entregables activos, paquetes de 45–90 min (tramos 45/10 o 50/10) y máximo 2 bloques analíticos en pico circadiano + 1 opcional de baja densidad (`≤ 4 h/día` de alta densidad). Parametrizar la prioridad de bloques Extra según días restantes `T` (`T ≥ 7`, `3 ≤ T ≤ 6`, `T ≤ 2`) y activar Modo Emergencia automático de 72 h ante disparadores objetivos.
- **Consecuencias:** Absorción de atrasos diarios en el buffer semanal sin efecto dominó, prevención de agotamiento cognitivo y asignación óptima del tiempo residual cerca de evaluaciones.

## ADR-005 · Telemetría Híbrida Integrada en `/daily-replan` y Postmortem de Ciclo
- **Estado:** Aceptado.
- **Contexto:** Mantener diarios de estudio paralelos o aplicaciones externas de seguimiento agrega carga extrínseca y termina abandonándose bajo fatiga (evidenciado en la caída a 0 repasos en v1 tras jornadas intensas).
- **Decisión:** Integrar la **Telemetría Híbrida** exclusivamente dentro de la rutina `/daily-replan`: el agente captura métricas automáticas (bloques ejecutados, buffer consumido, cambios detectados por `scan_changes.py`) y el estudiante aporta solo el mínimo humano irreductible (cierre binario `DONE`/`PARTIAL`, duración real, código RFV, nota *Ready-to-Resume* y señal breve de energía/sueño). Al cierre de ciclo o examen se ejecuta `cycle-postmortem`. Se prohíben bitácoras o diarios paralelos.
- **Consecuencias:** Mantenimiento diario acotado a ~5 minutos reales y trazabilidad histórica sin duplicación de registros.

## ADR-006 · Gobernanza en 3 Capas y Config Freeze Determinista
- **Estado:** Aceptado.
- **Contexto:** La "meta-productividad" (modificar reglas, prompts, scripts o calendario para evadir estudio difícil) consume horas productivas y degrada la estabilidad operativa. Las políticas puramente declarativas fallan bajo estrés.
- **Decisión:** Estructurar el sistema en 3 capas (`AGENTS.md` `≤ 4096` bytes → `docs\wiki\` → `.agents\skills\` + `state\` + `scripts\`) e implementar un bloqueo técnico determinista mediante `.agents\hooks.json` (`PreToolUse` camelCase) y `.agents\guard_mcp.py`. Activar `config_freeze_enabled: true` de Lunes 00:00 a Domingo 17:59 (`America/Santiago`), habilitando mantenimiento solo en la ventana dominical (18:00–18:30) tras `/weekly-audit`.
- **Consecuencias:** Fricción dura contra la sobreingeniería durante la semana de estudio y protección automática contra escrituras MCP destructivas o sin metadatos SSOT.

## ADR-007 · Anki FSRS-6 con Staging Manual TSV y Micro-Sprints
- **Estado:** Aceptado.
- **Contexto:** FSRS-6 supera a SM-2 en precisión de intervalos y permite acotar el intervalo máximo al horizonte real de examen (`T_examen / 2`). Sin embargo, colas de 30+ tarjetas bajo fatiga provocaron abandono en v1, y errores de sintaxis MathJax/clozes rompen tarjetas en Anki.
- **Decisión:** Usar Anki con FSRS-6 activado globalmente e importación manual controlada desde `06_anki_staging.tsv` hacia mazos `AcademicOps::<SIGLA>` (sin MCP no oficial de Anki). Limitar cada lote a `≤ 10` notas, exigir revisión humana previa, aplicar saneamiento TSV estricto (`\(...\)`, `\[...\]`, escapes HTML, `<br>`, `} }` en clozes) y operar por defecto con micro-sprints de 10–12 tarjetas (~4–5 min).
- **Consecuencias:** Cero corrupción de la colección Anki, retención calibrada al examen sin explosión de repasos y adherencia sostenida en semanas críticas.

## ADR-008 · Sincronización Multi-PC vía GitHub Privado y Exclusión de Binarios
- **Estado:** Aceptado.
- **Contexto:** El trabajo se reparte entre múltiples PCs Windows, pero subir PDFs pesados, videos de clases o pautas protegidas (`raw/`, `Respaldo/`, `vault_solutions/`) saturaría Git y expondría material sensible, mientras que subir `mcp_config.json` comprometería credenciales OAuth.
- **Decisión:** Versionar código, estado, logs, wiki y artefactos livianos en el repositorio privado de GitHub (`https://github.com/brasch2000-code/Fundamentals-.git`) con protocolo estricto (`git pull --rebase` al iniciar sesión; `git commit` + `git push` obligatorio siempre que se creen o modifiquen archivos versionados y al cerrar `/daily-replan` o `/weekly-audit`). Excluir en `.gitignore` las carpetas `Respaldo/`, `courses/*/raw/`, `vault_solutions/`, `state/file_manifest.json`, archivos multimedia/comprimidos y secretos (`mcp_config.json`, `.env`), replicando el corpus pesado por canal privado aparte cuando se cambie de equipo.
- **Consecuencias:** Estado y planificación sincronizados al instante entre equipos en cada iteración sin inflar el repositorio ni exponer credenciales.

## ADR-009 · Arquitectura Semanal en 3 Capas y Bloque Opcional Visible
- **Estado:** Aceptado (Piloto `FUNDAMENTALS`, 2026-12-15 / 2026-12-17).
- **Contexto:** Sobrecargar 6 días fijos genera atrasos en periodos flexibles o vacaciones, pero ocultar completamente el bloque opcional impide ejecutarlo rápido ("llegar y hacer") cuando sobra energía.
- **Decisión:** Dividir cada semana en **Capa 1 Core** (Lun–Vie 2 bloques/día `10:00–11:30` y `15:00–16:30` = 15 h/sem), **Capa 2 Buffer CCPM + Auditoría** (Sáb `10:00–11:30` + Dom `18:00–18:45`), y **Capa 3 Extra Opcional** (`17:30–18:30`, `60–75 min`, solo en días sin tope) visible en Google Calendar como eventos `AVAILABILITY_FREE` color gris (`colorId: "8"`) y enlazado a una sola tarea menú semanal (`[OPT|<SIGLA>]`) sin generar deuda ni distorsionar `PPC`/`rho`.
- **Consecuencias:** Piso semanal sostenible (`rho_base ≈ 0.51`) con opción inmediata de profundizar según `T` días restantes cuando hay energía.

## ADR-010 · Estrategia 80/20, Diagnóstico Inicial y Flujo Teoría Breve -> Ejercicios
- **Estado:** Aceptado (Piloto `FUNDAMENTALS`, 2026-12-15).
- **Contexto:** En exámenes multiprueba extensos (ECF 110 preguntas), cubrir todos los ramos con igual profundidad desperdicia horas en temas de bajo peso mientras la lectura pasiva frena la práctica.
- **Decisión:** Priorizar materias por peso (`Tier P0` primero = 84/110 preguntas en ECF), arrancar con un **Diagnóstico Inicial cronometrado** (20 preguntas oficiales) y estructurar cada unidad como: (1) Pre-test 5 ítems sin respuestas + ficha manuscrita breve (máx. 1 hoja) + mapa de páginas `FE Handbook` (`<= 40 min`), seguido por (2) Cuadernillo en 3 escalones (`1A -> 1B -> 2-3`) con `03_hints_graduados.pdf` separado (corte duro 15 min) y pautas aisladas en `vault_solutions\`.
- **Consecuencias:** Foco estricto en mayor retorno de puntos y práctica activa guiada desde el primer día.

## ADR-011 · Enrutamiento Multi-Calendario (`Horario` vs `<SIGLA>`) y Google Tasks Híbrido
- **Estado:** Aceptado (Sistema General, 2026-12-17).
- **Contexto:** Mezclar bloques horarios con hitos de examen en el calendario de un curso impide ocultar con 1 clic todos los bloques horarios cuando se quiere revisar solo evaluaciones/fechas clave. Asimismo, en móvil Google Tasks muestra por defecto una lista única (`Mis tareas`), dificultando priorizar cuando coexisten varios ramos.
- **Decisión:**
  1. **Calendarios:** Todo bloque o evaluación con **hora inicio–fin** (Core, Buffer, Audit, Opcional `FREE` y `<ID>-HITO-SLOT`) vive en `Horario`; los calendarios por ramo (`<SIGLA>`) alojan **únicamente eventos `allDay`** (`<ID>-HITO-ALLDAY` y ventanas como vacaciones).
  2. **Google Tasks Híbrido:** La lista predeterminada `Mis tareas` (`~default`) centraliza todo lo ejecutable activo (`7–14 días`), buffers, auditorías, rutinas y menú opcional de todos los ramos con prefijos ordenables (`[P0|<SIGLA>]`, `[P1|<SIGLA>]`, `[BUF|<SIGLA>]`, `[AUDIT|<SIGLA>]`, `[OPT|<SIGLA>]`, `[RUTINA|<SIGLA>]`); las listas por curso (`<SIGLA>`) conservan únicamente hitos/pruebas con `deadlineDate` (`[HITO|<TIER>|<SIGLA>]`).
- **Consecuencias:** Apagar `Horario` deja visibles solo hitos y ventanas por ramo; en móvil, `Mis tareas` ordenado por fecha concentra la ejecución diaria multi-ramo con prioridad legible al instante.

## ADR-012 · Ciclo de Vida de *Config Freeze* por Periodo (Construcción Verano vs Semestre Regular)
- **Estado:** Aceptado (Sistema General, 2026-12-17).
- **Contexto:** El bloqueo estricto de configuración (`config_freeze_enabled: true`) protege las horas de estudio durante semestres regulares sobrecargados, pero en etapas de verano o construcción inicial con holgura horaria bloquea mejoras necesarias sobre flujos, skills y documentación operativa.
- **Decisión:** Mantener `config_freeze_enabled: false` durante ciclos de verano o construcción inicial del sistema (`FUNDAMENTALS`), y activar `config_freeze_enabled: true` de forma obligatoria al iniciar cualquier semestre regular multi-ramo (manteniendo siempre activas las guardas contra calendarios `read_only`, borrados sin confirmar, eventos sin `wbs_id:` y edición de `04_error_log.md`).
- **Consecuencias:** Iteración ágil cuando hay holgura sin perder protección determinista ni exponer integridad SSOT durante semestres exigentes.

## ADR-013 · Estructura Modular `estudio\` por Tramo, Planes Maestro/Semanal y `Soluciones\` en PDF
- **Estado:** Aceptado (Piloto `FUNDAMENTALS`, 2026-12-19).
- **Contexto:** Concentrar todos los PDFs en un único `output_pdf\` plano y aislar nuestras pautas generadas en Markdown dentro de `vault_solutions\` (cuatro carpetas lejos del cuadernillo) generó fricción real en el Día 1 y obligó al estudiante a buscar información dispersa, incluyendo no tener el `FE Handbook` a mano durante el diagnóstico.
- **Decisión:** Reemplazar `output_pdf\` por `courses\<SIGLA>\estudio\`:
  1. `00_General\` centraliza `00_Plan_Maestro_<SIGLA>.pdf`, `Plan_Semanal\Plan_Semana_<NN>.pdf`, perfil del evaluador, diagnóstico inicial, copia local de referencia del Handbook (excluida de Git vía `.gitignore`) y `Soluciones\`.
  2. Cada tramo/ramo tiene su propia carpeta (`<NN>_<modulo>_<SIGLA>_<nombre>\`) con su guía, hints graduados y subcarpeta `Soluciones\` conteniendo las pautas **compiladas en PDF**.
  3. `workspace\fuentes\` guarda los `.md` fuente y `vault_solutions\<SIGLA>\` queda reservado a solucionarios originales pesados del corpus bruto.
- **Consecuencias:** Fricción cero al abrir una carpeta de estudio (`1 tramo = 1 carpeta`, todo PDF), acceso inmediato al Handbook en práctica, y visibilidad simple mediante un Plan Maestro y un Plan Semanal en PDF.

## ADR-014 · Guía de Estudio en 5 Bloques con Repaso Teórico Estructurado y Clave de Pre-Test
- **Estado:** Aceptado (Piloto `FUNDAMENTALS`, 2026-12-19).
- **Contexto:** Tras probar el primer cuadernillo de `EYP1113`, el estudiante validó la tabla de gatillos y la práctica graduada (`1A -> 1B -> 2–3`), pero detectó dos falencias críticas: (a) el Pre-Test de Página 1 quedaba sin responder dentro del propio documento, y (b) el repaso teórico era demasiado escueto para una guía de estudio real sobre materias cursadas años atrás.
- **Decisión:** Estandarizar cada `01_Guia_Estudio_<SIGLA>.pdf` en **5 bloques fijos**: (1) Pre-Test Conceptual aislado en Página 1, (2) **Repaso Teórico Estructurado** amplio y modular (intuición, significado de símbolos, condiciones de borde, micro-ejemplos y páginas exactas del Handbook, **sin prosa narrativa pasiva**), (3) **Clave Rápida del Pre-Test** en página separada tras la teoría, (4) Tabla de Gatillos (10 s) y (5) Práctica Graduada (`1A -> 1B -> 2–3`) con `02_Hints_Graduados_<SIGLA>.pdf` y `Soluciones\03_Pauta_<SIGLA>.pdf` en la misma carpeta.
- **Consecuencias:** Cierra el ciclo de calibración del Pre-Test dentro de la guía, repone bases teóricas operativas para ramos antiguos y mantiene intacta la práctica activa guiada.

## ADR-015 · Régimen Intensivo de Verano (`27.5 h Core + 4.0 h Buffer`), Evaluaciones Semanales Progresivas y Sin Receso en Festivos
- **Estado:** Aceptado (Excepción controlada ciclo `2026-2027-VERANO-FUNDAMENTALS`, 2026-12-20).
- **Contexto:** Con 13 ramos (110 preguntas ECF), un único ciclo de verano antes del bloqueo estricto de vacaciones (`2027-02-05` → `2027-02-23`), y la necesidad de aumentar `n` en todos los ramos sin perder retención acumulada de los ya estudiados, el estudiante solicitó explícitamente: (a) operar a `27.5 h Core + 4.0 h Buffer` semanales durante este ciclo de dedicación exclusiva, (b) **no** aplicar descansos automáticos en Navidad (`24–25 dic`) ni Año Nuevo (`31 dic – 01 ene`) salvo instrucción contraria, y (c) fijar la escalera de **Evaluaciones Semanales Progresivas** (`30 → 45 → 60 → 80 → 110 → [Sem 7 MAT] → 110`) solo con `FE_Handbook` + `Casio FX-82`.
- **Decisión:**
  1. Registrar en `state\semester_state.json` el bloque `summer_intensive_override` (`enabled: true`, `core_hours_week: 27.5`, `buffer_hours_week: 4.0`, `holidays_blackout: false`), válido **únicamente** en `2026-2027-VERANO-FUNDAMENTALS` mientras `config_freeze_enabled: false`. Al iniciar cualquier semestre regular multi-ramo se revierte obligatoriamente a `rho <= 0.80` (`<= 26.0 h/sem`).
  2. Mantener intactos la protección de sueño (`>= 7.5 h`), la prohibición de estudio nocturno (`>= 18:00` en días hábiles normales, salvo auditoría dominical `18:00–18:45`), los tramos internos `45/10` o `50/10` y el blackout estricto de vacaciones (`2027-02-05` → `2027-02-23`, `0 h`).
  3. Persistir en `state\semester_state.json` la hoja de ruta `master_roadmap` y la escalera `progressive_evaluations` (`Eval. 1` 30p, `Eval. 2` 45p, `Eval. 3` 60p, `Eval. 4` 80p, `Sim #1` 110p, `Sim #2` 110p) como SSOT inmutable.
- **Consecuencias:** Cubre el 100% del temario con dos simulacros completos antes de vacaciones y mide la curva real de retención acumulada semana a semana. Exige vigilar señales de fatiga en cada `/daily-replan` y `/weekly-audit` para activar ajuste o Modo Emergencia si caen el sueño o el PPC.

## ADR-016 · Re-baseline Semana 3, Carpetas Autocontenidas (`04_Banco_Oficial`), Escudo Externo y Retención en Vacaciones
- **Estado:** Aceptado (Ciclo `2026-2027-VERANO-FUNDAMENTALS`, 2026-12-28).
- **Contexto:** Durante la Semana 2 (`21–28 dic`), imprevistos personales/externos impidieron ejecutar los bloques programados (avanzando solo teoría y pocos ejercicios de `EYP1113`). Además, el estudiante detectó dos fricciones reales: (a) los planes semanales mandaban a buscar ejercicios adicionales fuera de `estudio\` (en `raw\`), y (b) el bloqueo absoluto de 19 días (`5–23 feb`) justo antes del examen arriesga olvido de fórmulas/trampas.
- **Decisión:**
  1. **Re-baseline limpio S2 → S3 (sin culpa ni deuda artificial):** capitalizar `EYP1113` (`teoria_pct: 85%`, `ejercicios_pct: 25%`) cerrando solo práctica (`3,0 h`), fusionar `Eval. 3 + Eval. 4` en **`Eval. #3 (65 preg., 5,5 h)`**, calibrar `ICS1513` (`10,5 h`), `IIC1103` (`9,5 h`) y `ETI188` (`4,0 h`), y preservar **`57,5 h` sagradas en `M2`** + **2 Simulacros de `110` preguntas** (`30 → 45 → 65 → 110 → 110`). Respetar `Psicóloga` (Mar `17:00–18:00`) y `Psiquiatra` (Mar 12 ene `09:00–10:25`).
  2. **Invariante de Autocontención en `estudio\`:** prohibido referenciar archivos externos de `raw\` en los planes semanales. Todo ejercicio adicional asignado a un ramo debe compilarse a PDF dentro de su misma carpeta como `04_Banco_Oficial_<SIGLA>.pdf` (con pauta aislada en `Soluciones\04_Pauta_Banco_Oficial_<SIGLA>.pdf`); los sets mixtos viven en `99_Integracion_y_Simulacros\05_Set_Intercalado_NN_*.pdf`.
  3. **Escudo ante Día Externo y 3 Fusibles:** ante un día personal complicado, activar Bloque Ancla de `45–60 min` (solo ejercicios del banco oficial) y 1 línea en `/daily-replan`. Pre-aprobar 3 fusibles (`16 h` buffers sáb enero, compresión quirúrgica `MAT` `23 → 12 h`, y `Eval. #3` `65 → 40 preg.`).
  4. **Retención en vacaciones (`5–22 feb`):** `0 h` de escritorio manteniendo permitido **`10 min/día` de micro-sprint Anki FSRS-6 en el celular**, seguido de **2 medios días de reactivación (`Mar 23` y `Mié 24 feb`, `3,0 h` c/u)**.
- **Consecuencias:** Fricción cero al abrir `estudio\<tramo>\` (todo PDF necesario vive en la misma carpeta), protección realista contra imprevistos externos y llegada fresca y calibrada al ECF del `25–26 feb`.
