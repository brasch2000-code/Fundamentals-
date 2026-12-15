# 02 · Operación Rolling Wave, Crono-Arquitectura y Piloto `FUNDAMENTALS`

> **Propósito:** Especificar la operación diaria/semanal en 3 horizontes, los límites biológicos y de capacidad, el Modo Emergencia automático de 72 h y el calendario del piloto `FUNDAMENTALS`.

---

## 1. Flujo Rolling Wave en Tres Horizontes

El sistema planifica en ondas sucesivas para evitar planes rígidos que colapsan ante la incertidumbre del semestre:

| Horizonte | Cadencia / Skill | Alcance | Regla clave |
| :--- | :--- | :--- | :--- |
| **Macro** | Inicio de curso / nuevo hito | Hitos Nivel 2 (`I1`, `I2`, `I3`, `Examen`, entregas) | Backcasting desde fechas oficiales + búferes CCPM + Doble Evento en Calendar. |
| **Meso** | Semanal (`/weekly-audit`, Dom 18:00) | Próximos 7 días en paquetes Nivel 3 (45–90 min) | `ρ ≤ 0.80` (`≤ 26 h/sem`), `WIP ≤ 3`, recalibración de factores y Fever Chart. |
| **Micro** | Diario (`/daily-replan`, cierre de jornada) | Bloques del día + próximas 48 h | Cierre binario (`DONE`/`PARTIAL`), RFV, *Ready-to-Resume*, absorción en buffer y Telemetría Híbrida. |

### Rutina Diaria (`/daily-replan`) — 5 Minutos Humanos
1. **Lectura de estado:** El agente lee `state\wbs_backlog.json`, ejecuta/revisa `python scripts\scan_changes.py` y consulta eventos del día y próximas 48 h.
2. **Telemetría Híbrida (único punto de registro):** El estudiante reporta en una línea por bloque `DONE (min_reales)` o `PARTIAL + código RFV + nota Ready-to-Resume` (punto exacto y primera acción física de mañana) más registro mínimo de sueño/energía. Prohibido mantener diarios paralelos.
3. **Reabsorción sin efecto dominó:** Los paquetes `DONE` se cierran; los `PARTIAL` o perdidos se derivan al próximo **Weekly Buffer** (`colorId: "10"`) sin empujar en cascada los bloques fijos de mañana, actualizando `ccpm_buffer_hours_consumed`.
4. **Arranque sin fricción:** Queda fijado el primer bloque analítico de mañana con su DoD binario visible.

### Rutina Semanal (`/weekly-audit`) — Domingo 18:00
1. **Auditoría de KPIs:** Reconciliación de Tasks/Calendar vs. `wbs_backlog.json`, cálculo de PPC (Porcentaje de Paquetes Completados), distribución RFV y estado del Fever Chart.
2. **Recalibración y Triage:** Actualización de factores de estimación y evaluación de carga (`ρ ≤ 0.80`, `WIP ≤ 3`).
3. **Descomposición WBS:** Nuevos entregables pasan por verificación de fuente (todos los sub-ítems) y se parten en paquetes de 45–90 min con DoD verificable.
4. **Despacho diferencial (con `Request review`):** Se presenta el plan semanal en artefacto; tras aprobación humana se actualiza Calendar/Tasks, se guarda `logs\weekly_audit.md` y se cierra con `git commit` + `git push`.

---

## 2. Crono-Arquitectura y Límites Biológicos

La restricción real del semestre no son las horas del reloj, sino la acumulación de fatiga prefrontal y el costo de cambio de contexto:

- **Presupuesto semanal:** Tasa de ocupación `ρ ≤ 0.80` sobre capacidad autónoma neta (`≤ 26.0 h/sem` planificadas); `WIP ≤ 3` entregables simultáneos.
- **Techo diario de alta densidad:** Máximo **2 bloques analíticos** (75–90 min o paquetes 45–90 min) en el pico circadiano + **1 bloque opcional** de baja densidad en la tarde (`≤ 4 h/día` de trabajo analítico de alta densidad).
- **Horarios iniciales del piloto:** Bloque 1 en ventana matutina (`~10:00–11:30`) y Bloque 2 en ventana vespertina (`~15:00–16:30`). **Evitar estudio nocturno** para proteger arquitectura del sueño y consolidación de memoria.
- **Tramos intrabloque:** En materia densa o resolución pesada, dividir internamente en tramos **45/10** o **50/10** (45–50 min de foco estricto + 10 min de descanso).
- **Piso biológico y pausas reales:** Garantizar **7.5–8 h** continuas en cama, corte estricto de cafeína ≥ 6 h antes de dormir y pausas reales **sin celular ni pantallas dopaminérgicas** (caminar, hidratarse, descanso visual).

