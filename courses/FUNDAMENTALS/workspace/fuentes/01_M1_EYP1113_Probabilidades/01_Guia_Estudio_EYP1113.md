# Guía de Estudio — Unidad 1: EYP1113 Probabilidades y Estadística (12 preg. ECF)

**Bloques asignados:** `FUND-S1.2` (Pre-Test + Repaso Teórico + `P1–P3`) y `FUND-S1.3` (`P4–P11` autónomos).  
**Material obligatorio:** `00_General\FE_Handbook_10-1_Version_ECF.pdf` (`pp. impresas 63–84` / `pp. PDF 39–60`) + calculadora `Casio FX-82TL/FX-82MS`. **Prohibido** buscar fórmulas en internet.

---

## Sección 1 — Pre-Test Conceptual (10 min, Libro Cerrado)

Responde por escrito **antes** de leer el repaso teórico o abrir el FE Handbook. Es calentamiento diagnóstico, no nota: **las respuestas razonadas están en la Sección 3** al terminar la teoría.

1. Si la llegada de clientes sigue un proceso de Poisson con tasa media $\lambda = 6\ \text{clientes/hora}$, ¿qué distribución sigue el tiempo de espera $T$ hasta el próximo cliente y qué parámetro $\beta$ usa el **FE Handbook 10.1**?
2. Dada una densidad conjunta $f_{X,Y}(x, y)$, escribe cómo se obtiene la densidad marginal $f_{X}\,(x)$ y la densidad condicional $f_{Y \mid X=x}\,(y)$.
3. En un intervalo de confianza para la media poblacional $\mu$ con muestra pequeña ($n = 16$), ¿qué único dato decide si usas tabla Normal estándar ($Z$) o tabla $t$ de Student ($t_{n-1}$)?
4. En regresión lineal $y = a + b x$ por mínimos cuadrados, ¿qué signo tiene la pendiente $b$ respecto a $S_{x y}$, y por qué punto siempre pasa la línea ajustada?
5. Si un test médico tiene $95\%$ de sensibilidad y una enfermedad afecta solo al $4\%$ de la población, ¿por qué $P(\text{Enfermo} \mid +)$ suele ser mucho menor que $95\%$?
6. En un proceso de Poisson con tasa $\lambda = 20\ \text{autos/hora}$, ¿qué distribución sigue el tiempo $T$ transcurrido hasta completar $10$ llegadas, y cuál es la diferencia entre los parámetros del **FE Handbook (`p. 84`)** y del apunte UC (`Libro_Apunte_EYP1113`)?
7. ¿Qué diferencia a la **Binomial Negativa** de la **Binomial** y la **Geométrica**, y cómo se transforma una variable $P \sim \text{Log-Normal}(\lambda, \zeta)$ para calcular probabilidades con la tabla Normal estándar (`p. 76`)?

**Espacio breve para tus notas de respuesta (1–7):**
- 1) `____________________________________________________________________________`
- 2) `____________________________________________________________________________`
- 3) `____________________________________________________________________________`
- 4) `____________________________________________________________________________`
- 5) `____________________________________________________________________________`
- 6) `____________________________________________________________________________`
- 7) `____________________________________________________________________________`

<!-- pagebreak -->

## Sección 2 — Repaso Teórico Estructurado (`FE Handbook pp. 63–84`)

> **Cómo usar esta sección:** Abre `FE_Handbook_10-1_Version_ECF.pdf` en paralelo en cada página indicada. El objetivo no es memorizar de memoria, sino entender **qué significa cada símbolo**, **cuándo se aplica cada fórmula** y **dónde encontrarla en 10 segundos**.

### 2.1 Estadística Descriptiva y Conteo (`pp. 63–64`)

- **Media muestral ($\bar{X}$):** promedio de los datos, $\bar{X} = \frac{1}{n}\sum_{i=1}^n X_i$.
- **Varianza muestral ($s^2$) vs. poblacional ($\sigma^2$):**
  $$s^2 = \frac{1}{n - 1}\sum_{i=1}^n (X_i - \bar{X})^2 \qquad \sigma^2 = \frac{1}{N}\sum_{i=1}^N (X_i - \mu)^2$$
  *Intuición:* dividir por $n - 1$ corrige el sesgo al estimar $\mu$ con la propia muestra. La desviación estándar es $s = \sqrt{s^2}$.
- **Mediana y moda:** la mediana es el valor central tras ordenar (robusta ante valores extremos); la moda es el valor más frecuente.
- **Permutaciones vs. Combinaciones (`p. 64`):**
  - **Importa el orden** (ej. podio, claves, cargos distintos): $P(n, r) = \frac{n!}{(n - r)!}$.
  - **NO importa el orden** (ej. elegir un comité o grupo de $r$ sin roles): $C(n, r) = \binom{n}{r} = \frac{n!}{r!(n - r)!}$.
- **Reglas básicas de probabilidad:**
  - Unión: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ (si son **mutuamente excluyentes**, $P(A \cap B) = 0$).
  - Independencia: $A$ y $B$ son independientes si y solo si $P(A \cap B) = P(A)\,P(B)$ (equivalente a $P(A \mid B) = P(A)$).

### 2.2 Probabilidad Condicional, Total y Bayes (`pp. 64–65`)

- **Definición de condicional:** "sabiendo que ocurrió $B$", restringes tu universo solo a $B$:
  $$P(A \mid B) = \frac{P(A \cap B)}{P(B)}, \quad P(B) > 0$$
- **Ley de Probabilidad Total:** si $B_1, B_2, \dots, B_k$ parten el espacio en grupos disjuntos que suman $100\%$:
  $$P(A) = \sum_{j=1}^k P(A \mid B_j)\,P(B_j)$$
  *Trampa ECF:* nunca promedies porcentajes sin ponderar por el tamaño $P(B_j)$ de cada grupo.
