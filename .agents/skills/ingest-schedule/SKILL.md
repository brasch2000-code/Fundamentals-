---
name: ingest-schedule
description: Ingests academic syllabi, exam schedules, and milestone date changes from verified sources into semester state, WBS backlog, Google Calendar using the mandatory Double-Event Rule, and Google Tasks. Use when registering new courses, onboarding exam calendars, or updating confirmed evaluation dates and times.
---

# Ingest Schedule (Ingesta Macro de Programas e Hitos)

## Invariantes Duros
1. **Cero suposiciones sobre fuentes:** Verificar fechas, horas, ponderaciones y reglas leyendo los documentos reales del curso antes de proponer cambios.
2. **Validación de `calendarId` y `tasklistId`:** Leer `state/semester_state.json` para usar exclusivamente calendarios `calendars.read_write` y listas de `google_tasks_lists`. Nunca escribir en `calendars.read_only`.
3. **Regla de Doble Evento y Enrutamiento (`ADR-011`, OBLIGATORIA para todo hito Nivel 2):**
   - **(a) Evento all-day libre en calendario del curso (`<SIGLA>`):** `allDay: true`, `availability: "AVAILABILITY_FREE"`, bloque YAML con `wbs_id: <ID>-HITO-ALLDAY`.
   - **(b) Bloque horario ocupado en calendario `Horario`:** `eventType: "DEFAULT"`, `availability: "AVAILABILITY_BUSY"`, bloque YAML con `wbs_id: <ID>-HITO-SLOT`.
   - Guardar ambos IDs (`hito_allday_event_id`, `hito_slot_event_id`) y su calendario (`allday_calendar`, `slot_calendar`) en `state/wbs_backlog.json`.
4. **Regla de Horarios Confirmados:**
   - Para **I1, I2 y controles** sin hora explícita, asumir inicio `17:30` en adelante solo si el curso sigue horario estándar UC y marcarlo para confirmación.
   - Para **I3, exámenes finales (incluido ECF) o entregas con hora distinta**, **ABORTAR y preguntar al usuario** si falta la hora confirmada en fuente oficial.
5. **Bloque YAML obligatorio en todo evento:** Todo evento creado en Google Calendar debe llevar al pie de `description`:
   ```yaml
   ---
   wbs_id: <ID>
   task_id: <TASK_ID o pending>
   course: <SIGLA>
   mode: <HITO | DEEP_WORK | DEEP_WORK_OR_INSIGHT>
   tier: <CRITICAL_PLUS | CRITICAL | STANDARD>
   dod: <Definition of Done>
   ```
6. **Convención Google Tasks (Híbrido `ADR-011`):** Crear hitos Nivel 2 en la lista del curso (`<SIGLA>`) con prefijo ordenable `[HITO|<TIER>|<SIGLA>][<WBS-ID>] Título` y `deadlineDate`. **No pasar `parentTaskId`** (el MCP de Google Tasks no lo expone); persistir toda jerarquía padre-hijo en `state/wbs_backlog.json`. (Los bloques ejecutables activos `7–14 d` van en `Mis tareas` / `~default`).
7. **Planning Mode + Request Review:** Presentar el plan de ingesta y diff exacto para aprobación humana antes de mutar Calendar, Tasks o archivos de estado.
8. **PowerShell + `python`:** Usar Windows PowerShell 5.1 y `python` exclusivamente (no usar otros alias de intérprete, schedulers Unix ni utilidades POSIX).

---

## Paso 0 — Sincronización Multi-PC
Si existe remoto `origin` configurado:
```powershell
git remote -v
git pull --rebase
```

---

## Paso 1 — Verificación de Fuentes y Estado
1. Leer `state/semester_state.json` y `state/wbs_backlog.json`.
2. Leer los archivos reales del programa/calendario de evaluaciones (por ejemplo, en `courses/<SIGLA>/raw/` o `Respaldo/`) y extraer:
   - Fecha exacta, hora de llegada, hora de inicio, hora de término.
   - Si algún dato de `I3`, examen final o entrega especial falta o es ambiguo: **DETENERSE y preguntar al usuario** antes de continuar.
   - Reglas operativas (ej. `no_penalty_wrong_answer`, `allowed_materials`, `study_window`, `blackout_windows`).

---

## Paso 2 — Propuesta de Ingesta (Gate de Aprobación)
Presentar al usuario (en Artifact o resumen estructurado según tamaño del diff):
- Cambios propuestos en `state/semester_state.json` (`courses.<SIGLA>`, `exams`, `modules`, `study_window`, `blackout_windows`).
- Entregables y paquetes propuestos en `state/wbs_backlog.json` (`wbs_id`, `due_date`, `freeze_date`, `ccpm_buffer_hours_total`).
- Lista exacta de **Doble Eventos** (`<ID>-HITO-ALLDAY` + `<ID>-HITO-SLOT`) con su `calendarId` `read_write` destino y bloque YAML.
- Lista de Google Tasks con prefijo `[WBS-ID]` y `tasklistId` destino.

**Esperar aprobación explícita antes de ejecutar escrituras.**

---

## Paso 3 — Ejecución Idempotente y Persistencia
Una vez aprobado:
1. Verificar con `google-calendar:list_events` y `google-tasks:list_tasks` si ya existen eventos/tareas con el mismo `wbs_id` para evitar duplicados.
2. Crear/actualizar tareas de hito en `google_tasklist_id` del curso (`<SIGLA>`) usando prefijo `[HITO|<TIER>|<SIGLA>][<WBS-ID>]` y `deadlineDate` (sin `parentTaskId`). Guardar `google_parent_task_id` en `state/wbs_backlog.json`.
3. Crear/actualizar los dos eventos por hito usando sus calendarios `read_write` diferenciados:
   - Evento 1 (en calendario del curso `<SIGLA>`): `allDay: true`, `availability: "AVAILABILITY_FREE"`, `wbs_id: <ID>-HITO-ALLDAY`.
   - Evento 2 (en calendario `Horario`): `eventType: "DEFAULT"`, `availability: "AVAILABILITY_BUSY"`, `wbs_id: <ID>-HITO-SLOT`.
   Guardar `hito_allday_event_id` y `hito_slot_event_id` en `state/wbs_backlog.json`.
4. Validar que `state/semester_state.json` y `state/wbs_backlog.json` parsean limpio:
```powershell
python -m json.tool state\semester_state.json > $null
python -m json.tool state\wbs_backlog.json > $null
```
5. Si `git_sync.push_on_closure` es `true` y existe remoto `origin`:
```powershell
git add state/semester_state.json state/wbs_backlog.json
git commit -m "chore(ingest-schedule): ingesta de hitos y WBS"
git push
```
