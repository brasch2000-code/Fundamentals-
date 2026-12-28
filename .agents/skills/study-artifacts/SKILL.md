---
name: study-artifacts
description: Generates calibrated STEM study materials across four mastery stages—Professor Profile extraction, Unit Booklet PDF with Faded Worked Examples and separate Graduated Hints PDF, clean Interleaved Problem Sets with read-only Error Log template, and 80/20 Survival Guide plus timed Mock Exams—compiled to PDF with zero math errors. Use when creating or updating study booklets, problem sets, survival guides, or mock exams for a course.
---

# Study Artifacts (Fábrica de Artefactos STEM en 4 Etapas)

## Invariantes Duros
1. **Paso 0 obligatorio:**
   - Ejecutar `python scripts\scan_changes.py` para inspeccionar el corpus real.
   - Revisar `courses.<SIGLA>.perfil_profesor_done` en `state/semester_state.json`. Si es `false`, extraer primero el **Perfil del Profesor** (notación, convenciones de signo, rúbricas, distribución de puntajes, materiales permitidos).
   - **Regla de No-Suposición:** Parsear todos los sub-ítems (`a, b, c, ...`) del archivo fuente real antes de planificar o generar ejercicios; nunca asumir dominio de un tema por 1 ejercicio resuelto.
2. **Estado Dual (`Teoría` vs `Ejercicios`):** Nunca fusionar el progreso teórico con el práctico.
3. **Aislamiento de Pautas:** Las pautas generadas por el agente se compilan como PDF dentro de `<tramo>\Soluciones\` (o `00_General\Soluciones\`), separadas de los enunciados y sets limpios. Los solucionarios originales pesados del corpus permanecen en `vault_solutions/<SIGLA>/`. Nunca incluir soluciones completas dentro de sets limpios o pre-tests.
4. **Repaso teórico estructurado (sin prosa narrativa extensa):** Prohibido escribir paredes de prosa pasiva tipo clase magistral; sí incluir repaso teórico amplio y modular por subtema (intuición, significado de símbolos, fórmulas con condiciones de borde, micro-ejemplos numéricos y página exacta del formulario/Handbook), además de clave del Pre-Test, tabla de gatillos, *Faded Worked Examples*, sets limpios, guías 80/20 y simulacros.
5. **Solo lectura en `04_error_log.md`:** El agente puede crear la plantilla inicial vacía si no existe, pero tiene **PROHIBIDO escribir o editar causas raíz (`causa_raiz`)** en `courses/<SIGLA>/workspace/04_error_log.md`; ese diagnóstico pertenece exclusivamente al estudiante.
6. **Compilación PDF obligatoria:** Toda salida destinada a lectura o estudio del usuario (incluyendo pautas) DEBE compilarse a PDF en `courses/<SIGLA>/estudio/` (por tramo, con `workspace/fuentes/` para `.md`) usando `python scripts\compile_pdf.py` y verificar **0 errores matemáticos/LaTeX**. Todo contenido o ejercicio asignado en los planes del módulo debe vivir compilado en PDF dentro de su propia carpeta `courses/<SIGLA>/estudio/<NN>_<tramo>/` (usando `04_Banco_Oficial_<SIGLA>.pdf` + `Soluciones/04_Pauta_Banco_Oficial_<SIGLA>.pdf` para tandas adicionales de ejercicios oficiales), sin remitir al estudiante a `raw/`.
7. **Planning Mode + Request Review:** Presentar el plan de artefactos a generar y las fuentes reales verificadas antes de redactar y compilar los PDFs.
8. **PowerShell + `python`:** Usar Windows PowerShell 5.1 y `python` exclusivamente (no usar otros alias de intérprete, schedulers Unix ni utilidades POSIX).

---

## Paso 0 — Sync Multi-PC, Escaneo y Perfil del Profesor
1. Si existe remoto `origin`, sincronizar:
```powershell
git remote -v
git pull --rebase
```
2. Ejecutar escaneo de corpus:
```powershell
python scripts\scan_changes.py
```
3. Verificar `courses.<SIGLA>.perfil_profesor_done` en `state/semester_state.json`:
   - Si es `false`: inspeccionar las pautas, instrucciones y guías oficiales en `courses/<SIGLA>/raw/` y `vault_solutions/<SIGLA>/` para documentar el **Perfil del Profesor** (notación exacta, convenciones de signo, estructura de preguntas, distribución de puntajes, calculadora/formulario permitido, penalización por respuesta errada).
   - Presentar el Perfil del Profesor al usuario para confirmación y actualizar `perfil_profesor_done: true` en `state/semester_state.json` tras su visto bueno.

---

## Etapa 1–2 — Adquisición y Andamiaje (Cuadernillo + Hints)
Presentar primero el plan de la unidad en Planning Mode para aprobación. Luego generar y compilar a PDF:

1. **Guía de Estudio PDF en 5 Bloques** (`courses/<SIGLA>/estudio/<NN>_<tramo>/01_Guia_Estudio_<SIGLA>.pdf`):
   - **Sección 1 (Página 1 aislada):** Pre-Test conceptual diagnóstico **sin respuestas** (indicando que la clave está en la Sección 3).
   - **Sección 2:** **Repaso Teórico Estructurado** amplio y modular por subtema (qué es, significado de símbolos, condiciones de borde, micro-ejemplos numéricos, alertas de convención y mapa de páginas exactas del Handbook/formulario).
   - **Sección 3 (página separada):** **Clave Rápida del Pre-Test** con respuestas razonadas a la Página 1.
   - **Sección 4:** **Tabla de Gatillos / Arquetipos** (reconocimiento en 10 segundos: *"Si el enunciado dice X → aplicar ecuación/método Y → evitar trampa Z"*).
   - **Sección 5:** *Faded Worked Examples* con progresión `1A` (resuelto anotando hipótesis) → `1B` (*faded* a medio resolver) → `2–3` (enunciados autónomos calibrados).
2. **Hints Graduados en Archivo Separado** (`courses/<SIGLA>/estudio/<NN>_<tramo>/02_Hints_Graduados_<SIGLA>.pdf`):
   - Estructurado en **4 niveles progresivos** (Nivel 1: gatillo/concepto → Nivel 2: planteamiento → Nivel 3: paso crítico/chequeo intermedio → Nivel 4: dirección de cierre).
   - Regla explícita en portada: **corte duro de 15 minutos** de intento autónomo antes de abrir el siguiente nivel.
3. **Pauta Aislada en PDF** (`courses/<SIGLA>/estudio/<NN>_<tramo>/Soluciones/03_Pauta_<SIGLA>.pdf`).

Compilar vía:
```powershell
python scripts\compile_pdf.py --input courses\<SIGLA>\workspace\fuentes\<carpeta>\<archivo>.md --output courses\<SIGLA>\estudio\<carpeta>\<archivo>.pdf
```

---

## Etapa 3 — Consolidación e Intercalación
1. **Plantilla `04_error_log.md`:** Verificar si existe `courses/<SIGLA>/workspace/04_error_log.md`. Si **no** existe, crear la plantilla inicial vacía (campos: `id`, `curso`, `modulo`, `subtema`, `fuente`, `fase_maps`, `categoria_defecto`, `causa_raiz` *[completar solo por el estudiante]*, `candidato_anki`, `estado`). Si ya existe, **no modificar** entradas ni escribir `causa_raiz`.
2. **Set Intercalado Limpio** (`courses/<SIGLA>/estudio/99_Integracion_y_Simulacros/05_interleaved_set_<codigo>.pdf`):
   - Mezclar problemas de múltiples subtemas/unidades en orden aleatorio.
   - **Sin** formularios adjuntos, **sin** encabezados ni etiquetas que revelen la unidad o el método de resolución.
   - Compilar con `python scripts\compile_pdf.py` verificando 0 errores matemáticos.

---

## Etapa 4 — Transferencia y Cierre
1. **Paquete WBS Síntesis a Libro Cerrado:** Definir en `state/wbs_backlog.json` / sesión un bloque acotado de **60–90 min máx.** de reconstrucción activa sin material.
2. **Guía Final de Supervivencia 80/20 PDF** (`courses/<SIGLA>/estudio/99_Integracion_y_Simulacros/06_guia_supervivencia_80_20.pdf`):
   - Tabla de reconocimiento rápido en **10 segundos**.
   - Top problemas tipo con pasos numerados y criterios de rescate de puntaje parcial.
   - Checklist final de signos, unidades, condiciones de borde y restricciones del examen.
3. **Simulacro Cronometrado PDF** (`courses/<SIGLA>/estudio/99_Integracion_y_Simulacros/07_simulacro_<codigo>.pdf`):
   - Calibrado en cantidad de preguntas, tiempo y estilo al Perfil del Profesor.
   - Compilar pauta/solucionario en PDF separado dentro de `courses/<SIGLA>/estudio/99_Integracion_y_Simulacros/Soluciones/`.

---

## Cierre y Git Sync
Verificar que todos los PDFs compilados tengan `0` errores matemáticos y que las pautas estén aisladas en `Soluciones/`. Si `git_sync.push_on_closure` es `true` y existe remoto `origin`:
```powershell
git status
git add courses/<SIGLA>/estudio/ courses/<SIGLA>/workspace/ state/semester_state.json
git commit -m "feat(study-artifacts): artefactos PDF <SIGLA> <unidad>"
git push
```