- **Teorema de Bayes (`p. 65`):** invierte la dirección de la condicional (del síntoma/test a la causa):
  $$P(B_j \mid A) = \frac{P(A \mid B_j)\,P(B_j)}{\sum_{i=1}^k P(A \mid B_i)\,P(B_i)}$$
- **Por qué los falsos positivos dominan en enfermedades raras (micro-ejemplo):** si la enfermedad afecta al $1\%$ de $1000$ personas ($10$ enfermos, $990$ sanos) y el test tiene $5\%$ de falsos positivos, dará positivo en $\sim 10$ enfermos y en $\sim 50$ sanos. Así, $P(\text{Enfermo} \mid +) \approx \frac{10}{10 + 50} = 17\%$, muy lejos de la sensibilidad ($95\text{–}100\%$).

### 2.3 Variables Aleatorias Discretas y Continuas (`pp. 65–66`)

| Concepto | Discreta (PMF $p(x)$) | Continua (PDF $f(x)$) |
| :--- | :--- | :--- |
| **Probabilidad puntual** | $P(X = x) = p(x)$ | **$P(X = c) = 0$ siempre** |
| **Normalización** | $\sum p(x) = 1$ | $\int_{-\infty}^{\infty} f(x)\,d x = 1$ (integrar solo en el **soporte**) |
| **Acumulada (CDF)** | $F(x) = \sum_{t \le x} p(t)$ | $F(x) = P(X \le x) = \int_{-\infty}^{x} f(t)\,d t$ |
| **Esperanza $E[X]$** | $\sum x\,p(x)$ | $\int x\,f(x)\,d x$ |
| **Varianza $\text{Var}(X)$** | $E[X^2] - (E[X])^2$ | $E[X^2] - (E[X])^2$, con $E[X^2] = \int x^2\,f(x)\,d x$ |

- **Combinaciones lineales (siempre cae en pruebas):**
  - Para **cualquier** par $X, Y$: $E[a X + b Y + c] = a\,E[X] + b\,E[Y] + c$.
  - Si $X$ e $Y$ son **independientes**: $\text{Var}(a X + b Y + c) = a^2\sigma_X^2 + b^2\sigma_Y^2$.
  - **Trampa clásica:** al **restar** variables independientes, las varianzas **se SUMAN**: $\text{Var}(X - Y) = (-1)^2\sigma_Y^2 + \sigma_X^2 = \sigma_X^2 + \sigma_Y^2$.

### 2.4 Distribuciones de Probabilidad y Teorema Central del Límite (`pp. imp. 66–68, 76–81, 84` / `PDF 42–44, 52–57, 60`)

#### 2.4.1 Distribuciones Discretas (`pp. 66, 80–81, 84`)

| Modelo | Qué modela | PMF $p(x)$ | Media $E[X]$ | Varianza $\text{Var}(X)$ | Handbook |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Bernoulli($p$)** | $1$ ensayo éxito/fracaso | $p^{x} \cdot (1-p)^{1-x}$, $x \in \{0,1\}$ | $p$ | $p(1-p)$ | impl. `p. 66` |
| **Binomial($n, p$)** | $x$ éxitos en $n$ indep. | $\binom{n}{x}$ $p^x (1-p)^{n-x}$ | $n p$ | $n p(1-p)$ | `pp. 66, 80–81, 84` |
| **Geométrica($p$)** | Hasta **1er éxito** ($x \ge 1$) | $p (1-p)^{x-1}$ | $\frac{1}{p}$ | $\frac{1-p}{p^2}$ | `p. 84` |
| **Bin. Neg.($r, p$)** | Hasta **$r$-ésimo éxito** | $\binom{y+r-1}{r-1}$ $p^r (1-p)^y$ *(ver alerta)* | $\frac{r}{p}$ *(tot.)* · $\frac{r(1-p)}{p}$ *(frac.)* | $\frac{r(1-p)}{p^2}$ | `p. 84` |
| **Hipergeom.($n, r, N$)** | $n$ **sin reemplazo** ($N$) | $\frac{\binom{r}{x}\binom{N-r}{n-x}}{\binom{N}{n}}$ | $\frac{n r}{N}$ | $\frac{r(N-r)n(N-n)}{N^2(N-1)}$ | `p. 84` |
| **Poisson($\lambda t$)** | Conteo en $t$ a tasa $\lambda$ | $\frac{(\lambda t)^k e^{-\lambda t}}{k!}$ | $\lambda t$ | $\lambda t$ | `p. 84` |
| **Multinomial** | Binomial, $k > 2$ categ. | $\frac{n!}{x_1!\cdots x_k!} p_1^{x_1}\cdots p_k^{x_k}$ | $n p_i$ | $n p_{i} \cdot (1-p_i)$ | `p. 84` |

- **Uso rápido de la Tabla Binomial Acumulada (`pp. 80–81` / `PDF 56–57`):** entrega $P(X \le x)$ para $n \in \{1,\dots,10,15,20\}$ y $p \in \{0,1;\dots;0,95;0,99\}$. Para leer probabilidades de cola derecha (ej. "asisten $\ge 18$ de $20$" cuando cada uno falta con $p = 0,10$), **redefine éxito = faltar**: $P(\text{asisten} \ge 18) = P(\text{faltan} \le 2)$, lectura directa en `p. 81` (`n=20, p=0,1, x=2`).
- **Geométrica — período de retorno y falta de memoria discreta:** si un evento tiene prob. $p$ por ensayo/año, su período de retorno medio es $E[X] = 1/p$. Cumple falta de memoria: $P(X > s + t \mid X > t) = P(X > s) = (1-p)^s$.
- **Hipergeométrica vs. Binomial:** en muestreo **sin reemplazo** desde población finita $N$, si la fracción muestreada cumple $n/N \le 0,05$, se puede aproximar por $\text{Bin}(n,\; p = r/N)$.

