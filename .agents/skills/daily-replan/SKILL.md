---
name: daily-replan
description: Runs the 5-minute daily closure and replanning workflow, capturing compact per-block outcomes, updating dual progress and telemetry, absorbing partial work into Weekly Buffers, checking 72h Emergency Mode triggers, and syncing state via Git. Use at the end of a study day or when replanning tomorrow's morning Deep Work block.
---

# Daily Replan (Cierre Diario de 5 Minutos)

## Invariantes Duros
1. **Un solo canal de bitácora:** Prohibido crear diarios, notas diarias o bitácoras paralelas fuera de `/daily-replan` y `logs/system_telemetry.json`.
2. **Progreso Dual Independiente:** Actualizar `teoria_pct` y `ejercicios_pct` por separado en `state/semester_state.json`; nunca mezclarlos en un porcentaje único.
3. **Captura compacta sin fricción:** Una línea por bloque del día; pedir motivo breve + `Ready-to-Resume` **únicamente** cuando el bloque sea `PARTIAL` o `FRICCION`.
4. **Respeto a calendarios `read_only` y ventanas bloqueadas:** Nunca modificar calendarios listados en `calendars.read_only`, nunca agendar en `blackout_windows`, y respetar `avoid_night_study: true` y `sleep_floor_hours: 7.5`.
5. **Planning Mode + Request Review:** Presentar el diff propuesto de estado, calendario y tareas para aprobación antes de ejecutar escrituras en Google Calendar o Google Tasks.
6. **PowerShell + `python`:** Todos los comandos locales se ejecutan en Windows PowerShell 5.1 usando `python` exclusivamente (no usar otros alias de intérprete, schedulers Unix ni utilidades POSIX).

---

## Paso 0 — Sincronización Multi-PC (Inicio de Sesión)
Verificar en PowerShell si existe un remoto configurado antes de leer estado:
```powershell
git remote -v
```
Si `origin` está configurado y `git_sync.pull_on_session_start` es `true` en `state/semester_state.json`:
```powershell
git pull --rebase
```

---

## Paso 1 — Lectura de Estado y Horizonte 48 h
1. Leer:
   - `state/semester_state.json`
   - `state/wbs_backlog.json`
   - `logs/system_telemetry.json`
2. Consultar `google-calendar:list_events` para **hoy + próximas 48 horas** en `Horario`, calendarios por curso y calendarios `read_only` para detectar choques reales, eventos personales y el próximo Weekly Buffer disponible.
3. Consultar `google-tasks:list_tasks` en `Mis tareas` (`~default`) y las listas de hitos por curso para verificar tareas pendientes/vencidas.

---

## Paso 2 — Lista de Chequeo y Captura Compacta (1 Línea por Bloque)
Mostrar la lista de chequeo de los bloques planificados hoy. Solicitar al usuario **1 línea compacta por bloque** con:
- **Estado:** `DONE` | `PARTIAL`
- **Duración real (`actual_min`):** minutos efectivos trabajados
- **Avance concreto:** módulo/asignatura y progreso en `Teoría` vs `Ejercicios`
- **Señal de utilidad:** `UTIL` | `NEUTRO` | `FRICCION`
- **Solo si `PARTIAL` o `FRICCION`:**
  - Motivo breve (RFV / causa operativa)
  - **`Ready-to-Resume`:** punto exacto de reanudación (ejercicio, página o micro-paso siguiente)

---

## Paso 3 — Evaluación de Disparadores de Modo Emergencia (72 h)
Evaluar automáticamente si se cumple cualquiera de los 4 disparadores:
1. **Sueño insuficiente:** 2 noches consecutivas con `< 6.5` horas de sueño.
2. **Compresión de hitos:** `>= 2` hitos/entregas en los próximos `5` días.
3. **Saturación de backlog:** `>= 10` tareas vencidas en Google Tasks.
4. **Bloqueo matinal:** 2 días consecutivos fallando el primer bloque `DEEP_WORK`.

Si algún disparador está activo y `capacity_policy.emergency_mode_active` es `false`, incluir en la propuesta de revisión activar Modo Emergencia por 72 h (`emergency_mode_active: true`, `emergency_mode_until` en ISO-8601 a +72 h, registro en `emergency_activations` de `logs/system_telemetry.json`, y congelamiento de tareas no críticas hacia `Congelado_Post_Crisis`).

---

## Paso 4 — Propuesta de Diff (Gate de Aprobación)
Antes de mutar Google Calendar o Google Tasks, presentar un resumen breve para aprobación del usuario con:
1. Actualizaciones a `state/semester_state.json` (`teoria_pct`, `ejercicios_pct`, y Modo Emergencia si aplica).
2. Actualizaciones a `state/wbs_backlog.json` (`actual_min`, `status`, consumo de `ccpm_buffer_hours_consumed`, `ready_to_resume`).
3. Absorción de remanentes `PARTIAL` en el próximo **Weekly Buffer** (`colorId: "10"`, en calendario **`Horario`**) sin desplazar en cascada (efecto dominó) los bloques `DEEP_WORK` ya fijados, respetando `blackout_windows` y `avoid_night_study`.
4. Tareas de Google Tasks a marcar completadas con `google-tasks:complete_task`.
5. Confirmación del **primer bloque de mañana** (hora de inicio, calendario `read_write`, modo y su **DoD** concreto).

---

## Paso 5 — Ejecución, Telemetría y Cierre Git
Una vez aprobado:
1. Actualizar `state/semester_state.json` y `state/wbs_backlog.json`.
2. Registrar el cierre en `logs/system_telemetry.json` dentro de `daily_closures` (fecha, bloques, `actual_min`, `UTIL`/`NEUTRO`/`FRICCION`, `ready_to_resume` si aplica) y actualizar contadores en `artifact_utility_summary`.
3. Ejecutar las llamadas aprobadas a `google-tasks:complete_task` y `google-calendar:create_event` / `update_event` en **`Horario`** (con `eventType: "DEFAULT"`, `availability: "AVAILABILITY_BUSY"` para estudio/buffer y el bloque YAML con `wbs_id:` al pie de `description`).
4. Confirmar explícitamente al usuario el arranque del primer bloque de mañana con su DoD.
5. Si `git_sync.push_on_closure` es `true` y existe remoto `origin`:
```powershell
git status
git add state/semester_state.json state/wbs_backlog.json logs/system_telemetry.json
git commit -m "chore(daily-replan): cierre diario YYYY-MM-DD"
git push
```
