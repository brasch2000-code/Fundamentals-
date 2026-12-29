# HANDOFF — `academic-ops` (`D:\Fundamentals`)

> **Última actualización:** 2026-12-28 (ciclo `2026-2027-VERANO-FUNDAMENTALS`, `ADR-016`).

## 1. Estado Actual y Últimos Commits
- **Repositorio:** `https://github.com/brasch2000-code/Fundamentals-.git` (rama `main`).
- **Últimos commits previos:**
  - `cc0ce45` `feat(study-artifacts): ampliar distribuciones y practica P7-P11 en EYP1113`
  - `2b6a262` `chore(weekly-audit): cierre S1, plan progresivo 27.5+4, FIS1514 y Eval1 S2 (ADR-015)`
  - `3a9f1b9` `feat(study-ops): estructura estudio/ por tramo, guia teorica 5 bloques, plan maestro/semanal y fixes PDF (ADR-013/014)`
- **Cambio actual (`ADR-016` — Re-baseline Semana 3 + Carpetas Autocontenidas en `estudio\`):**
  - **Regla de Autocontención por Carpeta registrada en las 3 capas:** `AGENTS.md` (`4048` bytes `<= 4096`), `docs\wiki\00_arquitectura_y_frontera.md`, `docs\wiki\01_registro_decisiones_adr.md` (`ADR-016`), `.agents\skills\weekly-audit\SKILL.md` y `.agents\skills\study-artifacts\SKILL.md`.
  - Re-baseline limpio de Semana 2 → Semana 3 (inicio **Mar 29 dic `09:00`**) capitalizando avance real de `EYP1113` (`teoria_pct: 85`, `ejercicios_pct: 25`), preservando **`57,5 h` en `M2`** y **2 Simulacros de `110` preg.** (`30 → 45 → 65 → 110 → 110`), respetando `Psicóloga` (Mar `17:00`) y `Psiquiatra` (Mar 12 ene `09:00–10:25`), sin pausa en Año Nuevo (`31 dic – 1 ene`), vacaciones `5–22 feb` (`0 h` escritorio + `10 min/día` Anki móvil) y reactivación `23–24 feb` (`3 h` c/u).
  - **Cero referencias a `raw\` en planes:** `8` PDFs verificados compilados en `courses\FUNDAMENTALS\estudio\` (`00_Plan_Maestro`, `Plan_Semana_03`, `04_Banco_Oficial_EYP1113` + `Soluciones\`, `04_Banco_Oficial_FIS1514` + `Soluciones\`, `05_Set_Intercalado_01_EYP_FIS1514` + `Soluciones\`).
  - **Google Calendar `Horario` sincronizado (`18/18` eventos `SCHEDULED`):** `FUND-S3.1`..`S3.15` (`colorId: "11"`), `FUND-BUF-W3A/B` (`colorId: "10"`), `FUND-AUDIT-W3` (`colorId: "7"`), todos con `google_event_id` persistidos en `state\wbs_backlog.json` y metadatos `wbs_id:` en `description`. Evento `[BLACKOUT] Vacaciones FUNDAMENTALS` (`f35cdru8gnagn8f73hpoi3raoc`) actualizado en título/descripción manteniendo `allDay` (`2027-02-05` a `2027-02-23` exclusivo — ajustar fecha final visualmente a `2027-02-22` si se desea acortar el bloque gris en Calendar, ya que `gcalendar mutate update` no acepta `--all-day`).
  - **Google Tasks (`Mis tareas`, `~default`) sincronizado (`18/18`):** las `18` tareas activas de Semana 3 (`FUND-S3.1`..`S3.15`, `FUND-BUF-W3A/B`, `FUND-AUDIT-W3`) quedaron creadas con `scheduledDate`/`scheduledTime` (`America/Santiago`), sus `google_task_id` persistidos en `state\wbs_backlog.json` y enlazadas 1:1 en el campo `task_id:` de los `18` eventos correspondientes en Google Calendar `Horario`. Lista `FUNDAMENTALS` conserva únicamente los 3 hitos oficiales (`FUND-M1`, `FUND-M2`, `FUND-M3`).
  - **Nota:** `courses\FUNDAMENTALS\workspace\04_error_log.md` no se tocó (solo lectura para el agente).

## 2. Comandos Exactos de Validación y Compilación (PowerShell 5.1)
- **Sync y escaneo de corpus:**
  ```powershell
  git pull --rebase; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }; python scripts\scan_changes.py
  ```
- **Compilar bancos, set intercalado y planes (`ADR-016`):**
  ```powershell
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\01_M1_EYP1113_Probabilidades\04_Banco_Oficial_EYP1113.md --output courses\FUNDAMENTALS\estudio\01_M1_EYP1113_Probabilidades\04_Banco_Oficial_EYP1113.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\01_M1_EYP1113_Probabilidades\04_Pauta_Banco_Oficial_EYP1113.md --output courses\FUNDAMENTALS\estudio\01_M1_EYP1113_Probabilidades\Soluciones\04_Pauta_Banco_Oficial_EYP1113.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\02_M2_FIS1514_Dinamica\04_Banco_Oficial_FIS1514.md --output courses\FUNDAMENTALS\estudio\02_M2_FIS1514_Dinamica\04_Banco_Oficial_FIS1514.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\02_M2_FIS1514_Dinamica\04_Pauta_Banco_Oficial_FIS1514.md --output courses\FUNDAMENTALS\estudio\02_M2_FIS1514_Dinamica\Soluciones\04_Pauta_Banco_Oficial_FIS1514.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\99_Integracion_y_Simulacros\05_Set_Intercalado_01_EYP_FIS1514.md --output courses\FUNDAMENTALS\estudio\99_Integracion_y_Simulacros\05_Set_Intercalado_01_EYP_FIS1514.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\99_Integracion_y_Simulacros\05_Pauta_Set_Intercalado_01.md --output courses\FUNDAMENTALS\estudio\99_Integracion_y_Simulacros\Soluciones\05_Pauta_Set_Intercalado_01.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\00_General\00_Plan_Maestro_FUNDAMENTALS.md --output courses\FUNDAMENTALS\estudio\00_General\00_Plan_Maestro_FUNDAMENTALS.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\00_General\Plan_Semana_03.md --output courses\FUNDAMENTALS\estudio\00_General\Plan_Semanal\Plan_Semana_03.pdf
  ```
- **Tests de gobernanza:**
  ```powershell
  python -m pytest
  ```

## 3. Decisiones de Diseño, Fuentes y Reglas Clave (`ADR-016`)
- **Invariante de Autocontención:** prohibido citar rutas de `raw\` en planes semanales; todo ejercicio asignado vive en `estudio\<tramo>\04_Banco_Oficial_<SIGLA>.pdf` con pauta en `Soluciones\`.
- **Escudo ante Día Externo:** Bloque Ancla `45–60 min` (solo `3–4` ej. del banco oficial + 1 línea en `/daily-replan`).
- **3 Fusibles Plan B:** `16 h` buffers sáb enero, compresión `MAT` Sem 7 (`23 → 12 h`), `EVAL-03` (`65 → 40 preg.`).
- **Fuentes reales verificadas:** `2026-2_Guia_y_Botiquin_ECF_C2013-C2020.pdf`, `2026-1_Guia_y_Botiquin_ECF.pdf` (+ `.tex`), `Guia_Dinamica_Facil_Tanda1.pdf`, `Guia_Dinamica_Enunciados.pdf` y `AUDITORIA_SOLUCIONES_Dinamica.md` (evitando ejercicios con error de clave como `2018-2 P28/P29` o `2023-2 P17/P18`).

## 4. Trampas Técnicas Ya Resueltas (`scripts\compile_pdf.py` + Typst)
- **Identificadores multi-letra en modo math:** Typst trata `dtheta`, `OAB`, `OA`, `OB`, `Ax`, `f_{AB}` como variables desconocidas. Separar siempre con espacio (`d \theta`, `O A B`, `O A`, `O B`, `A x`, `f_{A B}`).
- **HTML `<br>` dentro de celdas de tablas Markdown:** se escapa literalmente como `\<br\>`; evitar `<br>` en tablas y usar texto continuo con punto.
- **Decimales con coma dentro de `\frac`/`\sqrt`/paréntesis:** envolver con `\text{0,25}`.
- **Comandos no soportados:** `\begin{cases}`, `\begin{aligned}`, `\boxed`, `\xrightarrow`, `\langle`/`\rangle`.
- **PowerShell 5.1:** usar `;` y chequear `$LASTEXITCODE`; usar `python` (no `python3`).
- **`gcalendar` CLI en PowerShell 5.1:** usar `--cal <ID>` (no `--calendar`); los argumentos `--description` con saltos de línea o que empiezan una línea con `---` se truncan silenciosamente en `gcalendar` en Windows — usar formato de **una sola línea** con separadores ` | --- | wbs_id: ...`. En `google-tasks` MCP, usar siempre `taskListId: "~default"` o el ID explícito en `filter` (omitirlo puede devolver `Unauthorized`).

## 5. Próximos Pasos Priorizados
1. **Arranque mañana Mar 29 dic · `09:00–10:30` (`FUND-S3.1`):** `01_Guia_Estudio_EYP1113.pdf` → **`P4–P8`** con `FE_Handbook_10-1_Version_ECF.pdf` (`pp. 63–84`).
2. **Bloque `FUND-S3.2` (`11:00–12:30`):** `P9–P11` + nuevo `04_Banco_Oficial_EYP1113.pdf` (**`B1–B6`**) → cierra `EYP1113` 100%.
3. **Dom 3 ene `18:00` (`/weekly-audit`):** generar PDFs autocontenidos de Semana 4 (`QIM100E` + `ICS1513` + `EVAL-02 45p`).
