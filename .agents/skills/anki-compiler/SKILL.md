---
name: anki-compiler
description: Compiles at most 10 atomic FSRS-6 Anki flashcards per batch from validated 04_error_log.md entries and user-validated structural theory into a strict native TSV staging file for row-by-row review. Use when generating Anki cards after error-log entries are ready or conceptual structures have been validated.
---

# Anki Compiler (Compilador FSRS-6 por Lotes)

## Invariantes Duros
1. **Fuentes estrictamente acotadas:** Leer **únicamente** `courses/<SIGLA>/workspace/04_error_log.md` (solo entradas con `candidato_anki: true` y `estado != Extinguished`) y teoría estructural ya comprendida y validada explícitamente por el usuario. **PROHIBIDO** leer PDFs crudos para extracción masiva de tarjetas.
2. **Solo lectura en `04_error_log.md`:** Nunca editar o escribir causas raíz (`causa_raiz`) en el Error Log.
3. **Límite de lote:** Máximo **10 tarjetas por lote** en `courses/<SIGLA>/workspace/06_anki_staging.tsv` para importación manual en el mazo `AcademicOps::<SIGLA>` (FSRS-6).
4. **Atomicidad y prefijo obligatorio:** Una idea atómica por tarjeta; todo `Front` comienza con `[<Curso> · <Subtema>]`.
5. **Formato TSV nativo estricto:**
   - Headers obligatorios exactos:
     ```
     #separator:Tab
     #html:true
     #notetype column:1
     #deck column:2
     #tags column:7
     #columns:NoteType	Deck	CardID	Front	Back	Fuente	Tags
     ```
   - `CardID` determinista en **columna 3** (primera columna de contenido; **nunca** usar `#guid column`).
   - Matemáticas exclusivamente con MathJax `\(...\)` y `\[...\]` (**nunca** `$` ni `$$`).
   - Escape HTML obligatorio para `<`, `>`, `&` (`&lt;`, `&gt;`, `&amp;`) y `<br>` para saltos de línea dentro de campos (sin saltos de línea crudos ni tabuladores internos).
   - Espacio obligatorio en cierres cloze tras llaves LaTeX: `...} }}` dentro de `{{cN::...}}`.
6. **Pausa obligatoria de revisión:** Presentar el archivo en `/artifact` / `Request review` para inspección **fila a fila** del usuario (**prohibido** aceptar en bloque con `Shift+A`).
7. **PowerShell + `python`:** Usar Windows PowerShell 5.1 y `python` exclusivamente (no usar otros alias de intérprete, schedulers Unix ni utilidades POSIX).

---

## Paso 0 — Sincronización Multi-PC
Si existe remoto `origin` configurado:
```powershell
git remote -v
git pull --rebase
```

---

## Paso 1 — Lectura Selectiva y Filtrado
1. Leer `state/semester_state.json` para obtener `anki_deck` (ej. `AcademicOps::FUNDAMENTALS`).
2. Leer `courses/<SIGLA>/workspace/04_error_log.md` y seleccionar únicamente registros donde:
   - `candidato_anki` es `true`
   - `estado` es distinto de `Extinguished`
3. Si el usuario solicitó tarjetas de teoría estructural ya dominada/validada, confirmar explícitamente con el usuario qué conceptos están validados antes de compilar.
4. Seleccionar como máximo **10** ítems prioritarios para el lote actual.

---

## Paso 2 — Compilación al Archivo de Staging TSV
Escribir `courses/<SIGLA>/workspace/06_anki_staging.tsv` con codificación UTF-8 (sin BOM) siguiendo exactamente la estructura:
- Líneas 1–6: headers nativos (`#separator:Tab`, `#html:true`, `#notetype column:1`, `#deck column:2`, `#tags column:7`, `#columns:NoteType\tDeck\tCardID\tFront\tBack\tFuente\tTags`).
- Filas de datos (máximo 10):
  1. `NoteType`: `Basic` o `Cloze`
  2. `Deck`: `AcademicOps::<SIGLA>`
  3. `CardID`: identificador determinista estable (ej. `FUND-EYP1113-ERR-001`)
  4. `Front`: `[<Curso> · <Subtema>] ...` (usando `\(...\)` / `\[...\]`, `&lt;`, `&gt;`, `&amp;`, `<br>`, y `} }}` si hay cloze con LaTeX)
  5. `Back`: respuesta atómica, condición de borde o regla de rescate (vacia o extra en `Cloze`)
  6. `Fuente`: referencia exacta (ej. `04_error_log.md#ERR-001`)
  7. `Tags`: etiquetas separadas por espacio (ej. `FUNDAMENTALS EYP1113 error_log`)

Validar sintaxis TSV en PowerShell con `python` (exactamente 7 columnas por fila de datos, `<= 10` tarjetas, sin `$` ni `#guid column`):
```powershell
python -c "lines=[l for l in open(r'courses\FUNDAMENTALS\workspace\06_anki_staging.tsv', encoding='utf-8').read().splitlines() if l and not l.startswith('#')]; assert 1 <= len(lines) <= 10 and all(len(l.split('\t'))==7 for l in lines); print(f'OK: {len(lines)} cards')"
```
*(Ajustar `<SIGLA>` según el curso activo.)*

---

## Paso 3 — Pausa de Revisión Fila a Fila (Gate Obligatorio)
Presentar las tarjetas generadas en un **Artifact** (`RequestFeedback: true`) mostrando cada fila (`CardID`, `NoteType`, `Front`, `Back`, `Fuente`, `Tags`) para revisión individual por el usuario. Indicar explícitamente:
- Revisar fila a fila (no usar aprobación masiva `Shift+A`).
- Una vez aprobada la versión final de `06_anki_staging.tsv`, el usuario la importa manualmente en Anki (`File -> Import`).

---

## Paso 4 — Cierre Git
Tras la aprobación y cierre de edición de `06_anki_staging.tsv`, si `git_sync.push_on_closure` es `true` y existe remoto `origin`:
```powershell
git add courses/<SIGLA>/workspace/06_anki_staging.tsv
git commit -m "feat(anki-compiler): lote de staging TSV para <SIGLA>"
git push
```