<!-- keep-start -->
> **ALERTA ROJA DE CONVENCIÓN — Binomial Negativa / Pascal (`FE Handbook p. 84`):** La tabla oficial mezcla dos definiciones:
> - La columna *Equation* escribe $f(y; r, p) = \binom{y+r-1}{r-1} p^r (1-p)^y$ para **$y =$ fracasos previos** ($y = 0, 1, 2, \dots$), cuya media real es $E[Y] = \frac{r(1-p)}{p}$.
> - La columna *Mean* imprime $\frac{r}{p}$, que corresponde a **$X = Y + r =$ ensayos totales** hasta el $r$-ésimo éxito (notación de `Libro_Apunte_EYP1113`: $P(X = x) = \binom{x-1}{r-1} p^r (1-p)^{x-r}$, $x = r, r+1, \dots$).
> - La varianza $\frac{r(1-p)}{p^2}$ es **idéntica** en ambas.
> - *Micro-ejemplo:* si $r = 3$ y $p = 0,25$, esperarás en promedio $E[X] = \frac{3}{\text{0,25}} = 12$ **ensayos totales**, de los cuales $E[Y] = 12 - 3 = 9$ son **fracasos previos**.
<!-- keep-end -->

#### 2.4.2 Distribuciones Continuas (`pp. 67–68, 76, 84`)

- **Uniforme Continua $X \sim U(a, b)$ (`p. 84`):** equiprobable en $[a, b]$.
  $$f(x) = \frac{1}{b - a}, \qquad F(x) = \frac{x - a}{b - a}, \qquad \mu = \frac{a + b}{2}, \qquad \sigma^2 = \frac{(b - a)^2}{12}$$
- **Exponencial — tiempo entre eventos Poisson (`p. 84`):**

> **ALERTA ROJA DE CONVENCIÓN (`p. 84`):** En el FE Handbook, la Exponencial usa su **media** $\beta = 1/\lambda$ (tiempo promedio por evento), **NO** la tasa $\lambda$ (eventos por unidad de tiempo):
> $$f(t) = \frac{1}{\beta} e^{-t/\beta} = \lambda e^{-\lambda t}, \qquad F(t) = P(T \le t) = 1 - e^{-t/\beta} = 1 - e^{-\lambda t} \quad (t \ge 0)$$
> - **Conversión segura de unidades:** asegura que el producto $\lambda t$ (o $t/\beta$) sea **adimensional**. Ej.: $8,2\text{ eventos/día}$ durante $30\text{ min}$ $\to t = \frac{30}{1440}\text{ día} = \frac{1}{48}\text{ día} \implies \lambda t = \frac{\text{8,2}}{48}$.
> - **Falta de memoria:** $P(T > s + t \mid T > s) = P(T > t)$ (haber esperado $s$ minutos no cambia la distribución del tiempo restante).
> - **Distribuciones trasladadas ($Y = X + c$):** desplazar el soporte en una constante $c$ suma $c$ a la media ($E[Y] = E[X] + c$), pero **NO altera la varianza** ($\text{Var}(Y) = \text{Var}(X)$). Ej.: $f(x) = 2 e^{-2(x-1)}$ para $x > 1$ es una $\text{Exp}(\lambda = 2)$ trasladada en $1 \implies \mu = 1 + \frac{1}{2} = 1,5$ y $\sigma^2 = \frac{1}{2^2} = \frac{1}{4}$.

- **Gamma / Erlang $T \sim \text{Gamma}(\alpha, \beta)$ (`pp. 68, 84`):** tiempo total hasta el **$\alpha$-ésimo evento Poisson** (suma de $\alpha$ exponenciales independientes e idénticas con escala $\beta = 1/\lambda$).
  $$f(x) = \frac{x^{\alpha - 1} e^{-x/\beta}}{\beta^\alpha \Gamma(\alpha)} \quad (x > 0), \qquad \mu = \alpha \beta, \qquad \sigma^2 = \alpha \beta^2$$

> **ALERTA ROJA DE CONVENCIÓN — Gamma (`FE Handbook p. 84` vs. UC):**
> - **FE Handbook (`p. 84`):** forma $\alpha$ y **escala** $\beta = 1/\lambda \implies \mu = \alpha \beta,\; \sigma^2 = \alpha \beta^2$.
> - **Apunte UC (`Libro_Apunte_EYP1113`):** forma $k$ y **tasa** $\nu = \lambda \implies \mu = k/\nu,\; \sigma^2 = k/\nu^2$.
> - **Propiedades de $\Gamma(\alpha)$ (`p. 68`):** $\Gamma(n) = (n-1)!$ para $n \in \mathbb{N}$, $\Gamma(\alpha + 1) = \alpha\,\Gamma(\alpha)$, y $\Gamma(1/2) = \sqrt{\pi}$.
> - **Dualidad Poisson–Gamma (truco Casio presencial para $\alpha = k$ entero):** que el $k$-ésimo evento ocurra *después* de $t$ equivale a que ocurran *a lo más* $k - 1$ eventos en $[0, t]$:
>   $$P(T_k > t) = P(X_t \le k - 1) = \sum_{x=0}^{k-1} \frac{(\lambda t)^x e^{-\lambda t}}{x!}, \qquad P(T_k \le t) = 1 - P(X_t \le k - 1)$$

