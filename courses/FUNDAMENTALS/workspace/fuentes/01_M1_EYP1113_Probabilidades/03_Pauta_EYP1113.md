# Pauta Aislada — Guía de Estudio Unidad 1: `EYP1113` (`P1–P6`)

> **Aislamiento estricto:** Abrir únicamente después de completar cada ítem (o agotar el corte de 15 min + Hints). Registra cualquier fallo en `courses\FUNDAMENTALS\workspace\04_error_log.md`.

## Respuestas Pre-Test Conceptual (Página 1)

1. Distribución **Exponencial** con media $\beta = \frac{1}{\lambda} = \frac{1}{6}\text{ hora}$ (`10 min`). En el FE Handbook (`p. 84`), $f(t) = \frac{1}{\beta} e^{-t/\beta}$ y $\mu = \beta$.
2. Marginal: $f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x,y)\,d y$; Condicional: $f_{Y \mid X=x}(y) = \frac{f_{X,Y}(x,y)}{f_X(x)}$ (`p. 65`).
3. Si $\sigma$ poblacional es **conocida** (tabla Normal estándar $Z$) o **desconocida** y solo se tiene $s$ muestral (tabla $t_{n-1}$, `p. 74`).
4. $b = \frac{S_{x y}}{S_{x x}}$ tiene el mismo signo que $S_{x y}$ (porque $S_{x x} > 0$), y la recta siempre pasa por el centroide $(\bar{x}, \bar{y})$.
5. Porque la baja prevalencia ($4\%$) hace que el $96\%$ de población sana multiplique a los falsos positivos en el denominador de Bayes.

---

## Soluciones Detalladas (`P1–P6`)

### `P1` (`EYP1113-3-4`) — Respuesta: **d) `1,667`**
$$E[W] = \int_1^2 w \cdot 2(w-1)\,d w = 2\left[\frac{w^3}{3} - \frac{w^2}{2}\right]_1^2 = 2\left(\frac{2}{3} + \frac{1}{6}\right) = \frac{5}{3} \approx 1,667$$

### `P2` (`EYP1113-3-8`) — Respuesta: **b) `0,1570`**
- Tasa por $30\text{ min}$: $\lambda t = 8,2 \cdot \frac{30}{1440} = \frac{\text{8,2}}{48} \approx 0,170833$.
- Usando $F(t) = 1 - e^{-\lambda t}$ (o $1 - e^{-t/\beta}$ con $\beta = 1/8,2\text{ días}$ y $t = 1/48\text{ día}$):
  $$P(T \le 30\text{ min}) = 1 - e^{-0,170833} = 1 - 0,84296 = 0,15704 \approx 0,1570$$

### `P3` (`EYP1113-4-2`) — Respuesta: **c) $f_{Y \mid X=0,2}(y) = \frac{8+10y}{13}$**
- Evaluando en $x = 0,2$: $f_{X,Y}(0,2,\, y) = 0,8 + y$ ($0 < y < 1$).
- Marginal:
  $$f_X(0,2) = \int_0^1 (0,8 + y)\,d y = \left[0,8 y + \frac{y^2}{2}\right]_0^1 = 0,8 + 0,5 = 1,3$$
- Condicional:
  $$f_{Y \mid X=0,2}(y) = \frac{\text{0,8} + y}{\text{1,3}} = \frac{8 + 10 y}{13}, \quad 0 < y < 1$$

### `P4` (`EYP1113-8-2`) — Respuesta: **c) $y = 40,2 + 51,2 x$**
- $n = 5$, $\bar{x} = \frac{\text{3,0}}{5} = 0,60$, $\bar{y} = \frac{\text{354,8}}{5} = 70,96$.
- $S_{x x} = 1,9 - \frac{\text{3,0}^2}{5} = 1,9 - 1,8 = 0,10$.
- $S_{x y} = 218 - \frac{(\text{3,0})(\text{354,8})}{5} = 218 - 212,88 = 5,12$.
- Pendiente: $b = \frac{S_{x y}}{S_{x x}} = \frac{\text{5,12}}{\text{0,10}} = 51,2$.
- Intercepto: $a = \bar{y} - b \bar{x} = 70,96 - 51,2(0,60) = 70,96 - 30,72 = 40,24 \approx 40,2$.
- Recta: $y = 40,2 + 51,2 x$.

### `P5` (Teorema de Bayes) — Respuesta: **`28,4%` (`0,2836`)**
- Verdaderos positivos: $P(+ \mid D)P(D) = 0,95 \cdot 0,04 = 0,038$.
- Falsos positivos: $P(+ \mid D^c)P(D^c) = 0,10 \cdot 0,96 = 0,096$.
- Probabilidad total positiva: $P(+) = 0,038 + 0,096 = 0,134$.
- Bayes:
  $$P(D \mid +) = \frac{\text{0,038}}{\text{0,134}} = \frac{19}{67} \approx 0,2836 = 28,4\%$$

### `P6` (Intervalo de Confianza $t$) — Respuesta: **`[99,33 ; 101,47]` $\Omega$**
- $\sigma$ desconocida $\implies$ distribución $t$ con $\nu = n - 1 = 15$ grados de libertad.
- Para $95\%$ de confianza ($\alpha = 0,05$, cola $\alpha/2 = 0,025$): de `FE Handbook p. 77`, $t_{0,025,\,15} = 2,131$.
- Margen de error: $E = 2,131 \cdot \frac{\text{2,00}}{\sqrt{16}} = 2,131 \cdot 0,50 = 1,0655\,\Omega$.
- Intervalo: $100,40 \pm 1,07 = [99,33\,;\,101,47]\,\Omega$.