---

## 3. Prioridad de Bloques Extra Según Días Restantes (`T`)

Cuando el estudiante completa su bloque Core antes de tiempo o dispone de un bloque Extra, la selección depende estrictamente de los días restantes hasta la evaluación (`T`):

| Ventana temporal | Contenido prioritario del Bloque Extra | Prohibición |
| :--- | :--- | :--- |
| **`T ≥ 7` días** | **Amplitud:** ejercicios de `raw\otros_semestres\`, bibliografía técnica y guías complementarias. | Saltarse la calibración del profesor actual. |
| **`3 ≤ T ≤ 6` días** | **Convergencia:** ayudantías actuales pendientes + adelantar Core del día siguiente + ítems por tema de simulacros a medida. | Dispersarse en material viejo no alineado al formato del curso. |
| **`T ≤ 2` días** | **Precisión terminal:** exclusivamente simulacros cronometrados + revisión de `04_error_log.md` + Guía 80/20. | Introducir material externo nuevo o lecturas extensas. |

---

## 4. Modo Emergencia Automático (72 Horas)

Ante sobrecarga aguda, el sistema conmuta a **degradación elegante** durante **72 horas** (o hasta concluir la semana de certámenes) para impedir el abandono total:

### Disparadores Objetivos de Activación
Se activa automáticamente si se cumple cualquiera de estas tres condiciones:
1. **Déficit de sueño:** Dos noches consecutivas con `< 6.5 h` en cama.
2. **Compresión evaluativa:** `≥ 2` certámenes o entregas críticas dentro de una ventana de 5 días.
3. **Fallo operativo sostenido:** Dos jornadas seguidas fallando el primer bloque profundo o `≥ 10` tareas vencidas acumuladas en Google Tasks.

### Invariantes de Ejecución en Emergencia
1. **Piso biológico intocable:** `≥ 7.5 h` en cama, pausas sin celular y 5 min de respiración/suspiro cíclico si hay bloqueo ansioso al arrancar.
2. **Partición mínima de agenda:** Barrer ítems secundarios/vencidos de Tasks hacia `Congelado_Post_Crisis` y dejar visible una lista de máximo **3 tareas diarias** formuladas como micro-arranque físico de 5 min. En Calendar, reducir a **1 único bloque profundo innegociable** (60–90 min) en el pico circadiano; todo bloque adicional cuenta como excedente positivo.
3. **Contracción de Antigravity:** Mantener `config_freeze_enabled: true`, prohibir enjambres paralelos y limitar al agente a práctica de recuperación o verificación de tests/compilación.

### Protocolo de Salida y Retorno a Operación Nominal
No se retorna al día siguiente de rendir el examen. La salida exige dos pasos secuenciales:
1. Completar **3 noches consecutivas con `≥ 8 h` en cama** bajo carga logística liviana.
2. Ejecutar una revisión dominical de 15 min para purgar `Congelado_Post_Crisis`, descartar pendientes caducos y restablecer los bloques nominales **sin jornadas maratónicas compensatorias**.

---

## 5. Diseño Piloto: `FUNDAMENTALS` (ECF UC C2013/C2020)

El primer curso operativo valida el sistema completo bajo restricciones reales de calendario y descanso:

| Tramo / Fecha | Estado y Régimen | Objetivo operativo |
| :--- | :--- | :--- |
| **`2026-12-17` → `2027-02-04`** | Preparación fuerte activa | Ejecutar las 4 etapas STEM sobre el temario `FUNDAMENTALS` (bloques `~10:00–11:30` y `~15:00–16:30`, 45/10 o 50/10), acumular `04_error_log.md`, consolidar Anki FSRS-6 y rendir **simulacros cronometrados** antes del receso. |
| **`2027-02-05` → `2027-02-23`** | **Bloqueo estricto de vacaciones (`0` estudio)** | Descanso total protegido. Prohibido agendar bloques de estudio, generar simulacros o exigir sesiones nuevas. |
| **`2027-02-24`** | Reactivación liviana pre-examen | Repaso suave con **Guía 80/20 PDF**, checklist de signos/unidades y revisión breve de errores críticos; proteger sueño previo. |
| **`2027-02-25` y `2027-02-26`** | **Pruebas oficiales ECF UC (C2013/C2020)** | Rendición en formato oficial (doble evento en Calendar para cada fecha). Tras el cierre, ejecutar `cycle-postmortem`. |