- **Normal $X \sim N(\mu, \sigma^2)$ y Teorema Central del Límite (`pp. 67, 76, 84`):**
  - Estandarización: $Z = \frac{X - \mu}{\sigma} \sim N(0, 1)$.
  - La tabla `Unit Normal Distribution` (`p. 76`) tiene 5 columnas clave: **`x`** (valor $z \ge 0$), **`f(x)`** (altura de la campana), **`F(x)`** (área desde $-\infty$ hasta $z$, siempre $\ge 0,5$), **`R(x)`** (cola derecha $P(Z > z) = 1 - F(z)$), y **`2R(x)`** (ambas colas $P(|Z| > z) = \alpha$).
  - *Micro-ejemplo:* para $90\%$ de confianza ($\alpha = 0,10$), busca **`2R(x) = 0,10`** (o `R(x) = 0,05`) $\implies x = z_{0,05} = 1,645$.
  - **Combinaciones lineales de Normales independientes:** siguen siendo exactamente Normales: $a X + b Y \sim N(a \mu_X + b \mu_Y,\; a^2 \sigma_X^2 + b^2 \sigma_Y^2)$.
  - **Teorema Central del Límite (TCL, `p. 67`):** para muestras grandes ($n \ge 30$, o cualquier $n$ si la población ya es Normal), la media muestral cumple:
    $$\bar{X} \sim N\left(\mu,\; \frac{\sigma^2}{n}\right) \implies Z = \frac{\bar{X} - \mu}{\sigma / \sqrt{n}}$$
    *No olvidar:* en el denominador va $\sigma / \sqrt{n}$ (**error estándar**), nunca $\sigma$ solo.

> **DISTRIBUCIÓN FALTANTE EN EL HANDBOOK — Log-Normal($\lambda, \zeta$) (¡Sí cae en ECF `2025-2 P11`!):**  
> No aparece en `FE Handbook p. 84`. Definición: $X \sim \text{Log-Normal}(\lambda, \zeta) \iff \ln(X) \sim N(\lambda, \zeta^2)$.
> $$P(X \le x) = \Phi\left(\frac{\ln(x) - \lambda}{\zeta}\right), \qquad \text{Mediana} = e^{\lambda}, \qquad E[X] = e^{\lambda + \zeta^2/2}$$
> *Cuidado con el enunciado:* en algunas guías UC escriben $\text{Normal}(\lambda, \zeta)$ indicando desviación estándar $\zeta$ (no varianza $\zeta^2$). Verifica siempre qué parámetro entrega el problema.

- **Triangular($a, b, m$) (`p. 84`):** soporte $[a, b]$ con moda (vértice pico) en $m$. Atajo instantáneo sin integrar por tramos (útil en ítems como `2025-2 P10`):
  $$\mu = \frac{a + b + m}{3}, \qquad \sigma^2 = \frac{a^2 + b^2 + m^2 - a b - a m - b m}{18}$$
- **Weibull($\alpha, \beta$) (`p. 84`):** tiempos de falla con tasa variable. *Alerta de convención:* el FE Handbook usa $f(x) = \frac{\alpha}{\beta} x^{\alpha-1} e^{-x^\alpha/\beta}$ ($F(x) = 1 - e^{-x^\alpha/\beta}$), mientras el apunte UC usa forma $\beta$ y escala $\eta$: $f(x) = \frac{\beta}{\eta}\left(\frac{x}{\eta}\right)^{\beta-1} e^{-(x/\eta)^\beta}$. Si la forma vale $1$, se reduce a una Exponencial.
- **Beta (soporte $(0, 1)$, no está en `p. 84`):** modela proporciones/porcentajes acotados en $(0, 1)$; caso particular clásico `EYP1113`: $f(x) = \alpha x^{\alpha-1}$ ($\alpha > 0$, $\text{Beta}(\alpha, 1)$), con $\mu = \frac{\alpha}{\alpha+1}$.

#### 2.4.3 Distribuciones Muestrales y Mapa de Conexiones (`pp. imp. 68, 77–79` / `PDF 44, 53–55`)

- **Chi-cuadrado $\chi^2(\nu)$ (`pp. 68, 79`):** suma de $\nu$ Normales estándar independientes al cuadrado ($\sum_{i=1}^\nu Z_i^2$). Es el caso particular $\text{Gamma}(\alpha = \nu/2,\; \beta = 2)$, con $\mu = \nu$ y $\sigma^2 = 2 \nu$.
  - **Uso estrella en ECF — Test de Bondad de Ajuste $\chi^2$ (`p. 79`):**
    $$\chi^2_{\text{obs}} = \sum_{i=1}^k \frac{(O_i - E_i)^2}{E_i}, \qquad \nu = k - 1 - p$$
    donde $k$ es el número de categorías/intervalos y $p$ es la cantidad de parámetros estimados desde la muestra (ej. $p = 1$ si estimaste $\lambda$ de una Poisson o Exponencial). Se **rechaza** $H_0$ al nivel $\alpha$ si $\chi^2_{\text{obs}} > \chi^2_{\alpha, \nu}$ (`p. 79`).
- **$t$-Student($\nu$) (`pp. 68, 77`):** se usa para $\mu$ con $\sigma$ desconocida y muestra pequeña ($\nu = n - 1$).
- **$F$-Fisher($\nu_1, \nu_2$) (`p. 78`):** cociente de dos $\chi^2$ normalizadas; sirve para comparar varianzas ($\sigma_1^2 / \sigma_2^2$) o en tablas ANOVA.

**Mapa rápido de conexiones entre familias:**
- **Discretas de éxito/fracaso:** $\text{Bernoulli}(p)$ (suma de $n$) $\to$ $\text{Binomial}(n, p)$ $\leftarrow$ $\text{Hipergeométrica}(n, r, N)$ (si $n/N \le 0,05$).
- **Discretas de espera:** $\text{Bernoulli}(p)$ (hasta 1er éxito) $\to$ $\text{Geométrica}(p)$ (suma de $r$) $\to$ $\text{Binomial Negativa}(r, p)$.
- **Proceso de Poisson:** conteo $\text{Poisson}(\lambda t)$ $\leftrightarrow$ espera de $1$ evento $\text{Exp}(\beta = 1/\lambda)$ (suma de $k$) $\to$ $\text{Gamma}(k, \beta = 1/\lambda)$ $\to$ $\chi^2(\nu)$ (si $\alpha = \nu/2,\; \beta = 2$).
- **Transformaciones:** $Y \sim N(\lambda, \zeta^2) \implies e^Y \sim \text{Log-Normal}(\lambda, \zeta)$; traslación $X + c$ corre la media en $+c$ y **mantiene $\text{Var}(X)$**.

