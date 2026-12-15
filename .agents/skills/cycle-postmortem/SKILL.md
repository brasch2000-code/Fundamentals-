---
name: cycle-postmortem
description: Performs end-of-cycle academic retrospectives by consolidating telemetry, semester state, WBS backlog, read-only error logs, and ADRs to analyze utility vs friction, PPC, Churn, recurring defect categories, and emergency activations, compiling a final postmortem PDF and proposing durable ADRs. Use when closing an academic cycle such as FUNDAMENTALS.
---

# Cycle Postmortem (Cierre y Retrospectiva de Ciclo)

## Invariantes Duros
1. **Solo lectura sobre `04_error_log.md`:** Nunca editar ni reescribir entradas o causas raíz en `courses/<SIGLA>/workspace/04_error_log.md`.
2. **Planning Mode + Request Review:** Presentar los hallazgos cuantitativos y los ADRs propuestos para aprobación humana antes de escribir en `docs/wiki/01_registro_decisiones_adr.md` o compilar el PDF final.
3. **Compilación PDF obligatoria:** Compilar automáticamente `logs/postmortem_<CICLO>.pdf` mediante `python scripts\compile_pdf.py` verificando 0 errores matemáticos/LaTeX.
4. **PowerShell + `python`:** Usar Windows PowerShell 5.1 y `python` exclusivamente (no usar otros alias de intérprete, schedulers Unix ni utilidades POSIX).

---

## Paso 0 — Sincronización Multi-PC
Si existe remoto `origin` configurado:
```powershell
git remote -v
git pull --rebase
```

---

## Paso 1 — Consolidación de Evidencia Real
Leer y cruzar estrictamente los registros reales del ciclo (sin extrapolar ni inventar métricas faltantes):
1. `logs/system_telemetry.json` (`daily_closures`, `weekly_audits`, `artifact_utility_summary`, `emergency_activations`)
2. `state/semester_state.json` (`cycle`, `capacity_policy`, `calibration_factors`, `courses`)
3. `state/wbs_backlog.json` (`deliverables`, consumo de buffer CCPM, tiempos estimados vs reales)
4. `courses/<SIGLA>/workspace/04_error_log.md` (lectura de `fase_maps`, `categoria_defecto`, tasa de extinción)
5. `docs/wiki/01_registro_decisiones_adr.md` (ADRs previos del ciclo)

---

## Paso 2 — Análisis Cuantitativo y Cualitativo
Calcular y estructurar:
- **Rendimiento operativo:** PPC histórico semanal, Calendar Churn, precisión de factores de calibración (`actual_min` / `estimated_min`).
- **Retorno de artefactos y bloques:** Tasa `UTIL` vs `FRICCION` por tipo de artefacto (Cuadernillos, Hints, Sets Intercalados, Guías 80/20, Simulacros, Anki TSV) y por franja/modo de bloque.
- **Patrones de error técnico:** Distribución por `fase_maps` y `categoria_defecto` en `04_error_log.md`.
- **Resiliencia bajo estrés:** Número, causas y efectividad de activaciones de Modo Emergencia 72 h.

---

## Paso 3 — Propuesta de ADRs y Revisión (Gate Obligatorio)
Presentar en un **Artifact** (`RequestFeedback: true`):
1. El borrador del informe postmortem para `logs/postmortem_<CICLO>.md`.
2. Los **ADRs duraderos** propuestos para el siguiente ciclo (reglas de capacidad, calibración inicial, estructura de artefactos o política de bloques a mantener/corregir).

**Esperar aprobación del usuario antes de registrar ADRs y compilar el PDF.**

---

## Paso 4 — Registro de ADRs, Compilación PDF y Cierre Git
Una vez aprobado:
1. Incorporar los ADRs aprobados en `docs/wiki/01_registro_decisiones_adr.md`.
2. Compilar el informe final en PDF usando `python scripts\compile_pdf.py`:
```powershell
python scripts\compile_pdf.py logs\postmortem_<CICLO>.md logs\postmortem_<CICLO>.pdf
```
Verificar que la compilación termine con `0` errores matemáticos/LaTeX.
3. Si `git_sync.push_on_closure` es `true` y existe remoto `origin`:
```powershell
git status
git add logs/ docs/wiki/01_registro_decisiones_adr.md state/
git commit -m "docs(postmortem): cierre de ciclo <CICLO>"
git push
```
