---
name: weekly-audit
description: Executes the Sunday 18:00 weekly audit with a 14-day lookahead and 7-day scheduling horizon, running corpus change detection, reconciling Calendar and Tasks with WBS and telemetry, computing PPC/RFV/Churn/Fever metrics, recalibrating capacity, and applying an approved weekly diff. Use on weekly Sunday reviews or major mid-week replanning.
---

# Weekly Audit (Auditoría Semanal — Domingos 18:00)

## Invariantes Duros
1. **Paso 0 obligatorio:** Ejecutar `python scripts\scan_changes.py` antes de auditar o planificar para detectar archivos `NEW`, `MODIFIED`, `DELETED` y `DUPLICATE`.
2. **Horizonte dual:** Lookahead de **14 días** para detectar hitos/colisiones, agendamiento efectivo de **7 días**.
3. **Capacidad y Kingman:** Respetar estrictamente `kingman_rho_cap <= 0.80`, `max_scheduled_hours_week <= 26.0`, `wip_deliverables_limit <= 3`, `deep_work_daily_max_blocks <= 2`, `max_high_density_hours_day <= 4.0`, paquetes de `45–90 min` (`45/10 o 50/10`), `blackout_windows` (`study_hours: 0`), `avoid_night_study: true` y `sleep_floor_hours: 7.5`.
4. **Calendarios `read_only` vs `read_write`:** Jamás crear, editar o borrar eventos en calendarios `read_only`. Todo bloque de estudio va con `eventType: "DEFAULT"`, `availability: "AVAILABILITY_BUSY"`, y bloque YAML al pie de `description` con `wbs_id:`. Weekly Buffers usan `colorId: "10"`.
5. **Planning Mode + Request Review:** Presentar el plan semanal completo en un **Artifact** y esperar aprobación explícita del usuario antes de aplicar cambios en Google Calendar o Google Tasks.
6. **ADRs selectivos:** Proponer ADRs en `docs/wiki/01_registro_decisiones_adr.md` **únicamente** para fricciones recurrentes o cambios de política aprobados.
7. **PowerShell + `python`:** Todos los comandos locales en Windows PowerShell 5.1 usan `python` exclusivamente (no usar otros alias de intérprete, schedulers Unix ni comandos POSIX).

---

## Paso 0 — Sync Multi-PC y Escaneo de Cambios
1. Verificar remoto Git y sincronizar al inicio si `origin` está configurado:
```powershell
git remote -v
git pull --rebase
```
2. Ejecutar el escáner determinista del corpus:
```powershell
python scripts\scan_changes.py
```
Revisar los cambios `NEW`, `MODIFIED`, `DELETED` y `DUPLICATE` reportados antes de definir paquetes de la semana.

---

## Paso 1 — Reconciliación de los Últimos 7 Días
1. Leer `state/semester_state.json`, `state/wbs_backlog.json`, `logs/system_telemetry.json`.
2. Consultar `google-calendar:list_events` (últimos 7 días + próximos 14 días) y `google-tasks:list_tasks`.
3. Reconciliar bloques ejecutados vs planificados y tareas completadas vs pendientes.

---

## Paso 2 — Métricas de Auditoría y Feedback en 1 Línea
Calcular y reportar:
- **PPC (Percent Plan Complete):** % de paquetes/bloques planificados completados en la semana.
- **Distribución RFV:** conteo por causa de variación de bloques `PARTIAL`/omitidos.
- **Calendar Churn:** % de bloques reprogramados, movidos o cancelados.
- **Estado Fever Chart (CCPM):** consumo de `ccpm_buffer_hours_consumed` vs avance real hacia cada hito (`GREEN` / `YELLOW` / `RED`).
- **Tasa `UTIL` vs `FRICCION`:** desglosada por tipo de artefacto y modo de bloque.

Preguntar al usuario en **1 sola línea**:
> *¿Qué sobró o faltó esta semana en tus bloques o artefactos?*

Solo si se identifican fricciones recurrentes o cambios estructurales aprobados, redactar propuesta de ADR para `docs/wiki/01_registro_decisiones_adr.md`.

---

## Paso 3 — Recalibración de Factores, Capacidad y Prioridad de Bloques Extra
1. **Factores de calibración:** Recalcular `calibration_factors` usando la media móvil de las últimas 5 entregas cerradas por categoría (`lab_code`, `technical_report`, `exam_prep`, `capstone_research`).
2. **Prioridad de bloques `Extra` según días restantes `T` al próximo examen/hito:**
   - **`T >= 7` días:** Amplitud (guías complementarias, otros semestres, profundización).
   - **`3 <= T <= 6` días:** Ayudantías actuales pendientes + adelantar bloques `Core` + simulacros por módulo/tema.
   - **`T <= 2` días:** **Cero material externo nuevo**; estrictamente simulacros a medida + `04_error_log.md` + Guía de Supervivencia 80/20.
3. **Verificación de restricciones:** Confirmar `rho <= 0.80`, horas semanales `<= 26.0`, `WIP <= 3`, respeto a `blackout_windows` (ej. `2027-02-05` a `2027-02-23` con `study_hours: 0`) y prohibición de estudio nocturno.

---

## Paso 4 — Plan Semanal en Artifact (Gate de Aprobación)
Generar un **Artifact** (`RequestFeedback: true`) detallando:
- Resumen de métricas (`PPC`, `RFV`, `Churn`, `Fever Chart`, `UTIL` vs `FRICCION`) y hallazgos de `scan_changes.py`.
- Propuesta de cronograma de 7 días (bloques `DEEP_WORK`, `DEEP_WORK_OR_INSIGHT`, `Weekly Buffer` con `colorId: "10"`, y `DoD` por paquete).
- Diff exacto de eventos en Calendar (`read_write` solamente) y tareas en Google Tasks (`[WBS-ID] ...`, sin `parentTaskId`).
- Propuesta de ADR (solo si aplica).

**Detenerse y esperar aprobación explícita del usuario.**

---

## Paso 5 — Aplicación del Diff, Telemetría y Cierre Git
Una vez aprobado:
1. Aplicar los cambios aprobados en Google Calendar (`eventType: "DEFAULT"`, `availability: "AVAILABILITY_BUSY"`, bloque YAML con `wbs_id:`, `task_id:`, `course:`, `mode:`, `tier:`, `dod:` al pie de `description`) y Google Tasks.
2. Persistir cambios en `state/semester_state.json`, `state/wbs_backlog.json` y agregar la entrada semanal en `weekly_audits` de `logs/system_telemetry.json`.
3. Si se aprobó un ADR, registrarlo en `docs/wiki/01_registro_decisiones_adr.md`.
4. Si `git_sync.push_on_closure` es `true` y existe remoto `origin`:
```powershell
git status
git add state/ logs/ docs/wiki/01_registro_decisiones_adr.md
git commit -m "chore(weekly-audit): auditoria semanal YYYY-MM-DD"
git push
```