### 2.5 Distribuciones Conjuntas, Marginales y Condicionales (`p. 65`)

- **Marginal** (eliminar la otra variable integrando en **todo su soporte**):
  $$f_{X}\,(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,d y, \qquad f_{Y}\,(y) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,d x$$
- **Condicional** (fijar el valor de $X = x$ y renormalizar dividiendo por la marginal):
  $$f_{Y \mid X=x}\,(y) = \frac{f_{X,Y}(x, y)}{f_{X}\,(x)}$$
  *Chequeo rápido:* una densidad condicional válida siempre cumple $\int f_{Y \mid X=x}\,(y)\,d y = 1$ sobre el soporte de $y$.
- **Independencia:** $X$ e $Y$ son independientes si $f_{X,Y}(x, y) = f_{X}\,(x)\,f_{Y}\,(y)$ (y el soporte es rectangular). Si son independientes, $\text{Cov}(X, Y) = 0$ (ojo: el recíproco no siempre vale).

### 2.6 Intervalos de Confianza para la Media $\mu$: $Z$ vs. $t$ (`pp. 74–77`)

**Árbol de decisión de 1 segundo:**

| ¿Conoces $\sigma$ poblacional? | Estadístico / Tabla | Fórmula del Intervalo de Confianza $(1 - \alpha)$ |
| :--- | :--- | :--- |
| **Sí** ($\sigma$ dada en enunciado) | **Normal $Z$** (`pp. 74, 76`) | $\bar{x} \pm Z_{\alpha/2}\,\frac{\sigma}{\sqrt{n}}$ |
| **No** (solo tienes $s$ de la muestra) | **$t$-Student** (`pp. 74, 77`) | $\bar{x} \pm t_{\alpha/2,\, n-1}\,\frac{s}{\sqrt{n}}$ |

- **Valores $Z_{\alpha/2}$ frecuentes (dos colas, `p. 76`):** $90\% \to 1,645$ · $95\% \to 1,960$ · $99\% \to 2,576$.
- **Cómo entrar a la tabla $t$ (`p. 77`):**
  1. Calcula grados de libertad **$\nu = n - 1$** (no uses $n$).
  2. Calcula la **cola superior $\alpha/2 = \frac{1 - \text{Confianza}}{2}$** (ej. para $95\%$, $\alpha = 0,05 \implies$ columna `0,025`).
  3. Lee la intersección (siempre es un poco **mayor** que el valor $Z$ equivalente, por la incertidumbre extra de estimar $\sigma$).

### 2.7 Regresión Lineal Mínimos Cuadrados y Correlación (`pp. 69–70`)

Para el modelo $\hat{y} = a + b x$ (en el Handbook: $\hat{y} = \hat{b}_0 + \hat{b}_1 x$):

$$S_{x x} = \sum x_i^2 - \frac{(\sum x_i)^2}{n} \qquad S_{x y} = \sum x_i y_i - \frac{(\sum x_i)(\sum y_i)}{n} \qquad S_{y y} = \sum y_i^2 - \frac{(\sum y_i)^2}{n}$$

- **Pendiente:** $b = \frac{S_{x y}}{S_{x x}}$ (como $S_{x x} > 0$, $b$ tiene el **mismo signo** que $S_{x y}$ y que la correlación $r$).
- **Intercepto:** $a = \bar{y} - b\,\bar{x}$ (**propiedad clave:** la recta ajustada siempre pasa por $(\bar{x}, \bar{y})$).
- **Correlación y determinación:** $r = \frac{S_{x y}}{\sqrt{S_{x x}\,S_{y y}}} \in [-1, 1]$ y $R^2 = r^2$ (fracción de la variabilidad de $y$ explicada por el modelo lineal).

<!-- keep-start -->
### Mapa Rápido de Páginas (`FE_Handbook_10-1_Version_ECF.pdf`)

| Bloque Temático | Pág. impresa (Pág. PDF) | Qué buscar en el examen |
| :--- | :---: | :--- |
| Media, Varianza, Mediana, Moda | `p. 63 (PDF 39)` | $\bar{X}$, $s^2$ (divisor $n-1$) vs. $\sigma^2$ ($N$). |
| Conteo y Probabilidad Total | `p. 64 (PDF 40)` | $P(n,r)$, $C(n,r)$, $P(A \cup B)$, $P(A \mid B)$. |
| Teorema de Bayes, PDF y CDF | `p. 65 (PDF 41)` | $P(B_j \mid A)$, $\int f(x)\,d x = 1$, marginal y condicional. |
| Esperanza, Comb. Lineales, Binomial, TCL | `pp. 66–67 (PDF 42–43)` | $E[X]$, $\text{Var}(a X + b Y)$, $Z = \frac{\bar{X}-\mu}{\sigma/\sqrt{n}}$. |
| $t$, $\chi^2$ y Función Gamma $\Gamma(n)$ | `p. 68 (PDF 44)` | Densidades $t$ y $\chi^2$, $\Gamma(n) = (n-1)!$. |
| Regresión Lineal y Correlación | `pp. 69–70 (PDF 45–46)` | $S_{x x}, S_{x y}, S_{y y}$, $\hat{b}_1, \hat{b}_0$, $r$ y $R^2$. |
| Intervalos de Confianza | `pp. 74–75 (PDF 50–51)` | Caso $\sigma$ conocida ($Z$) vs. $\sigma$ desconocida ($t_{n-1}$). |
| Tablas Estadísticas | `pp. 76–81 (PDF 52–57)` | Normal (`p. 76`), $t$ (`p. 77`), $F$ (`p. 78`), $\chi^2$ (`p. 79`), Binomial (`pp. 80–81`). |
| Resumen de Distribuciones (12 familias) | `p. 84 (PDF 60)` | Bin., Hiperg., Poisson, Geom., Bin. Neg., Multin., Unif., Gamma, Exp. ($\beta=1/\lambda$), Weibull, Normal, Triangular. *(Log-Normal y Beta NO están en p. 84).* |
<!-- keep-end -->

<!-- pagebreak -->

## Sección 3 — Clave Rápida del Pre-Test (Página 1)

Revisa tus respuestas de la Página 1 antes de avanzar a los ejercicios:

1. **Exponencial** con media $\beta = \frac{1}{\lambda} = \frac{1}{6}\text{ hora}$ (`10 min`). En el FE Handbook (`p. 84`): $f(t) = \frac{1}{\beta} e^{-t/\beta}$ y $\mu = \beta$.
2. **Marginal:** $f_{X}\,(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,d y$; **Condicional:** $f_{Y \mid X=x}\,(y) = \frac{f_{X,Y}(x, y)}{f_{X}\,(x)}$ (`p. 65`).
3. Si la desviación estándar poblacional **$\sigma$ es conocida** (usa Normal $Z$) o **desconocida** y solo tienes $s$ muestral (usa $t_{n-1}$, `p. 74`).
4. $b = \frac{S_{x y}}{S_{x x}}$ tiene el **mismo signo que $S_{x y}$** (porque $S_{x x} > 0$), y la recta siempre pasa por el centroide **$(\bar{x}, \bar{y})$**.
5. Porque la **baja prevalencia ($4\%$)** hace que el $96\%$ de personas sanas multiplique a los falsos positivos en el denominador de Bayes, superando a los verdaderos positivos.
6. Distribución **Gamma / Erlang** con forma $10$: en el **FE Handbook (`p. 84`)** usa escala $\beta = \frac{1}{\lambda} = \frac{1}{20} = 0,05\text{ h}$ ($\text{Gamma}(\alpha = 10;\, \beta = 0,05)$, con $\mu = \alpha \beta = 0,5\text{ h}$); en `Libro_Apunte_EYP1113` usa tasa $\nu = 20\text{ autos/h}$ ($\text{Gamma}(k = 10;\, \nu = 20)$, con $\mu = k/\nu = 0,5\text{ h}$).
7. La **Binomial** fija $n$ y cuenta éxitos; la **Geométrica** espera el **1er** éxito; la **Binomial Negativa** espera el **$r$-ésimo** éxito (cuidar en `p. 84` *Mean* $r/p$ = ensayos totales vs. $r(1-p)/p$ = fracasos previos). En **Log-Normal**, se toma logaritmo natural: $\ln(P) \sim N(\lambda, \zeta^2) \implies Z = \frac{\ln(P) - \lambda}{\zeta}$ en tabla `p. 76`.

<!-- pagebreak -->

## Sección 4 — Tabla de Gatillos (Reconocimiento en 10 segundos)

| Si el enunciado dice... | Modelo / Herramienta | Trampa Frecuente |
| :--- | :--- | :--- |
| "proporción de grupos + tasa dentro de cada grupo" | Probabilidad Total / Bayes (`pp. 64–65`) | Sumar porcentajes directos sin ponderar por tamaño de grupo. |
| "$n$ ensayos independientes, prob. fija $p$, contar éxitos" | Binomial (`pp. 80–81, 84`) | En cola derecha ($\ge k$), reformular al complemento ($\le n - k$) para leer tabla acumulada. |
| "muestreo **sin reemplazo** desde lote finito $N$" | Hipergeométrica (`p. 84`) / Bin. si $n/N \le 0,05$ | Usar Binomial cuando $n > 5\%$ de $N$. |
| "ensayos hasta el **1er éxito**" / "**$r$-ésimo éxito**" | Geométrica / Bin. Negativa (`p. 84`) | Confundir ensayos totales ($E = r/p$) con fracasos previos ($E = r(1-p)/p$) en `p. 84`. |
| "tasa constante $\lambda$ (Poisson), tiempo hasta **próximo** evento" | Exponencial `p. 84` ($F(t) = 1 - e^{-\lambda t}$) | Mezclar días con minutos u horas; invertir $\lambda$ con $\beta$. |
| "tasa constante $\lambda$ (Poisson), tiempo hasta el **$k$-ésimo** evento" | Gamma / Erlang (`p. 84`, $\beta = 1/\lambda$) | Usar $\lambda$ en vez de $\beta$; para CDF usar dualidad Poisson con Casio. |
| "variable positiva con $\ln X$ Normal (**Log-Normal**)" | $Z = \frac{\ln(x) - \lambda}{\zeta}$ (`p. 76`) | Buscarla en `p. 84` (no está) o olvidar tomar $\ln(x)$. |
| "densidad constante en $[a, b]$" / "triangular por tramos" | Uniforme / Triangular (`p. 84`) | Integrar por tramos cuando $\mu = \frac{a+b+m}{3}$ sale directo. |
| "densidad desplazada ($x > a$)" | Traslación $X = Y + a$ | Sumar $a$ a la varianza (la traslación **solo** mueve la media). |
| "tabla de frecuencias observadas $O_i$ vs. esperadas $E_i$" | Bondad de ajuste $\chi^2$ (`p. 79`) | Usar $\nu = k - 1$ olvidando restar $p$ parámetros estimados ($\nu = k - 1 - p$). |
| "densidad $f(x)$ o $f(x,y)$ en soporte $[a,b]$" | Integral definida de $x\,f(x)$ o $f_{X,Y}/f_X$ (`p. 65`) | Olvidar restringir los límites de integración al soporte real. |
| "muestra normal, desv. estándar poblacional $\sigma$ conocida" | IC $Z$: $\bar{x} \pm Z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$ (`pp. 74–76`) | Confundir $Z_{\alpha/2}$ (dos colas, ej. $90\% \to 1,645$) con $Z_\alpha$ ($1,282$). |
| "muestra normal, desv. estándar muestral $s$ ($\sigma$ desconocida)" | IC $t$: $\bar{x} \pm t_{\alpha/2, n-1}\frac{s}{\sqrt{n}}$ (`pp. 74, 77`) | Entrar a tabla $t$ con $n$ en vez de $\nu = n - 1$ grados de libertad. |
| "datos resumidos $\sum x_i, \sum y_i, \sum x_i^2, \sum x_i y_i$" | Regresión lineal (`pp. 69–70`) | Calcular $S_{x y}$ sin restar $\frac{(\sum x_i)(\sum y_i)}{n}$ o invertir $a$ y $b$. |

<!-- pagebreak -->

## Sección 5 — Práctica Graduada (`1A -> 1B -> 2–3`)

> **Aislamiento de ayudas:** Las pistas paso a paso (corte duro 15 min) están en `02_Hints_Graduados_EYP1113.pdf` y las soluciones finales en `Soluciones\03_Pauta_EYP1113.pdf` (dentro de esta misma carpeta).

### Nivel 1A — Ejemplo Resuelto Completo (`P1`)

<!-- keep-start -->
#### `P1` (`EYP1113-3-4` — Esperanza de VA Continua)
Sea $W$ una variable aleatoria continua con densidad $f_W(w) = 2(w - 1)$ para $1 < w < 2$ (y $0$ fuera de ese intervalo). Determine la esperanza $E[W]$.  
Opciones: a) `0,667` | b) `1,000` | c) `1,500` | d) `1,667`.

