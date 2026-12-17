# 03 · Integraciones MCP (Google Workspace) y Anki FSRS-6

> **Propósito:** Documentar las restricciones reales verificadas de los servidores MCP `google-calendar` y `google-tasks`, el inventario de calendarios/listas, la codificación de eventos y el protocolo Anki FSRS-6.

---

## 1. Restricciones Verificadas de Google Calendar y Tasks MCP

Las integraciones deben respetar estrictamente los esquemas reales expuestos por `google-calendar` y `google-tasks` (verificados en sus definiciones de herramientas MCP):

| Capacidad / Campo | Restricción real verificada en MCP | Solución obligatoria en `academic-ops` |
| :--- | :--- | :--- |
| **Descripción y jerarquía en Tasks** | `google-tasks:create_task` usa el campo `description` (máx. 8192 caracteres, no `notes`) y **no expone `parentTaskId`** para crear subtareas anidadas. | Codificar jerarquía con prefijo `[ID]` en `title` (ej. `[FUND-U1.2] ...`) y mantener el árbol padre-hijo en `state\wbs_backlog.json`. |
| **Fechas y horas en Tasks** | `deadlineDate` solo soporta fecha (`YYYY-MM-DD`) y las fechas en Tasks no ofrecen control fiable de bloques horarios en agenda. | Usar Tasks solo para registro de entregables/fechas límite (`deadlineDate`); toda planificación horaria vive exclusivamente en **Google Calendar**. |
| **Metadatos en Calendar** | `google-calendar:create_event` **no expone `extendedProperties`**. | Embeber un **bloque YAML estándar al pie de `description`** en todo evento creado por el agente. |
| **Tipo de evento `FOCUS_TIME`** | Falla en cuentas personales `@gmail.com` sin licencia Google Workspace paga. | Usar siempre `eventType: "DEFAULT"` con `availability: "AVAILABILITY_BUSY"` para bloques de trabajo protegido. |

---

## 2. Convenciones de Eventos en Google Calendar

### Bloque YAML Obligatorio en `description`
Todo evento creado por Antigravity en calendarios `read_write` debe terminar con este bloque YAML parseable para conciliación determinista (validado por `.agents\guard_mcp.py`):

```yaml
---
wbs_id: FUND-U1.2
task_id: TSK-0012
course: FUNDAMENTALS
mode: DEEP_WORK
tier: CRITICAL_PLUS
dod: "10 problemas resueltos en papel sin pauta y errores en 04_error_log.md"
```

### Mapa Semántico de `colorId`
El color en Google Calendar codifica **modo cognitivo y criticidad SRE**, nunca la asignatura:

| `colorId` | Nombre Google | Significado operativo |
| :--- | :--- | :--- |
| **`11`** | Tomato | `DEEP_WORK` en cursos prioridad `P0: CRITICAL_PLUS` |
| **`9`** | Blueberry | `DEEP_WORK` en cursos `P1: CRITICAL` |
| **`7`** | Peacock | `SHALLOW_WORK` / lotes mecánicos (formato, triaje, trámites) |
| **`10`** | Basil | `Weekly Capacity Buffer` y `Project Buffer` (absorción de replanificación) |
| **`8`** | Graphite | Clases presenciales, traslados, compromisos fijos y bloques `OPTIONAL_EXTRA` (`AVAILABILITY_FREE`) |

### Regla de Doble Evento y Enrutamiento Multi-Calendario (`ADR-011`)
Todo bloque o hito con **hora de inicio y fin** va en el calendario **`Horario`** (para permitir apagar todos los bloques horarios con 1 clic en la vista móvil/web), mientras los calendarios por curso (`<SIGLA>`) alojan **solo eventos `allDay`**. Cada evaluación o hito oficial (Nivel 2) crea **dos eventos enlazados**:
1. **`<ID>-HITO-ALLDAY`** (en el calendario del curso `<SIGLA>`): Evento de día completo (`allDay: true`, `availability: "AVAILABILITY_FREE"`). Sirve como marcador visual sin bloquear el día.
2. **`<ID>-HITO-SLOT`** (en el calendario **`Horario`**): Evento con horario real (`availability: "AVAILABILITY_BUSY"`).
   - **Regla horaria:** Default `≥ 17:30` para **I1, I2 y controles**.
   - **Regla de seguridad:** Para **I3, exámenes finales o cualquier horario distinto**, **abortar creación automática y preguntar explícitamente al usuario** antes de agendar.

---

## 3. Inventario de Calendarios y Google Tasks Híbrido (`ADR-011`)

La política de permisos y enrutamiento se declara en `state\semester_state.json` y es aplicada por `.agents\guard_mcp.py`:

### Calendarios
- **Solo lectura (`read_only`):** Incluye `Planning, Efficiency` (y calendarios personales/externos de referencia). El agente los consulta para detectar colisiones (`list_events` / `suggest_time`), pero tiene **prohibido crear, modificar o borrar** eventos en ellos.
- **Lectura y escritura (`read_write`):**
  - `Horario`: **Todos los eventos con horario** (bloques Core, Buffer, Audit, Opcionales `FREE`, clases y `<ID>-HITO-SLOT` de exámenes/entregas).
  - `FUNDAMENTALS` (y futuros `<SIGLA>`): **Solo eventos Todo el día (`allDay`)** — hitos `<ID>-HITO-ALLDAY` y ventanas largas (como vacaciones).
  - `Ayudantias`: Módulos propios de ayudantías cuando corresponda.

