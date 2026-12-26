# HANDOFF — `academic-ops` (`D:\Fundamentals`)

> **Última actualización:** 2026-12-26 (ciclo `2026-2027-VERANO-FUNDAMENTALS`).

## 1. Estado Actual y Últimos Commits
- **Repositorio:** `https://github.com/brasch2000-code/Fundamentals-.git` (rama `main`).
- **Últimos commits previos:**
  - `2b6a262` `chore(weekly-audit): cierre S1, plan progresivo 27.5+4, FIS1514 y Eval1 S2 (ADR-015)`
  - `3a9f1b9` `feat(study-ops): estructura estudio/ por tramo, guia teorica 5 bloques, plan maestro/semanal y fixes PDF (ADR-013/014)`
  - `acd9033` `feat(ops): ADR-011/012 enrutamiento Horario/All-Day, Tasks hibrido y Config Freeze desactivado en verano`
- **Cambio actual (EYP1113 — Distribuciones):**
  - Se amplió la Unidad 1 de `EYP1113` en [01_Guia_Estudio_EYP1113.md](file:///d:/Fundamentals/courses/FUNDAMENTALS/workspace/fuentes/01_M1_EYP1113_Probabilidades/01_Guia_Estudio_EYP1113.md) (12 págs. PDF):
    - **Pre-Test y Clave:** ampliado de 5 a **7 ítems** (agregados Gamma/Erlang en proceso Poisson y Binomial Negativa vs. Geométrica / Log-Normal).
    - **Sección 2.4 reestructurada** en **2.4.1 Discretas** (Bernoulli, Binomial + tabla acumulada `pp. 80–81`, Geométrica, Binomial Negativa/Pascal con alerta de convención, Hipergeométrica + aproximación `n/N <= 0,05`, Poisson, Multinomial), **2.4.2 Continuas** (Uniforme, Exponencial + trasladada, Gamma/Erlang + dualidad Poisson–Gamma, Normal + TCL + comb. lineales, **Log-Normal** destacada por no estar en `p. 84`, Triangular, Weibull y Beta), y **2.4.3 Muestrales + Mapa de Conexiones** (`χ²` bondad de ajuste con `ν = k - 1 - p`, `t`, `F`).
    - **Mapa Rápido del Handbook:** incluye equivalencia `pág. impresa (pág. PDF)`.
    - **Sección 4 (Tabla de Gatillos 10 s):** ampliada a **14 filas** en una sola página imprimible (p. 9).
    - **Sección 5 (Práctica Graduada `P1–P11`):** agregados `P7` (Gamma/Erlang `2019-1 P7`), `P8` (Binomial Negativa: ensayos totales vs. fracasos previos), `P9` (Log-Normal `2025-2 P11`), `P10` (Binomial acumulada tabla `p. 81`, `2024-2 P11`), y `P11` (Exponencial trasladada `2016-1 P18`).
  - Se actualizaron [02_Hints_Graduados_EYP1113.md](file:///d:/Fundamentals/courses/FUNDAMENTALS/workspace/fuentes/01_M1_EYP1113_Probabilidades/02_Hints_Graduados_EYP1113.md) (`3 págs. PDF`) y [03_Pauta_EYP1113.md](file:///d:/Fundamentals/courses/FUNDAMENTALS/workspace/fuentes/01_M1_EYP1113_Probabilidades/03_Pauta_EYP1113.md) (`3 págs. PDF` en `Soluciones\`).
  - **Nota:** `courses\FUNDAMENTALS\workspace\04_error_log.md` no se tocó (solo lectura para el agente).

## 2. Comandos Exactos de Validación y Compilación (PowerShell 5.1)
- **Sync y escaneo de corpus:**
  ```powershell
  git pull --rebase; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }; python scripts\scan_changes.py
  ```
- **Compilar artefactos EYP1113 a PDF:**
  ```powershell
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\01_M1_EYP1113_Probabilidades\01_Guia_Estudio_EYP1113.md --output courses\FUNDAMENTALS\estudio\01_M1_EYP1113_Probabilidades\01_Guia_Estudio_EYP1113.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\01_M1_EYP1113_Probabilidades\02_Hints_Graduados_EYP1113.md --output courses\FUNDAMENTALS\estudio\01_M1_EYP1113_Probabilidades\02_Hints_Graduados_EYP1113.pdf
  python scripts\compile_pdf.py --input courses\FUNDAMENTALS\workspace\fuentes\01_M1_EYP1113_Probabilidades\03_Pauta_EYP1113.md --output courses\FUNDAMENTALS\estudio\01_M1_EYP1113_Probabilidades\Soluciones\03_Pauta_EYP1113.pdf
  ```
- **Tests de gobernanza:**
  ```powershell
  python -m pytest
  ```
  Última ejecución: `8 passed in 6.47s`.

## 3. Decisiones de Diseño, Fuentes y Convenciones Clave
- **Fuentes reales auditadas (EYP1113):** `FE_Handbook_10-1_Version_ECF.pdf` (`pp. imp. 63–84` = `pp. PDF 39–60`), guías oficiales `2025-2`, `2026-1`, `2026-2` e históricas (`2015–2024`), `Compilado_Guias_EYP1113.pdf`, `Fondedoc_2017_Probabilidades_y_Estadistica_50_Resueltos.pdf` y `Libro_Apunte_EYP1113.pdf`.
- **Inconsistencia en `FE Handbook p. 84` (Binomial Negativa):** la columna *Equation* define $y =$ fracasos previos ($E[Y] = r(1-p)/p$), pero la columna *Mean* imprime $r/p$ (media de ensayos totales $X = Y + r$, como en `Libro_Apunte_EYP1113`). La varianza $r(1-p)/p^2$ es igual en ambas.
- **Parametrizaciones Gamma y Weibull:** `FE Handbook p. 84` usa escala $\beta = 1/\lambda$ en Gamma ($\mu = \alpha\beta$) y $e^{-x^\alpha/\beta}$ en Weibull; el apunte UC usa tasa $\nu = \lambda$ en Gamma ($\mu = k/\nu$) y $e^{-(x/\eta)^\beta}$ en Weibull.
- **Distribuciones ausentes en `FE Handbook p. 84`:** **Log-Normal** (sí cae en ECF, ej. `2025-2 P11`) y **Beta** (ej. `2017-1 P22`).
- **Aislamiento de pautas:** `03_Pauta_EYP1113.pdf` vive estrictamente en `courses\FUNDAMENTALS\estudio\01_M1_EYP1113_Probabilidades\Soluciones\`.

## 4. Trampas Técnicas Ya Resueltas (`scripts\compile_pdf.py` + Typst)
- **Entorno PowerShell 5.1:** usar `;` y verificar `$LASTEXITCODE` (no `&&`/`||`), usar `python` (no `python3`).
- **Comandos LaTeX adyacentes o pegados a letras:** `compile_pdf.py` no inserta espacio entre un identificador/letra y un comando (`\alpha\beta` $\to$ `alphabeta`, `a\mu_X` $\to$ `amu_X`, `np` $\to$ `np`). Separar siempre con espacio (`\alpha \beta`, `a \mu_X`, `n p`).
- **Subíndices/superíndices seguidos de paréntesis en Typst:** `p^x(1-p)^{1-x}` y `f_X(x)` se pegan como `x(1-p)` en el exponente o `X(x)` en el subíndice. Usar `p^{x} \cdot (1-p)^{1-x}`, `n p_{i} \cdot (1-p_i)` y `f_{X}\,(x)`.
- **Decimales con coma dentro de `\frac{...}{...}`:** envolver siempre con `\text{...}` (ej. `\frac{\ln(18) - 3}{\text{0,2}}`) para que Typst no interprete la coma como separador de argumentos.
- **Sin `\begin{cases}` / `\begin{aligned}` / `\xrightarrow`:** no soportados por `compile_pdf.py`.
- **Tablas anchas con `\binom`:** separar `\binom{...}{...}` y el producto en dos bloques `$...$` contiguos para permitir salto de línea limpio dentro de la celda.
- **Bloqueo de archivo en Windows (`os error 32`):** si un PDF está abierto en un visor, Typst falla al sobrescribirlo; cerrar la pestaña o compilar a copia temporal para verificar.
- **Backticks en encabezados H1:** `_derive_title` copia el H1 literal al PDF; evitar backticks en la primera línea `# ...`.

## 5. Próximos Pasos Priorizados
1. Estudiar la nueva **Sección 2.4** y la **Tabla de Gatillos (p. 9)** de `01_Guia_Estudio_EYP1113.pdf` con el `FE_Handbook_10-1_Version_ECF.pdf` abierto en paralelo.
2. Resolver **`P7–P11`** en papel (corte duro 15 min antes de abrir `02_Hints_Graduados_EYP1113.pdf`, luego revisar `Soluciones\03_Pauta_EYP1113.pdf`).
3. Registrar cualquier error real en `courses\FUNDAMENTALS\workspace\04_error_log.md` (solo el estudiante) para luego compilar lote Anki (`/anki-compiler`).
4. Continuar con **`EVAL-01`** (`01_Evaluacion_Progresiva_01_30preg.pdf`) y ejecutar **`/weekly-audit`** el domingo para planificar la siguiente semana (`QIM100E` + `ICS1513`).