**Resolución guiada:**
- **Paso 1 — Verificación de soporte:** Integrar únicamente en $(1, 2)$, no en $(-\infty, \infty)$ ni $(0, 2)$. Check rápido: $\int_1^2 2(w - 1)\,d w = [(w - 1)^2]_1^2 = 1 - 0 = 1$.
- **Paso 2 — Definición de esperanza (`p. 66`):**
  $$E[W] = \int_1^2 w \cdot 2(w - 1)\,d w = 2\int_1^2 (w^2 - w)\,d w$$
- **Paso 3 — Evaluación:**
  $$E[W] = 2\left[\frac{w^3}{3} - \frac{w^2}{2}\right]_1^2 = 2\left[\left(\frac{8}{3} - 2\right) - \left(\frac{1}{3} - \frac{1}{2}\right)\right] = 2\left(\frac{2}{3} + \frac{1}{6}\right) = \frac{5}{3} \approx 1,667$$
- **Paso 4 — Control de coherencia:** Como $f_W(w)$ es lineal creciente de $0$ (en $w=1$) a $2$ (en $w=2$), el centroide del triángulo queda en $1 + \frac{2}{3}(2 - 1) = \frac{5}{3} \approx 1,667$. Respuesta: **d)**.
<!-- keep-end -->

---

