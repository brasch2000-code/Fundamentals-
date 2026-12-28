# Plan Maestro — Examen de Competencias Fundamentales (ECF)

**Actualizado:** 2026-12-28 | **Ciclo:** `2026-2027-VERANO-FUNDAMENTALS` | **Referencia:** `ADR-015` + `ADR-016`  
**Régimen:** Intensivo verano hasta `27,5 h Core + 4,0 h Buffer/sem` (sin pausa en Año Nuevo `31 dic – 1 ene`; vacaciones `5–22 feb` sin escritorio + `10 min/día` Anki móvil; reactivación `23–24 feb`).

> **Regla de Carpeta Autocontenida (`ADR-016`):** **`courses\FUNDAMENTALS\estudio\` es el ÚNICO lugar que necesitas abrir para estudiar.** Prohibido mandar a buscar ejercicios en `raw\`: cada tramo/ramo tendrá dentro de su carpeta su guía (`01_Guia_Estudio_*`), hints graduados (`02_Hints_*`), banco de ejercicios oficiales (`04_Banco_Oficial_*`) y pautas aisladas en `Soluciones\`.

---

## 1. Qué Modificamos — Comparación Directa (Antes vs. Ahora)

| Aspecto | Plan Anterior (`ADR-015`, 20 dic) | Plan Reconstruido (`ADR-016`, 28 dic) | Por qué mejora el resultado |
| :--- | :--- | :--- | :--- |
| **Arranque y `EYP1113`** | Semana 2 perdida (`0%` en `FIS1514`); `EYP1113` programado desde cero (`8,5 h`). | Capitalizamos tu avance (`teoría 85%`, `ejercicios 25%`): mañana **Mar 29** cerramos solo práctica `P4–P11` + `B1–B6` (`3,0 h`) sin repetir teoría. | Recupera **`+5,5 h`** netas sin sacrificar dominio de `EYP1113`. |
| **Evaluaciones y `M2`** | `Eval. 1 (30p) → 2 (45p) → 3 (60p) → 4 (80p) → Sim1 (110p) → Sim2 (110p)`. | Fusionamos `Eval. 3 + Eval. 4` en **`Eval. #3 (65p, Vie 15 ene)`**; calibramos `ICS1513` (`10,5 h`), `IIC1103` (`9,5 h`) y `ETI188` (`4,0 h`). | Recupera **`+18,5 h`** y mantiene **`57,5 h` sagradas en `M2`** + **2 Simulacros de `110p`**. |
| **Dónde viven los ejercicios** | El plan mandaba a abrir archivos externos sueltos en `raw\actual\...`. | **Todo dentro de `estudio\<tramo>\`:** se agregan `04_Banco_Oficial_<SIGLA>.pdf` + `Soluciones\04_Pauta_...pdf` y `05_Set_Intercalado_01_EYP_FIS1514.pdf`. | Cero pérdida de tiempo buscando PDFs dispersos; enunciados 100% autocontenidos. |
| **Citas clínicas** | Solo consideraba `Psicóloga` (Mar `17:00`). | Respeta `Psicóloga` **todos los martes `17:00–18:00`** y **`Psiquiatra` Mar 12 ene `09:00–10:25`**. | Cero choques reales en enero. |
| **Vacaciones (`feb`)** | `5–23 feb` bloqueo `0 h` absoluto + 1 día de repaso (`24 feb`). | `5–22 feb` **`0 h` escritorio + `10 min/día` Anki FSRS-6 en el celular** + **2 medios días de reactivación (`Mar 23` y `Mié 24 feb`, `3 h` c/u)**. | Evita curva de olvido en los `18` días previos al ECF sin arruinar el descanso. |
| **Resiliencia ante imprevistos** | Sin protocolo para días externos ni fusibles de recorte. | **Escudo ante Día Externo** (Bloque Ancla `45–60 min`) + **3 Fusibles Plan B** pre-aprobados (`Buffers`, `MAT`, `EVAL-03`). | Un imprevisto personal no vuelve a botar una semana completa. |

---

## 2. Fechas Oficiales, Matemática de Suficiencia y Reglas de Sala

| Módulo | Área | Fecha y Horario Confirmado | Preguntas | Duración | Ritmo |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **M1** (`FUND-M1`) | Matemáticas y Probabilidades | Jue 25 feb 2027 · `09:10–11:40` (ingreso `08:50`) | **30** | 2 h 30 min | 5,0 min/preg |
| **M3** (`FUND-M3`) | Ingeniería | Jue 25 feb 2027 · `12:10–14:05` | **32** | 1 h 55 min | 3,6 min/preg |
| **M2** (`FUND-M2`) | Ciencias Naturales (Física y Química) | Vie 26 feb 2027 · `09:10–12:40` (ingreso `08:50`) | **48** | 3 h 30 min | 4,3 min/preg |
| **Total** | **ECF Completo** | **25–26 feb 2027** | **110** | **7 h 55 min** | **4,3 min/preg** |

- **Aprobación:** `>= 60%` (`>= 66 / 110 pts`). Sin descuento por malas: **jamás dejar una pregunta en blanco**.
- **Material permitido en sala:** **únicamente** `00_General\FE_Handbook_10-1_Version_ECF.pdf` + **Casio FX-82TL / FX-82MS**. Prohibido buscar en Google durante práctica o evaluaciones.
- **Matemática real de suficiencia:** `Tier P0` concentra **`84 / 110` preguntas** (`EYP1113`, `FIS1514`, `QIM100E`, `FIS1533`, `FIS1523`, `ICS1513`, `IIC1103`). Asegurar `75%` en `P0` (`63 pts`) + un piso conservador `50–60%` en `ETI188 + MAT` (`13–16 pts`) entrega **`76–79 / 110` (`69–72%`)**, superando holgadamente el `60%`.

> **Protocolo "Escudo ante Día Externo" y 3 Fusibles (`ADR-016`):**
> - Si surge un día complicado por temas personales, activa el **Bloque Ancla Mínimo (`45–60 min`)**: resuelve solo `3–4` ejercicios del `04_Banco_Oficial` con Handbook (cero teoría) y envía 1 línea en `/daily-replan`.
> - **Fusible 1:** `16,0 h` de Buffers de sábado en enero libres de materia nueva (excepto `3,5 h` del Sáb 23 en `SIM-01` Día 2).
> - **Fusible 2:** Si `M2` necesitara horas extra, `MAT` de Semana 7 (`23,0 h`) se comprime a **Modo Quirúrgico de `12,0 h`**, liberando `11,0 h` netas.
> - **Fusible 3:** `EVAL-03 (65 preg.)` puede acortarse a `40 preg.` si Semana 5 tuviera un choque externo.

<!-- pagebreak -->

## 3. Hoja de Ruta Progresiva Reconstruida (`29 dic 2026` → `26 feb 2027`)

| Semana (Fechas) | Qué Ramos y Bloques Core Se Ejecutan | Evaluación Semanal (Handbook + Casio) | Horas Core (+ Buf) | Choques Calendar |
| :--- | :--- | :--- | :---: | :--- |
| **Sem 3 (`Mar 29 dic – Dom 3 ene`, 4 d)** | `EYP1113` cierre práctico (`3,0 h`) + `FIS1514` completo (`15,0 h`) + Set Intercalado #1 (`1,0 h`) | **Eval. #1 — `30` preg. (`3,0 h`, Vie 1 ene):** `EYP1113 + FIS1514` + sonda `MAT1203/1640/ETI188` | `22,0 h` (`+4,0 h` Sáb 2) | Mar 29 sale `16:00` (`Psicóloga 17:00`); sin pausa Año Nuevo |
| **Sem 4 (`4–10 ene`)** | `QIM100E` Química (`14,5 h`) + `ICS1513` Economía Pt. 1 (`8,5 h`) | **Eval. #2 — `45` preg. (`4,5 h`, Vie 8 ene):** retención Sem 3 + `QIM100E + ICS1513` + sonda `MAT1620/1630/IIC1103` | `27,5 h` (`+4,0 h` Sáb 9) | Mar 5 sale `16:30` (`Psicóloga 17:00`) |
| **Sem 5 (`11–17 ene`)** | `ICS1513` cierre (`2,0 h`, total `10,5 h`) + `FIS1533` Electro (`14,5 h`) + `FIS1523` Termo Pt. 1 (`4,0 h`) | **Eval. #3 — `65` preg. (`5,5 h`, Vie 15 ene):** medio ECF ampliado (`M1/M3 + M2`) | `26,0 h` (`+4,0 h` Sáb 16) | **Mar 12 libre `09:00–10:30` (`Psiquiatra`)** y sale `16:30` (`Psicóloga`) |
| **Sem 6 (`18–24 ene`)** | `FIS1523` cierre (`9,5 h`, total `13,5 h` → **100% M2**) + `IIC1103` (`9,5 h`) + `ETI188` (`4,0 h` → **100% M3 y P0**) | **Simulacro #1 — `110` preg. (`10,0 h`):** Vie 22 `M1 30 + M3 32` (`4,5 h`); Sáb 23 `M2 48` + autopsia (`5,5 h`) | `27,5 h` (`+5,5 h` Sáb) | Mar 19 sale `16:30` (`Psicóloga 17:00`) |
| **Sem 7 (`25–31 ene`)** | **`MAT` calibrado por Sim. #1 (`23,0 h`):** `MAT1620` (`6,0`), `MAT1630` (`6,0`), `MAT1640` (`4,5`), `MAT1203` (`4,5`), `MAT1610` (`2,0`) + brechas Sim. #1 (`4,5 h`) | *(Sin eval. intermedia: cierre 100% de los 13 ramos)* | `27,5 h` (`+4,0 h` Sáb 30) | Mar 26 sale `16:30` (`Psicóloga 17:00`) |
| **Sem 8 (`Lun 1 – Jue 4 feb`, 4 d)** | Mié 3 – Jue 4 (`11,0 h`): cirugía fallos Sim. #2 + **Guía 80/20 PDF** + cierre mazo Anki vacaciones | **Simulacro #2 — `110` preg. (`11,0 h`):** Lun 1 – Mar 2 feb (100% temario) | `22,0 h` | Mar 2 feb sale `16:30` (`Psicóloga 17:00`) |
| **Vacaciones (`5–22 feb`, 18 d)** | **`0 h` escritorio** + **`10 min/día` Anki FSRS-6 en el celular** (`10–12 tarjetas`) | — | `0 h` | Descanso protegido |
| **Reactivación (`23–24 feb`)** | Mar 23 (`09:30–12:30`): Guía 80/20 + `10` ej. `M2` · Mié 24 (`09:30–12:30`): `10` ej. `M1/M3` + checklist sala | — | `6,0 h` | Mar 23 tarde libre (`Psicóloga 17:00`) |
| **ECF Oficial (`25–26 feb`)** | Jue 25: `M1` + `M3` · Vie 26: `M2` | — | Oficial | Hitos doble evento listos |

---

## 4. Guía Exacta por Módulo y Ramo (Los 13 Ramos del ECF)

Cada ramo en `estudio\` tendrá **exactamente** sus propios PDFs autocontenidos (`01_Guia_Estudio`, `02_Hints_Graduados`, `04_Banco_Oficial` + `Soluciones\`). Se indica qué estudiar en **Teoría (`~25–30%`)** y cuántos ejercicios hacer en **Práctica (`~70–75%`)**.

### Módulo 1 — Matemáticas y Probabilidades (`30` preg. · Jue 25 feb `09:10–11:40`)

| Ramo (Preg. / Sem) | Carpeta en `estudio\` | Handbook | Qué hacer en Teoría vs. Qué hacer en Práctica |
| :--- | :--- | :---: | :--- |
| **`EYP1113`** (`12` preg. · Sem 3 · `3,0 h` rem.) | `01_M1_EYP1113_Probabilidades\` *(listo)* | `pp. 63–84` | **Teoría:** `85%` ya listo (no repetir). Solo consultar `2.4` al dudar en distribuciones. **Práctica:** `01_Guia` (`P4–P11`) + `04_Banco_Oficial_EYP1113.pdf` (`B1–B6`: prob. total, indep., BinNeg, conjunta, IC $Z$, $\chi^2$). |
| **`MAT1620`** (`4` preg. · Sem 7 · `6,0 h`) | `07_M1_MAT_Calculo_y_Algebra\` *(se compila Dom 24 ene)* | `pp. 35, 50` | **Teoría (`1,5 h`):** integración por partes/sust., impropias $p$, criterios de series **de memoria** (no están en `p. 50`). **Práctica (`4,5 h`):** `10–12` ej. oficiales (área entre curvas, volúmenes, series geom./Taylor/razón/Leibniz). |
| **`MAT1630`** (`4` preg. · Sem 7 · `6,0 h`) | `07_M1_MAT_Calculo_y_Algebra\` | `pp. 36–37` | **Teoría (`1,5 h`):** gradiente, derivada direccional (`||u|| = 1`), plano tangente, integrales dobles/triples y polares (jacobiano $r$). **Práctica (`4,5 h`):** `10–12` ej. oficiales (centro de masa, cambio de orden, extremos/Hessiano). |
| **`MAT1640`** (`4` preg. · Sem 7 · `4,5 h`) | `07_M1_MAT_Calculo_y_Algebra\` | `p. 52` | **Teoría (`1,0 h`):** separables, factor integrante, 2do orden coef. constantes (3 casos), sistemas $x' = A x$ (valores propios). **Práctica (`3,5 h`):** `8–10` ej. oficiales (modelación, orden/linealidad, PVI masa-resorte, $\lim_{t \to \infty}$). |
| **`MAT1203`** (`4` preg. · Sem 7 · `4,5 h`) | `07_M1_MAT_Calculo_y_Algebra\` | `pp. 57–58` | **Teoría (`1,0 h`):** rango/sistemas, $\det(c A) = c^n \det(A)$, $\det(A^T) = \det(A)$, valores propios, matriz de $T$ en base canónica. **Práctica (`3,5 h`):** `8–10` ej. oficiales (planos en $\mathbb{R}^3$, prop. matrices, transformaciones lineales). |
| **`MAT1610`** (`2` preg. · Sem 7 · `2,0 h`) | `07_M1_MAT_Calculo_y_Algebra\` | `pp. 33–34` | **Teoría (`0,5 h`):** L'Hôpital, lectura de gráficas, TVM, extremos absolutos en $[a, b]$. **Práctica (`1,5 h`):** `6` ej. oficiales rápidos de gráficas, límites y optimización básica. |

### Módulo 2 — Ciencias Naturales: Física y Química (`48` preg. · Vie 26 feb `09:10–12:40` — **ZONA ROJA #1, `57,5 h`**)

| Ramo (Preg. / Sem) | Carpeta en `estudio\` | Handbook | Qué hacer en Teoría vs. Qué hacer en Práctica |
| :--- | :--- | :---: | :--- |
| **`FIS1514`** (`12` preg. · Sem 3 · `15,0 h`) | `02_M2_FIS1514_Dinamica\` *(listo)* | `pp. 107–129` | **Teoría (`4,5 h`):** `01_Guia` Secc. `1–4` (cinemática 1D/2D/polar, Newton/roce/`n-t`, trabajo-energía, choques, rígido). **Práctica (`10,5 h`):** `P1–P6` en `01_Guia` + **`B1–B20` en `04_Banco_Oficial_FIS1514.pdf`** (4 tandas exactas) + `M1, M3, M5` en Set Intercalado #1. |
| **`QIM100E`** (`12` preg. · Sem 4 · `14,5 h`) | `03_M2_QIM100E_Quimica\` *(se compila Dom 3 ene)* | `pp. 85–95` | **Teoría (`4,0 h`):** estequiometría/reactivo limitante, gases ideales, periodicidad/enlaces, pH/`pKa`/buffers, $K_{p s}$, equilibrio, redox/Nernst/pilas galvánicas (`#12` y `#13` diag.). **Práctica (`10,5 h`):** `P1–P6` + banco oficial `20–24` ej. (cálculos molares, celda galvánica, equilibrio ácido-base y cinética). |
| **`FIS1533`** (`12` preg. · Sem 5 · `14,5 h`) | `05_M2_FIS1533_Electro\` *(se compila Dom 10 ene)* | `pp. 152–165` | **Teoría (`4,0 h`):** Coulomb/Gauss (conductores y flujo), potencial/trabajo, capacitores, resistividad/Ohms/potencia paralelo (`#10` diag.), Kirchhoff, Lorentz, Faraday/inducción y circuitos RC/RL. **Práctica (`10,5 h`):** `P1–P6` + banco oficial `20–24` ej. (circuitos DC, capacitores con dieléctrico, ley de Gauss, inducción). |
| **`FIS1523`** (`12` preg. · Sem 5–6 · `13,5 h`) | `06_M2_FIS1523_Termodinamica\` *(se compila Dom 10 ene)* | `pp. 130–145` | **Teoría (`3,5 h`):** calor sensible y latente (`#14` diag.), 1ra ley sistemas cerrados/abiertos, gases ideales (procesos iso-/adiabático), 2da ley/entropía, **Carnot** (`#15` diag.) y ciclos Otto/Rankine/refrigeración. **Práctica (`10,0 h`):** `P1–P6` + banco oficial `18–22` ej. (balances térmicos, diagramas $P - V$, eficiencia y COP). |

