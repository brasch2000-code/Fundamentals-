# AGENTS.md — Invariantes `academic-ops`

Solo invariantes duros e índice a `docs/wiki/`. Ante cualquier conflicto operativo, prevalece el invariante.

## 1. Entorno, SSOT y Topología
- **Local-First SSOT:** Fuente única en `D:\Fundamentals` (`state\`, `logs\`).
- **Plataforma:** Windows nativo (PowerShell 5.1) y `python`. Prohibido Linux, WSL, `python3` o `cron`.
- **Monorepo único:** `courses\<SIGLA>\` (`raw\actual\`, `raw\otros_semestres\`, `workspace\`, `output_pdf\`) + `vault_solutions\<SIGLA>\`. Excepción única: laboratorios pesados de código/simulación pueden vivir en repos externos enlazados en `state\wbs_backlog.json`.
- **Aprobación:** **Planning Mode** + **`Request review`** obligatorio antes de cambios MCP o artefactos. Prohibido `Shift+A` masivo.

## 2. Frontera Humano-Agente y Salida
- **Carga germana:** Prohibido generar resúmenes narrativos o "clases extensas". El estudiante deriva, resuelve y falla en papel.
- **Error Log:** `04_error_log.md` es **solo lectura** para el agente.
- **Salida única PDF:** Todo material de estudio se compila vía Typst (`python scripts\compile_pdf.py`) con **0 errores matemáticos**.

## 3. Multi-Calendario, Doble Evento y YAML
- **Permisos:** Respetar `read_only` (incl. `Planning, Efficiency`) vs. `read_write` (`FUNDAMENTALS`, `Horario`, `Ayudantias`) en `state\semester_state.json`.
- **Doble Evento (Nivel 2):** Crear `<ID>-HITO-ALLDAY` (todo el día, libre) + `<ID>-HITO-SLOT` (ocupado; default `>= 17:30` en I1/I2/controles; **abortar y preguntar** en I3/finales/horarios distintos).
- **YAML en `description`:** Obligatorio al pie de todo evento creado: `wbs_id:`, `task_id:`, `course:`, `mode:`, `tier:`, `dod:`.

## 4. Capacidad y Crono-Arquitectura
- **Límites:** Paquetes 45–90 min (tramos 45/10 o 50/10), `rho <= 0.80` (`<= 26 h/sem`), `WIP <= 3`, máx. 2 bloques analíticos en pico circadiano + 1 opcional baja densidad (`<= 4 h/día` alta densidad). Evitar estudio nocturno; proteger 7.5–8 h de sueño.
- **Modo Emergencia (72 h automático):** Disparado por `< 6.5 h` sueño 2 noches, `>= 2` certámenes en 5 días, 2 fallos seguidos del bloque pico o `>= 10` tareas vencidas.

## 5. Micro-Mecánica STEM (4 Etapas)
1. **Calibración:** Paso 0 Perfil del Profesor + No-Suposición (parsear sub-ítems) + progreso dual (`Teoría`/`Ejercicios`).
2. **Práctica:** Cuadernillo PDF (3 escalones) + `03_hints_graduados.pdf` (Niveles 1–4, corte 15 min).
3. **Consolidación:** `04_error_log.md` -> `06_anki_staging.tsv` (`<= 10` notas/lote, FSRS-6 manual en `AcademicOps::<SIGLA>`) + `05_interleaved_set.pdf` limpio.
4. **Evaluación:** Síntesis a libro cerrado -> Guía 80/20 PDF -> Simulacro cronometrado.

## 6. Higiene, Gobernanza y Sync Multi-PC
- **Higiene y Telemetría:** `python scripts\scan_changes.py`; Telemetría Híbrida integrada **solo** en `/daily-replan` (prohibido diarios paralelos).
- **Config Freeze:** Con `config_freeze_enabled: true`, prohibido editar gobernanza/skills/hooks/MCP Lun 00:00–Dom 17:59 (`America/Santiago`).
- **GitHub Multi-PC (`https://github.com/brasch2000-code/Fundamentals-.git`):** `git pull --rebase` al iniciar; **siempre que se creen o modifiquen archivos versionados** (y al cerrar `/daily-replan` o `/weekly-audit`), ejecutar `git commit` + `git push`. Prohibido commitear `raw/`, `Respaldo/`, `vault_solutions/` o `mcp_config.json`.

## 7. Índice Wiki (`docs/wiki/`)
- [00 Arquitectura y Frontera](docs/wiki/00_arquitectura_y_frontera.md)
- [01 Registro de Decisiones ADR](docs/wiki/01_registro_decisiones_adr.md)
- [02 Operación Rolling Wave](docs/wiki/02_operacion_rolling_wave.md)
- [03 Integraciones MCP y Anki](docs/wiki/03_integraciones_mcp_anki.md)
- [04 Gobernanza y Hooks](docs/wiki/04_gobernanza_y_hooks.md)