### Nivel 1B — Ejemplos Desvanecidos (Completa los espacios en papel)

<!-- keep-start -->
#### `P2` (`EYP1113-3-8` — Proceso Poisson y Tiempo de Espera)
Un cliente de un banco recibe notificaciones a razón de $8,2$ notificaciones por día, siguiendo un proceso de Poisson. Si acaba de recibir una notificación, ¿cuál es el valor **MÁS CERCANO** a la probabilidad de que reciba la próxima dentro de los próximos $30$ minutos?  
Opciones: a) `0,0166` | b) `0,1570` | c) `0,8430` | d) `0,9834`.

- **Paso 1 (Uniformar unidad temporal):** $1\text{ día} = 24\text{ horas} = 48$ bloques de $30$ minutos.
- **Paso 2 (Tasa por intervalo de $30\text{ min}$):** $\lambda_{30} = \frac{\text{8,2}}{48} \approx 0,17083\ \text{eventos}/(30\text{ min})$, o bien en días $t = \frac{1}{48}\ \text{día}$ con $\lambda = \frac{\text{8,2}}{\text{día}}$ ($\beta = \frac{1}{\text{8,2}}$).
- **Paso 3 (Tu trabajo — escribe la CDF de la Exponencial, `p. 84`):**
  $$P(T \le 30\text{ min}) = F(t) = 1 - e^{-(\text{________})} = \text{____________}$$
- **Paso 4 (Tu trabajo — evalúa en calculadora y marca alternativa):** `____________`
<!-- keep-end -->

<!-- keep-start -->
#### `P3` (`EYP1113-4-2` — Densidad Condicional Bivariada)
Dos variables aleatorias $X$ e $Y$ tienen densidad conjunta $f_{X,Y}(x, y) = 1 - x + y$ para $0 < x < 1$, $0 < y < 1$. Determine la densidad condicional $f_{Y \mid X=0,2}(y)$ (en su soporte $0 < y < 1$).  
Opciones: a) $\frac{2+10y}{7}$ | b) $\frac{10+2y}{11}$ | c) $\frac{8+10y}{13}$ | d) $\frac{10+8y}{14}$.

- **Paso 1 (Evaluar la conjunta en $x = 0,2$):**
  $$f_{X,Y}(0,2,\, y) = 1 - 0,2 + y = 0,8 + y, \quad 0 < y < 1$$
- **Paso 2 (Tu trabajo — hallar la marginal $f_X(0,2)$, `p. 65`):**
  $$f_X(0,2) = \int_{\text{___}}^{\text{___}} (0,8 + y)\,d y = \text{____________}$$
- **Paso 3 (Tu trabajo — formar el cociente $f_{Y \mid X=0,2}(y)$ y simplificar a fracción entera):**
  $$f_{Y \mid X=0,2}(y) = \frac{f_{X,Y}(0,2,\, y)}{f_X(0,2)} = \text{________________}$$
<!-- keep-end -->

---

### Nivel 2–3 — Práctica Autónoma Cronometrada (Corte duro: 15 min antes de abrir Hints)

<!-- keep-start -->
#### `P4` (`EYP1113-8-2` — Regresión Lineal Mínimos Cuadrados)
En un campo de árboles frutales se estudió durante $n = 5$ años la relación lineal entre precipitación total anual $x$ (mm) y fruta cosechada $y$ (toneladas):

