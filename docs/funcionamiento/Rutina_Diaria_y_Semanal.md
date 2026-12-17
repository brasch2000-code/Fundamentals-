# Rutina Diaria y Semanal — Cómo Operar el Sistema en Antigravity

> **Propósito:** Aclarar sin tecnicismos qué tienes que hacer en Antigravity cada día y cada domingo, cómo funcionan los recordatorios en Google Tasks y qué necesitas en tu segundo PC.

---

## 1. Tres Reglas Simples (Chat, Comandos y Memoria)

1. **No tienes que usar siempre este mismo chat:** Toda la memoria del sistema vive en los archivos de `D:\Fundamentals` (`state/`, `logs/`, `courses/`). Puedes abrir un **chat nuevo** cada día o cada domingo dentro del workspace `D:\Fundamentals` (y usar `/compact` solo si un chat muy largo empieza a llenarse).
2. **No hace falta memorizar comandos exactos:** Aunque las skills se llaman `daily-replan` y `weekly-audit`, basta escribir en **lenguaje natural**, por ejemplo:
   - `"Hagamos el cierre diario"`
   - `"Hagamos el weekly audit del domingo"`
   - `"Terminé los ejercicios antes, generemos la siguiente unidad"`
3. **Siempre hay revisión antes de aplicar cambios:** El agente trabaja en *Planning Mode + Request review*: primero te muestra qué va a agendar o compilar y tú apruebas antes de tocar Google Calendar, Tasks o nuevos PDFs.

---

## 2. Rutina Diaria — 5 Minutos (Lun–Vie ~16:45)

Al terminar tus bloques de estudio (o a la mañana siguiente si no pudiste conectarte), abre Antigravity en `D:\Fundamentals` y escribe **"Hagamos el cierre diario"** con un mensaje corto como este:

```text
Bloque mañana (FUND-S1.2): DONE, 85 min, UTIL. Teoría al 100%, resolví P1-P3.
Bloque tarde (FUND-S1.3): PARTIAL (quedé en P5 por falta de tiempo), 90 min, FRICCION en Bayes.
Anoté 2 errores en 04_error_log.md.
```

### Qué hace el agente en esos 5 minutos
- Actualiza tu avance real (`Teoría` / `Ejercicios`) en `state/semester_state.json` y la telemetría en `logs/system_telemetry.json`.
- Si algún bloque quedó en `PARTIAL` o no pudiste estudiar ese día, lo absorbe automáticamente en el **Buffer del sábado (`10:00–11:30`)** o recalibra mañana (no pierdes el sistema por faltar un día).
- Si agregaste entradas nuevas en `04_error_log.md`, compila un lote de Anki (`<= 10` tarjetas) en `06_anki_staging.tsv` para tu revisión.
- Ejecuta `git commit` + `git push` para que todo quede sincronizado con tu otro PC.

*Nota:* Si un día de vacaciones no pudiste estudiar nada, omite el cierre o avísalo al día siguiente en 1 línea; el sistema está pensado para absorber días irregulares mediante la Capa 2 (Buffer).

---

## 3. Rutina Semanal — 30 a 45 Minutos (Domingos ~18:00)

Cada domingo alrededor de las `18:00` (después de que termina la ventana semanal de *Config Freeze* si hay ajustes de reglas), abre Antigravity en `D:\Fundamentals` y escribe **"Hagamos el weekly audit"**.

### Qué ocurre paso a paso
1. **Revisión automática de archivos (`scan_changes.py`):** Detecta apuntes, pautas o archivos nuevos que hayas agregado sin gastar tokens.
2. **Métricas reales de la semana:** Calcula cumplimiento (`PPC`), brechas activas de tu `04_error_log.md` y horas útiles vs. fricción (`UTIL` vs `FRICCION`). Te pregunta en 1 línea qué sobró o qué faltó.
3. **Construcción de la semana siguiente:** Con base en tu desempeño real (y no un plan rígido ciego), el agente propone y tú apruebas:
   - Los **nuevos cuadernillos PDF, hints graduados, sets intercalados o simulacros** para los ramos que siguen (`ICS1513`, `IIC1103`, `FIS1514`, etc.).
   - Los **12 nuevos bloques en Google Calendar y Google Tasks** (Lun–Vie Core + Buffer sábado + Audit domingo).
4. **Sync automático:** Sube todos los PDFs y el nuevo estado a GitHub para que el lunes estén listos en ambos PCs.

*¿Y si terminas todo antes del viernes?* No tienes que esperar al domingo: entra al chat en mitad de semana y pide generar la unidad siguiente bajo demanda.

---

## 4. Tus Tareas Recordatorio en Google Tasks

Quedaron configuradas en tu lista principal **`Mis tareas`** (vista móvil unificada ordenada **Por fecha**, con prefijos `[RUTINA|FUND]` y `[AUDIT|FUND]`) e incluyen la guía rápida en su descripción:

