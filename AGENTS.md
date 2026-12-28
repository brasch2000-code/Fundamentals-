# AGENTS.md — Invariantes `academic-ops`

Solo invariantes duros e índice a `docs/wiki/`. Ante cualquier conflicto operativo, prevalece el invariante.

## 1. Entorno, SSOT y Topología
- **Local-First SSOT:** Fuente única en `D:\Fundamentals` (`state\`, `logs\`).
- **Plataforma:** Windows nativo (PowerShell 5.1) y `python`. Prohibido Linux, WSL, `python3` o `cron`.
- **Monorepo:** `courses\<SIGLA>\` (`raw\`, `workspace\`, `estudio\` con `00_General\` + `<tramo>\Soluciones\`) + `vault_solutions\` (corpus bruto). Repos externos solo para labs pesados en `wbs_backlog.json`.
- **Aprobación:** **Planning Mode + Request review** obligatorio antes de cambios MCP/artefactos. Sin `Shift+A`.

## 2. Frontera Humano-Agente y Salida
- **Carga germana:** Sin prosa narrativa extensa. El estudiante deriva, resuelve y falla en papel.
- **Error Log:** `04_error_log.md` es **solo lectura** para el agente.
- **Salida PDF autocontenida:** Todo contenido/ejercicio citado en planes se compila a PDF (`compile_pdf.py`, **0 errores**) dentro de su carpeta `estudio\<tramo>\` (jamás remitir a `raw\`).

## 3. Multi-Calendario, Doble Evento, Tasks y YAML
- **Permisos:** Respetar `read_only` (incl. `Planning, Efficiency`) vs `read_write` (`FUNDAMENTALS`, `Horario`, `Ayudantias`) en `semester_state.json`.
- **Calendar:** Todo evento con hora (estudio, buffer, audit, opcional `Libre`, `<ID>-HITO-SLOT`) va en `Horario`. Cursos (`<SIGLA>`) llevan solo `allDay` (`<ID>-HITO-ALLDAY`, ventanas).
- **Doble Evento (Nivel 2):** `<ID>-HITO-ALLDAY` (`<SIGLA>`, libre) + `<ID>-HITO-SLOT` (`Horario`, ocupado; `>= 17:30` en I1/I2/controles; **abortar y preguntar** en I3/finales/otros horarios).
- **Tasks Híbrido:** `Mis tareas` (`~default`) guarda activos `7–14 d` (`[P0|<SIGLA>]`, `[BUF|<SIGLA>]`, `[OPT|<SIGLA>]`); listas de curso guardan solo hitos (`deadlineDate`, `[HITO|P0|<SIGLA>]`).
- **YAML:** Pie obligatorio en todo evento: `wbs_id:`, `task_id:`, `course:`, `mode:`, `tier:`, `dod:`.

## 4. Capacidad y Crono-Arquitectura
- **Límites:** Paquetes 45–90 min (tramos 45/10 o 50/10), `rho <= 0.80` (`<= 26 h/sem`), `WIP <= 3`, máx. 2 bloques analíticos en pico circadiano + 1 opcional baja densidad (`<= 4 h/día` alta densidad). Evitar estudio nocturno; proteger 7.5–8 h de sueño.
- **Modo Emergencia (72 h automático):** Disparado por `< 6.5 h` sueño 2 noches, `>= 2` certámenes en 5 días, 2 fallos seguidos del bloque pico o `>= 10` tareas vencidas.

## 5. Micro-Mecánica STEM (4 Etapas)
1. **Calibración:** Paso 0 Perfil del Profesor + No-Suposición (parsear sub-ítems) + progreso dual (`Teoría`/`Ejercicios`).
2. **Práctica:** Guía PDF 5 bloques (Pre-Test, Teoría estructurada, Clave, Gatillos, 1A/1B/2–3) + Hints PDF (corte 15 min) + `Soluciones\` PDF.
3. **Consolidación:** `04_error_log.md` -> `06_anki_staging.tsv` (`<= 10` notas/lote, FSRS-6 manual en `AcademicOps::<SIGLA>`) + `05_interleaved_set.pdf` limpio.
4. **Evaluación:** Síntesis a libro cerrado -> Guía 80/20 PDF -> Simulacro cronometrado.

## 6. Higiene, Gobernanza y Sync Multi-PC
- **Higiene y Telemetría:** `python scripts\scan_changes.py`; Telemetría integrada **solo** en `/daily-replan` (sin diarios paralelos).
- **Config Freeze:** `false` en verano/construcción; con `true` (semestre regular), bloquea editar gobernanza/skills/hooks/MCP Lun 00:00–Dom 17:59 (`America/Santiago`).
- **GitHub Multi-PC (`https://github.com/brasch2000-code/Fundamentals-.git`):** `git pull --rebase` al iniciar; `git commit` + `git push` tras editar versionados o cerrar `/daily-replan` o `/weekly-audit`. Excluir `raw/`, `Respaldo/`, `vault_solutions/`, `mcp_config.json`.

## 7. Índice Wiki (`docs/wiki/`)
- [00 Arquitectura y Frontera](docs/wiki/00_arquitectura_y_frontera.md)
- [01 Registro de Decisiones ADR](docs/wiki/01_registro_decisiones_adr.md)
- [02 Operación Rolling Wave](docs/wiki/02_operacion_rolling_wave.md)
- [03 Integraciones MCP y Anki](docs/wiki/03_integraciones_mcp_anki.md)
- [04 Gobernanza y Hooks](docs/wiki/04_gobernanza_y_hooks.md)