$$\sum_{i=1}^5 x_i = 3,0 \qquad \sum_{i=1}^5 y_i = 354,8 \qquad \sum_{i=1}^5 x_i^2 = 1,9 \qquad \sum_{i=1}^5 y_i^2 = 25613 \qquad \sum_{i=1}^5 x_i y_i = 218$$

Para el modelo $E(Y) = a + b \cdot x$, ¿cuál es la recta estimada más cercana?

- a) $y = -3632,5 + 51,2 x$
- b) $y = 2,12 + 114,7 x$
- c) $y = 40,2 + 51,2 x$
- d) $y = 70,9 + 0,012 x$
<!-- keep-end -->

<!-- keep-start -->
#### `P5` (Teorema de Bayes — Test Diagnóstico)
Una falla estructural poco frecuente ocurre en el $4\%$ de las piezas fabricadas ($P(D) = 0,04$). Una inspección por ultrasonido detecta la falla cuando está presente con probabilidad $0,95$ ($P(+ \mid D) = 0,95$), pero arroja falso positivo en el $10\%$ de las piezas sanas ($P(+ \mid D^c) = 0,10$). Si una pieza elegida al azar da resultado positivo ($+$), calcule $P(D \mid +)$ en porcentaje (con 1 decimal).
<!-- keep-end -->

<!-- keep-start -->
#### `P6` (Intervalo de Confianza con $\sigma$ Desconocida)
Se midió la resistencia eléctrica de una muestra aleatoria de $n = 16$ componentes provenientes de una población normal, obteniéndose una media muestral $\bar{x} = 100,40\,\Omega$ y una desviación estándar muestral $s = 2,00\,\Omega$ (se desconoce $\sigma$). Usando la tabla $t$ del FE Handbook (`p. 77`), construya el intervalo de confianza del $95\%$ para la resistencia media poblacional $\mu$.
<!-- keep-end -->

<!-- keep-start -->
#### `P7` (`EYP1113-2-6` — Gamma / Erlang en Proceso Poisson)
En un cajero de estacionamiento se ha instalado un aparato que mide el tiempo $T$ (en horas) transcurrido cada $10$ automóviles que pasan por la caja (es decir, entre la llegada de un automóvil y el décimo después de este). Suponga que el número de automóviles que pasan por caja sigue un proceso de Poisson con tasa $\lambda = 20$ llegadas por hora. Considere las siguientes afirmaciones:

- I. El tiempo transcurrido entre $10$ llegadas distribuye $\text{Gamma}(\alpha = 10;\, \beta = 0,05)$ (notación del FE Handbook `p. 84`: forma y escala).
- II. El tiempo esperado entre $10$ llegadas es $10$ veces el tiempo esperado entre llegadas consecutivas.
- III. El tiempo esperado entre llegadas consecutivas es de $0,05$ horas.

¿Cuáles son **CORRECTAS**?

- a) Solo I y II
- b) Solo I y III
- c) Solo II y III
- d) I, II y III
<!-- keep-end -->

<!-- keep-start -->
#### `P8` (Binomial Negativa — Ensayos Totales vs. Fracasos Previos)
En una línea de control de calidad, cada pieza inspeccionada de manera independiente resulta conforme con probabilidad $p = 0,25$. Un técnico inspecciona piezas una por una y se detiene exactamente al encontrar $r = 3$ piezas conformes. Sea $X$ el **número total de piezas inspeccionadas** y sea $Y = X - 3$ el **número de piezas NO conformes** previas a detenerse. ¿Cuál alternativa reporta correctamente $P(X = 5)$, $E[X]$ y $E[Y]$?

- a) `0,0527` · `12` · `9`
- b) `0,0527` · `9` · `12`
- c) `0,0879` · `12` · `9`
- d) `0,0088` · `12` · `9`
<!-- keep-end -->

<!-- keep-start -->
#### `P9` (`EYP1113-3-5` — Distribución Log-Normal)
Durante un día de lluvia en invierno, la cantidad $P$ de lluvia caída (en $\text{mm/m}^2$) sigue una distribución Log-Normal con parámetros $\lambda = 3$ y $\zeta = 0,2$, es decir, $\ln(P) \sim N(3;\, 0,2^2)$. Usando la tabla `Unit Normal Distribution` (`p. 76`), ¿cuál es el valor **MÁS CERCANO** a la probabilidad de que en un día de lluvia caiga **menos de $18\ \text{mm/m}^2$**?

- a) `4,4%`
- b) `29,1%`
- c) `70,9%`
- d) `95,6%`
<!-- keep-end -->

<!-- keep-start -->
#### `P10` (`EYP1113-3-1` — Binomial Acumulada con Tabla `p. 81`)
Valentina atiende pacientes en una clínica. En una jornada tiene agendados $n = 20$ pacientes y recibirá un bono si asisten **$18$ o más** pacientes. Suponga que cada paciente puede faltar de forma independiente con probabilidad del $10\%$. Usando la tabla `Cumulative Binomial Probabilities` del FE Handbook (`p. 81`), ¿cuál es el valor **MÁS CERCANO** a la probabilidad de que Valentina reciba un bono?

- a) `12,2%`
- b) `49,2%`
- c) `67,7%`
- d) `86,3%`
<!-- keep-end -->

<!-- keep-start -->
#### `P11` (`EYP1113-2-2` — Exponencial Trasladada)
La siguiente función representa la densidad de una variable aleatoria $X$ llamada "exponencial trasladada":

$$f(x) = 2 e^{-2(x - 1)}, \quad x > 1$$

(y $f(x) = 0$ en otro caso). ¿Cuál de los siguientes valores equivale a la **varianza** $\text{Var}(X)$?

- a) `1/4`
- b) `5/4`
- c) `6/4`
- d) `9/4`
<!-- keep-end -->