### Módulo 3 — Ingeniería (`32` preg. · Jue 25 feb `12:10–14:05`)

| Ramo (Preg. / Sem) | Carpeta en `estudio\` | Handbook | Qué hacer en Teoría vs. Qué hacer en Práctica |
| :--- | :--- | :---: | :--- |
| **`ICS1513`** (`12` preg. · Sem 4–5 · `10,5 h`) | `04_M3_ICS1513_Economia\` *(se compila Dom 3 ene)* | `pp. 230–245` *(+ micro de memoria)* | **Teoría (`3,0 h`):** oferta/demanda/elasticidad/impuestos/excedentes, costos/competencia perfecta, **monopolio y pérdida social** (`#17` diag.), teoría de juegos; + matemática financiera (`VP/VF`, anualidades, `VAN/TIR` del Handbook). **Práctica (`7,5 h`):** `P1–P6` + banco oficial `18–20` ej. (mitad microeconomía conceptual/gráfica, mitad `VP/VAN/TIR` con Casio). |
| **`IIC1103`** (`12` preg. · Sem 6 · `9,5 h`) | `08_M3_IIC1103_Prog_Excel\` *(se compila Dom 17 ene)* | *(Casi todo de práctica)* | **Teoría (`2,0 h`):** traza Python (`for/while`, slicing, listas/diccionarios, mutabilidad, recursión simple, `#18` diag.) y fórmulas Excel (`$A$1`, `SI`, `CONTAR.SI`, `BUSCARV`, referencias). **Práctica (`7,5 h`):** `22–26` ejercicios de traza en papel (cero computador, estilo ECF) + fórmulas Excel. |
| **`ETI188`** (`8` preg. · Sem 6 · `4,0 h`) | `09_M3_ETI188_Etica\` *(se compila Dom 17 ene)* | `Código Ética` | **Teoría (`1,0 h`):** jerarquía de deberes (seguridad pública > empleador > interés propio), conflicto de interés, confidencialidad, propiedad intelectual y *whistleblowing*. **Práctica (`3,0 h`):** `16–20` casos oficiales de selección múltiple (es el mayor retorno pts/hora de todo el examen). |

### Integración, Evaluaciones y Cierre (`99_Integracion_y_Simulacros\`)
- **Semana 3:** `05_Set_Intercalado_01_EYP_FIS1514.pdf` (`6` preg.) + `01_Evaluacion_Progresiva_01_30preg.pdf` (`30` preg.) + sus pautas en `Soluciones\`.
- **Semanas 4–8:** `Eval. #2 (45p)`, `Eval. #3 (65p)`, `Simulacro #1 (110p)`, `Simulacro #2 (110p)` y **`06_Guia_Supervivencia_80_20.pdf`** para vacaciones y reactivación (`23–24 feb`).
