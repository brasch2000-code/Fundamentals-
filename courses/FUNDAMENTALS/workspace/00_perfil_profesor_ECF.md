# Paso 0 · Perfil del Evaluador ECF (`FUNDAMENTALS` — Currículum C2013/C2020)

> **Propósito:** Calibrar la preparación del Examen de Competencias Fundamentales (ECF — Ingeniería UC) estrictamente contra las fuentes oficiales vigentes en `courses\FUNDAMENTALS\raw\actual\`. Cero resúmenes narrativos: solo reglas de evaluación, pesos, convenciones, trampas frecuentes y hoja de ruta operativa.

---

## 1. Estructura Oficial, Pesos y Criterios de Aprobación

| Módulo | Área | Fecha / Horario Confirmado | Preguntas | Tiempo | Min / Pregunta |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **M1** (`FUND-M1`) | Matemáticas y Probabilidades | Jue 25 feb 2027 · `09:10–11:40` (ingreso `08:50`) | **30** | 2 h 30 min | 5,0 min |
| **M3** (`FUND-M3`) | Ingeniería | Jue 25 feb 2027 · `12:10–14:05` | **32** | 1 h 55 min | 3,6 min |
| **M2** (`FUND-M2`) | Ciencias Naturales (Física y Química) | Vie 26 feb 2027 · `09:10–12:40` (ingreso `08:50`) | **48** | 3 h 30 min | 4,3 min |
| **Total** | **ECF Completo** | **25–26 feb 2027** | **110** | **7 h 55 min** | **4,3 min** |

### Desglose por Sub-Ramo y Prioridad (Regla 80/20)

| Módulo | Sigla | Sub-Ramo | Preguntas | % del Módulo | Prioridad |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **M1** | `EYP1113` | Probabilidades y Estadística | **12** | **40,0%** | **P0 (Crítico)** |
| **M1** | `MAT1620` | Cálculo II | 4 | 13,3% | P1 |
| **M1** | `MAT1630` | Cálculo III | 4 | 13,3% | P1 |
| **M1** | `MAT1640` | Ecuaciones Diferenciales | 4 | 13,3% | P1 |
| **M1** | `MAT1203` | Álgebra Lineal | 4 | 13,3% | P1 |
| **M1** | `MAT1610` | Cálculo I | 2 | 6,7% | P2 |
| **M2** | `FIS1514` | Dinámica | **12** | 25,0% | **P0** |
| **M2** | `FIS1533` | Electricidad y Magnetismo | **12** | 25,0% | **P0** |
| **M2** | `QIM100E` | Química para Ingeniería (común QIM100A/E) | **12** | 25,0% | **P0** |
| **M2** | `FIS1523` | Termodinámica | **12** | 25,0% | **P0** |
| **M3** | `ICS1513` | Introducción a la Economía | **12** | 37,5% | **P0** |
| **M3** | `IIC1103` | Programación (Python) y Hojas de Cálculo | **12** | 37,5% | **P0** |
| **M3** | `ETI188` (`FIL188`) | Ética para Ingeniería *(vigente hasta 2027)* | 8 | 25,0% | P1 |

### Reglas Oficiales de Rendición y Aprobación
- **Aprobación examen completo:** >= 60% correcto (**>= 66 / 110 puntos**); **>= 75%** (>= 83 puntos) otorga nota Distinguida.
- **Aprobación modularizada (referencia reglamentaria):** >= 60% en cada módulo rendido, o >= 60% global con piso >= 50% en cada módulo rendido.
- **Puntaje negativo:** **NO se descuenta puntaje por respuestas incorrectas** (4 alternativas `a, b, c, d`). Regla operativa: **jamás dejar una pregunta en blanco**.
- **Materiales prestados en sala (prohibido llevar propios):**
  1. Fotocopia de `FE_Handbook_10-1_Version_ECF.pdf` (**estudiar siempre con esta copia exacta desde el Día 1** para memorizar ubicación de tablas/secciones).
  2. Calculadora científica básica **Casio FX-82TL / FX-82MS** (o equivalente sin graficadora ni CAS).
  3. Lápiz mina N°2 y goma. Celulares/relojes inteligentes apagados y guardados.

---

## 2. Alcance Oficial vs. Temas Excluidos (Currículum C2013/C2020)

De la auditoría de `Contenidos_a_Evaluar_ECF_C2013.pdf` y `Comentarios_Preguntas_Fundamentals_2023-1.xlsx`, **NO entran en el ECF actual** (ignorar si aparecen en bancos antiguos o `raw\otros_semestres\`):
- `ICS1113` Optimización
- `ICH1104` Mecánica de Fluidos
- `MAT1253` Matemáticas Discretas
- `ING1024` Ciencia de Materiales
- `IEE1133` Máquinas / Sistemas Eléctricos

### Foco Oficial Verificado por Curso (Solo Indicadores Evaluables)
- **`MAT1610`:** Gráficos exponenciales/logarítmicos, derivación elemental, crecimiento/concavidad/extremos/asíntotas, primitivas básicas.
- **`MAT1620`:** Áreas y volúmenes de revolución, convergencia de series e integrales impropias, rectas y planos en el espacio.
- **`MAT1630`:** Integrales múltiples (volúmenes, centros de masa), curvas de nivel, derivadas direccionales y gradiente.
- **`MAT1640`:** Modelado EDO, clasificación (orden, linealidad), EDO 1er orden y sistemas lineales 2x2 / 3x3 coeficientes constantes.
- **`MAT1203`:** Escalonada reducida (`Ax=b`, `AX=B`), dependencia lineal/complemento ortogonal, propiedades matriciales (simétricas, definidas positivas, elementales, ortogonales), determinantes, matriz de transformación lineal y diagonalización / valores propios.
- **`EYP1113`:** Probabilidad total/Bayes, VA continuas/discretas/conjuntas/condicionales, proceso Poisson, intervalos de confianza, regresión lineal (`E(Y)=a+bx`) y correlación.
- **`FIS1514`:** Cinemática 1D/2D/polar/relativa/ligaduras, Newton/roce, trabajo-energía y resorte, conservación momento/choques, cuerpo rígido plano (inercia, rotación-traslación).
- **`FIS1533`:** Gauss y simetrías esféricas/cilíndricas, potencial eléctrico y capacitores (`U = 1/2 C V^2`), corriente/potencia DC (`P = V^2/R`), circuitos RC/RL/RLC e inducción/Lenz.
- **`QIM100E`:** Conversión de unidades SI, diagramas de fase / presión de vapor, sólidos/enlaces, `Kc` vs `Qc`, pH y `Ka` ácidos/bases débiles y buffers, balance redox en medio ácido/básico y pilas electroquímicas (`E_celda`, `Delta G`).
- **`FIS1523`:** Escalas de temperatura, calorimetría y cambio de fase, 1a Ley en gases ideales/isotérmicos, 2a Ley/entropía, ciclos de Carnot y tablas de saturación/vapor sobrecalentado.
- **`ICS1513`:** Costo de oportunidad vs costo hundido, equilibrio oferta/demanda, monopolio y pérdida social irrecuperable (PSI), flujo de caja, perpetuidad (`VP = C/r`), VAN y TIR.
- **`IIC1103`:** Python 3 (tipos, división `/` vs módulo `%`, trazas con ciclos `for`/`range` anidados, funciones, strings, listas, archivos, POO básica) y **Excel en español** (`CONCAT`, `IZQUIERDA`, `DERECHA`, `MAYUSC`, `SUMA`, `CONTAR`, separador `;`, referencias relativas/absolutas).
- **`ETI188`:** Tareas de la ética, ética de virtudes (Aristóteles), deberes (Kant), justicia (Rawls), responsabilidad (Jonas), código de ética profesional (confidencialidad, seguridad pública, conflictos de interés, veracidad).

---

## 3. Convenciones y Patrones de Pregunta (Guías Oficiales 2025-2 / 2026-1 / 2026-2)

Del análisis directo de los 55 ítems oficiales en `2026-2_Guia_y_Botiquin_ECF_C2013-C2020.pdf`:

1. **Notación y formato del evaluador UC:**
   - Separador decimal con **coma** (`0,31`, `2988,1`, `0,892 atm`), aunque en Python/entradas puntuales aparece punto (`0.2`).
   - Vectores en cálculo multivariable en notación angular `< -1, 0, 1 >` o matriz columna.
   - Excel exclusivamente en **sintaxis española** y separador de argumentos `;`.
   - Dinámica y Física usan `g` simbólico (`0,4 mg`, `1,6 mg`) o unidades SI/calorías mixtas (`kN/m`, `cm`, `cal/g`, `kPa`).
   - En preguntas de finanzas/termodinámica/probabilidad condicional, el enunciado suele **entregar la fórmula** bajo `Considere:` o `Hint:` (por ejemplo, `VP = C/r`, `VAN`, `f(y|X=x)`): la evaluación filtra **modelado, identificación de costos hundidos, signos y condiciones de validez**, no memorización bruta.

2. **Taxonomía de Trampas Frecuentes (para Mapa de Arquetipos y Guía 80/20):**
   - **Negaciones subrayadas en mayúsculas (`NO REPRESENTA`, `INCORRECTA`):** el distractor más elegido es una afirmación verdadera. Regla: marcar al margen `BUSCO FALSA` antes de leer las opciones.
   - **Afirmaciones romanas combinadas (`I, II, III, IV`):** exigen verificar contraejemplos rápidos (ej. producto de matrices simétricas NO es simétrico salvo que conmuten).
   - **Lectura de gráficos cualitativos sin números:** curvas `V(r)` (constante dentro de conductor vs pendiente continua), curvas `P_vapor(T)` (encima de la curva = líquido; debajo = gas) y asíntotas de `f(x)`.
   - **Signos y convenciones:** trabajo de roce siempre negativo; en pilas galvánicas `E_celda = E_catodo - E_anodo > 0` espontánea; en economía ignorar costos hundidos (`$50.000` en moldes) e incluir costo de oportunidad (`arriendo perdido`).
   - **Trazas de código sin computador:** ejecutar tabla de estado variable por variable (`i`, `j`, `a`, `b`), cuidando límites de `range(i, 5)` y división flotante `/` vs `%`.

---

## 4. Hoja de Ruta Macro del Piloto (`2026-12-17` -> `2027-02-26`)

| Ventana | Días | Régimen y Objetivo |
| :--- | :---: | :--- |
| **`2026-12-17` -> `2027-02-04`** | 50 días (7 sem.) | **Preparación Fuerte:** 2 bloques base/día (`10:00–11:30` y `15:00–16:30`, `<= 26 h/sem`, tramos `45/10` o `50/10`, sin estudio nocturno). Orden: P0 (`EYP1113`, `M2`, `ICS1513`, `IIC1103`) -> P1/P2 -> Simulacros cronometrados con `FE_Handbook_10-1_Version_ECF.pdf` + Casio. |
| **`2027-02-05` -> `2027-02-23`** | 19 días | **Vacaciones Bloqueadas (`0` estudio):** cero bloques en agenda, cero simulacros. |
| **`2027-02-24`** | 1 día | **Reactivación Liviana (`T <= 1`):** Guía Final 80/20 PDF + checklist signos/unidades/Handbook + dormir >= 8 h. |
| **`2027-02-25` y `2027-02-26`** | 2 días | **Rendición Oficial:** Día 1 `M1` (`09:10–11:40`) + `M3` (`12:10–14:05`); Día 2 `M2` (`09:10–12:40`). Post-cierre: `/cycle-postmortem`. |