| Tarea en `Mis tareas` | Cuándo suena / aparece | Vigencia |
| :--- | :--- | :--- |
| `[RUTINA|FUND][FUND-DAILY-REPLAN] Cierre diario de estudio (5 min)` | Lunes a Viernes `16:45` | `2026-12-17` -> `2027-02-04` |
| `[AUDIT|FUND][FUND-AUDIT-W1] Weekly Audit + Generacion Semana 2` | Domingo `18:00` (Semana 1) | `2026-12-20` |
| `[RUTINA|FUND][FUND-WEEKLY-AUDIT] Auditoria semanal y generacion proxima semana` | Domingos `18:00` | `2026-12-27` -> `2027-01-31` |

*Nota multi-ramo:* En **`Mis tareas`** ves todas tus tareas activas (`[P0|FUND]`), buffers (`[BUF|FUND]`), opcionales (`[OPT|FUND]`) y rutinas de todos los cursos; en la lista dedicada **`FUNDAMENTALS`** quedan solo los 3 hitos oficiales del examen (`[HITO|P0|FUND]`).

---

## 5. ¿Necesito Tener Antigravity Funcionando Igual en el Otro PC?

Depende de cómo quieras usar tu segundo PC (detalle de instalación completo en [Guia_Otro_PC.pdf](file:///D:/Fundamentals/docs/output_pdf/Guia_Otro_PC.pdf)):

| Pregunta | **Modo A — Solo estudiar en el otro PC** | **Modo B — Operar completo también allá** |
| :--- | :--- | :--- |
| **¿Qué puedes hacer ahí?** | Leer PDFs (`output_pdf/`), estudiar con el Handbook, anotar errores en `04_error_log.md`, importar TSV en Anki y subir cambios con `git push`. | Todo lo del Modo A **más** ejecutar cierres diarios (`/daily-replan`), auditorías del domingo (`/weekly-audit`), compilar PDFs y actualizar Calendar/Tasks desde allá. |
| **¿Necesitas Antigravity instalado?** | **No.** Solo Git, lector PDF y (opcional) AnkiWeb. Haces el cierre diario/domingo al volver al PC principal. | **Sí.** Las reglas y skills (`AGENTS.md`, `.agents/skills/`, `state/`, `docs/`) **ya viajan solas por GitHub**. |
| **¿Qué debes configurar una vez aparte?** | Clonar el repo (`git clone`) y copiar solo `FE_Handbook_10-1_Version_ECF.pdf` si quieres. | Instalar Python 3.14+ y Typst, iniciar sesión en Antigravity 2.0 y copiar/autenticar `mcp_config.json` (OAuth Google Calendar/Tasks, que queda fuera de Git por seguridad). |

---

## 6. Dónde Está el Bloque Extra Opcional y Cómo Usarlo ("Llegar y Hacer")

Para no tener que adivinar ni buscar qué hacer cuando te sobra energía en la tarde, la **Capa 3 (Bloque Extra Opcional, 60–75 min)** vive en dos lugares sincronizados:

1. **En Google Calendar (`Horario`):** Aparece como eventos de color **gris (Graphite)** de `17:30–18:30` marcados como **Disponible / Libre** (solo los días sin topes; por ejemplo, nunca se crea sobre tu hora con `Psicóloga` del martes). Al apagar `Horario`, ocultas todos los bloques horarios de golpe dejando solo las evaluaciones Todo el día en `FUNDAMENTALS`.
2. **En Google Tasks (`Mis tareas`):** Aparece en **una única tarea semanal** llamada `[OPT|FUND][FUND-OPT-W<N>] Menu Bloque Extra Opcional Semana <N>` con la lista priorizada para toda la semana.

### Cómo usarlo en 10 segundos
- Si terminaste tus dos bloques Core y tienes energía antes de las `19:00`: abre el **evento gris de hoy** en el calendario `Horario` (trae la sugerencia concreta para ese día) o revisa el menú de `[OPT|FUND][FUND-OPT-W1]` en `Mis tareas` y toma la **primera opción pendiente** en orden (`T >= 7` días -> refuerzo de `Compilado_Guias_EYP1113.pdf`, preguntas oficiales de `2026-2_Guia_y_Botiquin_ECF_C2013-C2020.pdf`, práctica rápida de Handbook / Anki o ficha breve siguiente).
- **Cero deuda si lo saltas:** Como en Calendar figura como **Libre** y en Tasks no crea 4 tareas sueltas sino 1 menú semanal, si no lo haces **no te genera atrasos ni tareas vencidas** ni distorsiona tu cumplimiento (`PPC`). En cada `/weekly-audit` del domingo se renueva el menú de la semana siguiente.
