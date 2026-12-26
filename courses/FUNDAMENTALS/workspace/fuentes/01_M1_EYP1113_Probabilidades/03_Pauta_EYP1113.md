# Pauta Aislada — Guía de Estudio Unidad 1: EYP1113 (P1–P11)

> **Aislamiento estricto:** Abrir únicamente después de completar cada ítem (o agotar el corte de 15 min + Hints). Registra cualquier fallo en `courses\FUNDAMENTALS\workspace\04_error_log.md`.

## Respuestas Pre-Test Conceptual (Página 1)

1. Distribución **Exponencial** con media $\beta = \frac{1}{\lambda} = \frac{1}{6}\text{ hora}$ (`10 min`). En el FE Handbook (`p. 84`), $f(t) = \frac{1}{\beta} e^{-t/\beta}$ y $\mu = \beta$.
2. Marginal: $f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x,y)\,d y$; Condicional: $f_{Y \mid X=x}(y) = \frac{f_{X,Y}(x,y)}{f_X(x)}$ (`p. 65`).
3. Si $\sigma$ poblacional es **conocida** (tabla Normal estándar $Z$) o **desconocida** y solo se tiene $s$ muestral (tabla $t_{n-1}$, `p. 74`).
4. $b = \frac{S_{x y}}{S_{x x}}$ tiene el mismo signo que $S_{x y}$ (porque $S_{x x} > 0$), y la recta siempre pasa por el centroide $(\bar{x}, \bar{y})$.
5. Porque la baja prevalencia ($4\%$) hace que el $96\%$ de población sana multiplique a los falsos positivos en el denominador de Bayes.
6. **Gamma / Erlang** con forma $10$: en el **FE Handbook (`p. 84`)** usa escala $\beta = \frac{1}{\lambda} = \frac{1}{20} = 0,05\text{ h}$ ($\text{Gamma}(\alpha = 10;\, \beta = 0,05)$, $\mu = \alpha \beta = 0,5\text{ h}$); en `Libro_Apunte_EYP1113` usa tasa $\nu = 20\text{ autos/h}$ ($\text{Gamma}(k = 10;\, \nu = 20)$, $\mu = k/\nu = 0,5\text{ h}$).
7. La **Binomial** fija $n$ y cuenta éxitos; la **Geométrica** espera el 1er éxito; la **Binomial Negativa** espera el $r$-ésimo éxito (ojo en `p. 84`: *Mean* $r/p$ = ensayos totales vs. $r(1-p)/p$ = fracasos previos). En **Log-Normal**, se aplica $\ln(P) \sim N(\lambda, \zeta^2)$ y se estandariza $Z = \frac{\ln(P) - \lambda}{\zeta}$ para usar tabla `p. 76`.

---

## Soluciones Detalladas (`P1–P11`)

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

### `P7` (`EYP1113-2-6` — Gamma / Erlang) — Respuesta: **d) I, II y III**
- Tasa Poisson: $\lambda = 20\ \text{autos/hora}$.
- **III (Verdadera):** el tiempo entre llegadas consecutivas sigue $\text{Exp}(\beta = 1/\lambda)$, con media $\beta = \frac{1}{20} = 0,05\text{ h}$ (`3 min`).
- **I (Verdadera):** el tiempo hasta completar $10$ llegadas es la suma de $10$ exponenciales independientes con escala $\beta = 0,05$, es decir, $T \sim \text{Gamma}(\alpha = 10;\, \beta = 0,05)$ (notación FE Handbook `p. 84`).
- **II (Verdadera):** $E[T] = \alpha \beta = 10 \cdot 0,05 = 0,5\text{ h} = 10 \cdot E[T_1]$.

### `P8` (Binomial Negativa) — Respuesta: **a) `0,0527` · `12` · `9`**
- Parámetros: $r = 3$ éxitos deseados, $p = 0,25$, $1 - p = 0,75$.
- Para $X = 5$ ensayos totales ($y = X - r = 2$ fracasos previos):
  $$P(X = 5) = \binom{5 - 1}{3 - 1} (\text{0,25})^3 (\text{0,75})^2 = \binom{4}{2} \cdot \text{0,015625} \cdot \text{0,5625} = 6 \cdot \text{0,008789} \approx 0,0527$$
- Media de ensayos totales (`Mean` de `FE Handbook p. 84`):
  $$E[X] = \frac{r}{p} = \frac{3}{\text{0,25}} = 12\ \text{piezas}$$
- Media de fracasos previos (coherente con PMF $f(y; r, p)$ de `p. 84`):
  $$E[Y] = \frac{r(1 - p)}{p} = \frac{3 \cdot \text{0,75}}{\text{0,25}} = 9\ \text{piezas no conformes}$$

### `P9` (`EYP1113-3-5` — Log-Normal) — Respuesta: **b) `29,1%`**
- Como $P \sim \text{Log-Normal}(\lambda = 3,\; \zeta = 0,2)$, entonces $\ln(P) \sim N(3;\; 0,2^2)$:
  $$P(P < 18) = P\left(Z < \frac{\ln(18) - 3}{\text{0,2}}\right) = P\left(Z < \frac{\text{2,8904} - 3}{\text{0,2}}\right) = P(Z < -0,548)$$
- Por simetría en `Unit Normal Distribution` (`p. 76`): $P(Z < -0,548) = R(0,548)$.
- Interpolando entre `x = 0,5` ($R = 0,3085$) y `x = 0,6` ($R = 0,2743$):
  $$R(0,548) \approx 0,3085 - 0,48 \cdot (0,3085 - 0,2743) = 0,2921 \approx 29,1\%$$
  *(Valor exacto $\Phi(-0,5481) = 0,2918 = 29,18\%$, alternativa más cercana **b) `29,1%`**.)*

### `P10` (`EYP1113-3-1` — Binomial Acumulada) — Respuesta: **c) `67,7%`**
- Sea $Y =$ número de pacientes que **faltan**. Entonces $Y \sim \text{Bin}(n = 20,\; p = 0,10)$.
- Recibe bono si asisten $\ge 18$, equivalente a que falten $Y \le 2$:
  $$P(Y \le 2) = P(Y = 0) + P(Y = 1) + P(Y = 2)$$
- Lectura directa en `Cumulative Binomial Probabilities` (`FE Handbook p. 81` / `PDF 57`, bloque `n = 20`, columna `p = 0.1`, fila `x = 2`): **`0,6769` $\approx 67,7\%$**.

### `P11` (`EYP1113-2-2` — Exponencial Trasladada) — Respuesta: **a) `1/4`**
- Sea $Y = X - 1$ ($y > 0$). Entonces $f_Y(y) = 2 e^{-2y}$, es decir, $Y \sim \text{Exp}(\lambda = 2)$ ($\beta = 1/\lambda = 1/2$).
- Como la varianza es **invariante bajo traslación**:
  $$\text{Var}(X) = \text{Var}(Y + 1) = \text{Var}(Y) = \beta^2 = \frac{1}{\lambda^2} = \frac{1}{2^2} = \frac{1}{4}$$
