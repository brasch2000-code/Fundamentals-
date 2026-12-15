# 01 · Registro de Decisiones Arquitectónicas (ADR-001 a ADR-008)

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