### Listas de Google Tasks (Modelo Híbrido Móvil)
- `Mis tareas` (`~default`) — Vista principal unificada en el teléfono (orden **"Por fecha"** + filtro opcional **★ Destacadas**): concentra **todas las tareas ejecutables activas (7–14 días)**, buffers, auditorías, rutinas recurrentes y menú semanal opcional de **todos los ramos**, identificadas con prefijo de prioridad y ramo:
  - `[P0|<SIGLA>][WBS-ID] ...` / `[P1|<SIGLA>][WBS-ID] ...` (bloques y entregables activos)
  - `[BUF|<SIGLA>]`, `[AUDIT|<SIGLA>]`, `[RUTINA|<SIGLA>]`, `[OPT|<SIGLA>]`
- `<SIGLA>` (ej. `FUNDAMENTALS`) — Guarda **únicamente hitos oficiales / pruebas / entregas** de largo plazo con `deadlineDate` y prefijo `[HITO|<TIER>|<SIGLA>][WBS-ID] ...`.
- `00-INBOX` — Captura rápida sin clasificar para triaje posterior.
- `Congelado_Post_Crisis` — Cuarentena de ítems diferidos durante Modo Emergencia.

---

## 4. Protocolo Anki FSRS-6 (Importación Manual)

Anki se gestiona **sin servidor MCP externo**, mediante generación controlada de `courses\<SIGLA>\workspace\06_anki_staging.tsv` e importación manual del estudiante (`File > Import`) hacia el mazo `AcademicOps::<SIGLA>`.

### Parámetros Recomendados de FSRS-6

| Parámetro en Anki | Valor operativo | Regla de uso |
| :--- | :--- | :--- |
| **FSRS** | Activado (global) | Activar en Opciones de mazo; desactivar `Reschedule cards on change` al migrar. |
| **Learning / Relearning steps** | `10m` (o `1m 10m`) | Siempre `< 1 día`; nunca usar pasos `1d` o `23h` que interfieren con FSRS. |
| **Desired retention (normal)** | `0.88–0.90` | Bajar a `0.85` si la cola satura; nunca superar `0.97`. |
| **Pre-certamen** | `0.90–0.92` y `Max interval = T_examen / 2` | Acota intervalos al horizonte del examen sin disparar repasos extremos. |
| **Optimización** | `Optimize FSRS parameters` 1 vez/mes | O al duplicar el historial de repasos en el preset cuantitativo dedicado. |
| **Calificación** | Solo `Again` ante olvido real | `Hard` cuenta como aprobado en FSRS; si hay duda, usar régimen binario `Again`/`Good`. |
| **Sesión diaria** | Micro-sprints de **10–12 tarjetas** (~4–5 min) | Evita abandono bajo fatiga al cierre de bloques o post-Error Log. |

### Especificación Técnica de `06_anki_staging.tsv`
- **Tope duro:** Máximo **`10` notas por archivo/lote**, detenido en `Request review` antes de importar.
- **Separador y cabeceras obligatorias (UTF-8 plano):**
  ```text
  #separator:Tab
  #html:true
  #notetype column:1
  #deck column:2
  #tags column:7
  #columns:NoteType	Deck	CardID	Front	Back	Fuente	Tags
  ```
- **Saneamiento obligatorio de contenido:**
  - Usar exclusivamente MathJax de Anki: `\(...\)` en línea y `\[...\]` en bloque (**prohibido** `$` y `$$` dentro del TSV).
  - Escapar HTML reservado cuando `#html:true` está activo: `<` como `&lt;`, `>` como `&gt;`, `&` como `&amp;`.
  - Usar `<br>` para saltos de línea dentro de un campo.
  - En clozes `{{cN::...}}`, insertar un espacio entre llaves de cierre contiguas (`} }`) para que `\frac{}{}` o `\sqrt{}` no cierren prematuramente el cloze (ejemplo: `{{c1::\(\frac{1}{\sqrt{LC} }\)}}`).

### Control de Daños en Semanas de Certámenes (Mazos Filtrados)
Ante backlog acumulado (`> 300` vencidas), **prohibido** cambiar fechas manualmente o resetear el mazo. Ejecutar:
1. Fijar `New cards/day = 0` temporalmente y umbral de *leech* en 3–4 fallos con acción `Suspend`.
2. Crear 3 **Mazos Filtrados** con `Reschedule cards based on my answers = ON`:
   - **1. Vencidas recientes (Just Due):** `is:due prop:due>-7` (orden predeterminado / *Relative overdueness*, completar al 100%).
   - **2. Prioridad certamen inminente:** `is:due tag:ramo_certamen_actual` (orden *Ascending Retrievability*).
   - **3. Drenaje de deuda antigua (Catch-up):** `is:due prop:due<=-7 -tag:ramo_certamen_actual` (orden *Descending Retrievability*, tope 30–50/día).
3. Al cerrar cada sesión, reconstruir (*Rebuild*) o vaciar las tarjetas graduadas antes del día siguiente.
