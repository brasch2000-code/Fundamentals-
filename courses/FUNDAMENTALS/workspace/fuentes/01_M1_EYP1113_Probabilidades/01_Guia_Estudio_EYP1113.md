# Guía de Estudio — Unidad 1: EYP1113 Probabilidades y Estadística (12 preg. ECF)

**Bloques asignados:** `FUND-S1.2` (Pre-Test + Repaso Teórico + `P1–P3`) y `FUND-S1.3` (`P4–P6` autónomos).  
**Material obligatorio:** `00_General\FE_Handbook_10-1_Version_ECF.pdf` (`pp. 63–84`) + calculadora `Casio FX-82TL/FX-82MS`. **Prohibido** buscar fórmulas en internet.

---

## Sección 1 — Pre-Test Conceptual (10 min, Libro Cerrado)

Responde por escrito **antes** de leer el repaso teórico o abrir el FE Handbook. Es calentamiento diagnóstico, no nota: **las respuestas razonadas están en la Sección 3** al terminar la teoría.

1. Si la llegada de clientes sigue un proceso de Poisson con tasa media $\lambda = 6\ \text{clientes/hora}$, ¿qué distribución sigue el tiempo de espera $T$ hasta el próximo cliente y qué parámetro $\beta$ usa el **FE Handbook 10.1**?
2. Dada una densidad conjunta $f_{X,Y}(x, y)$, escribe cómo se obtiene la densidad marginal $f_X(x)$ y la densidad condicional $f_{Y \mid X=x}(y)$.
3. En un intervalo de confianza para la media poblacional $\mu$ con muestra pequeña ($n = 16$), ¿qué único dato decide si usas tabla Normal estándar ($Z$) o tabla $t$ de Student ($t_{n-1}$)?
4. En regresión lineal $y = a + b x$ por mínimos cuadrados, ¿qué signo tiene la pendiente $b$ respecto a $S_{x y}$, y por qué punto siempre pasa la línea ajustada?
5. Si un test médico tiene $95\%$ de sensibilidad y una enfermedad afecta solo al $4\%$ de la población, ¿por qué $P(\text{Enfermo} \mid +)$ suele ser mucho menor que $95\%$?

**Espacio breve para tus notas de respuesta (1–5):**
- 1) `____________________________________________________________________________`
- 2) `____________________________________________________________________________`
- 3) `____________________________________________________________________________`
- 4) `____________________________________________________________________________`
- 5) `____________________________________________________________________________`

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

### 2.4 Distribuciones Clave y Teorema Central del Límite (`pp. 66–67, 76, 80–81, 84`)

- **Binomial $X \sim \text{Bin}(n, p)$ (`pp. 66, 80–81, 84`):** número de éxitos en $n$ ensayos independientes con probabilidad fija $p$.
  $$P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \qquad \mu = n p, \qquad \sigma^2 = n p (1 - p)$$
- **Poisson $X \sim \text{Poisson}(\lambda t)$ (`p. 84`):** número de eventos que ocurren en un intervalo de tamaño $t$ a tasa constante $\lambda$:
  $$P(X = k) = \frac{(\lambda t)^k e^{-\lambda t}}{k!}, \qquad \mu = \sigma^2 = \lambda t$$
- **Exponencial — tiempo entre eventos Poisson (`p. 84`):**

> **ALERTA ROJA DE CONVENCIÓN (`p. 84`):** En el FE Handbook, la Exponencial usa su **media** $\beta = 1/\lambda$ (tiempo promedio por evento), **NO** la tasa $\lambda$ (eventos por unidad de tiempo):
> $$f(t) = \frac{1}{\beta} e^{-t/\beta} = \lambda e^{-\lambda t}, \qquad F(t) = P(T \le t) = 1 - e^{-t/\beta} = 1 - e^{-\lambda t} \quad (t \ge 0)$$
> - **Conversión segura de unidades:** asegura que el producto $\lambda t$ (o $t/\beta$) sea **adimensional**. Ej.: $8,2\text{ eventos/día}$ durante $30\text{ min}$ $\to t = \frac{30}{1440}\text{ día} = \frac{1}{48}\text{ día} \implies \lambda t = \frac{\text{8,2}}{48}$.
> - **Falta de memoria:** $P(T > s + t \mid T > s) = P(T > t)$ (haber esperado $s$ minutos no cambia la distribución del tiempo restante).

- **Normal estándar y lectura de la tabla (`p. 76`):**
  - Estandarización: $Z = \frac{X - \mu}{\sigma} \sim N(0, 1)$.
  - La tabla `Unit Normal Distribution` (`p. 76`) tiene 5 columnas clave: **`x`** (tu valor $z \ge 0$), **`f(x)`** (altura de la campana, casi no se usa), **`F(x)`** (área acumulada desde $-\infty$ hasta $z$, siempre $\ge 0,5$), **`R(x)`** (cola derecha $P(Z > z) = 1 - F(z)$), y **`2R(x)`** (suma de ambas colas $P(|Z| > z) = \alpha$).
  - *Micro-ejemplo:* para $90\%$ de confianza ($\alpha = 0,10$), busca **`2R(x) = 0,10`** (o `R(x) = 0,05`) $\implies x = z_{0,05} = 1,645$.
- **Teorema Central del Límite (TCL, `p. 67`):** para muestras grandes ($n \ge 30$, o cualquier $n$ si la población ya es Normal), la media muestral se distribuye aproximadamente:
  $$\bar{X} \sim N\left(\mu,\; \frac{\sigma^2}{n}\right) \implies Z = \frac{\bar{X} - \mu}{\sigma / \sqrt{n}}$$
  *No olvidar:* en el denominador va $\sigma / \sqrt{n}$ (**error estándar**), nunca $\sigma$ solo.

### 2.5 Distribuciones Conjuntas, Marginales y Condicionales (`p. 65`)

- **Marginal** (eliminar la otra variable integrando en **todo su soporte**):
  $$f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,d y, \qquad f_Y(y) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,d x$$
- **Condicional** (fijar el valor de $X = x$ y renormalizar dividiendo por la marginal):
  $$f_{Y \mid X=x}(y) = \frac{f_{X,Y}(x, y)}{f_X(x)}$$
  *Chequeo rápido:* una densidad condicional válida siempre cumple $\int f_{Y \mid X=x}(y)\,d y = 1$ sobre el soporte de $y$.
- **Independencia:** $X$ e $Y$ son independientes si $f_{X,Y}(x, y) = f_X(x)\,f_Y(y)$ (y el soporte es rectangular). Si son independientes, $\text{Cov}(X, Y) = 0$ (ojo: el recíproco no siempre vale).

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

| Bloque Temático | Páginas | Qué buscar en el examen |
| :--- | :---: | :--- |
| Media, Varianza, Mediana, Moda | `p. 63` | $\bar{X}$, $s^2$ (divisor $n-1$) vs. $\sigma^2$ ($N$). |
| Conteo y Probabilidad Total | `p. 64` | $P(n,r)$, $C(n,r)$, $P(A \cup B)$, $P(A \mid B)$. |
| Teorema de Bayes, PDF y CDF | `p. 65` | $P(B_j \mid A)$, $\int f(x)\,d x = 1$, marginal y condicional. |
| Esperanza, Comb. Lineales, Binomial, TCL | `pp. 66–67` | $E[X]$, $\text{Var}(a X + b Y)$, $Z = \frac{\bar{X}-\mu}{\sigma/\sqrt{n}}$. |
| Regresión Lineal y Correlación | `pp. 69–70` | $S_{x x}, S_{x y}, S_{y y}$, $\hat{b}_1, \hat{b}_0$, $r$ y $R^2$. |
| Intervalos de Confianza | `pp. 74–75` | Caso $\sigma$ conocida ($Z$) vs. $\sigma$ desconocida ($t_{n-1}$). |
| Tablas Estadísticas | `pp. 76–81` | Normal (`p. 76`), $t$ (`p. 77`), $F$ (`p. 78`), $\chi^2$ (`p. 79`), Binomial (`pp. 80–81`). |
| Resumen de Distribuciones | `p. 84` | Uniforme, Binomial, Geométrica, Poisson, Exponencial ($\beta = 1/\lambda$), Normal. |
<!-- keep-end -->

<!-- pagebreak -->

## Sección 3 — Clave Rápida del Pre-Test (Página 1)

Revisa tus respuestas de la Página 1 antes de avanzar a los ejercicios:

1. **Exponencial** con media $\beta = \frac{1}{\lambda} = \frac{1}{6}\text{ hora}$ (`10 min`). En el FE Handbook (`p. 84`): $f(t) = \frac{1}{\beta} e^{-t/\beta}$ y $\mu = \beta$.
2. **Marginal:** $f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,d y$; **Condicional:** $f_{Y \mid X=x}(y) = \frac{f_{X,Y}(x, y)}{f_X(x)}$ (`p. 65`).
3. Si la desviación estándar poblacional **$\sigma$ es conocida** (usa Normal $Z$) o **desconocida** y solo tienes $s$ muestral (usa $t_{n-1}$, `p. 74`).
4. $b = \frac{S_{x y}}{S_{x x}}$ tiene el **mismo signo que $S_{x y}$** (porque $S_{x x} > 0$), y la recta siempre pasa por el centroide **$(\bar{x}, \bar{y})$**.
5. Porque la **baja prevalencia ($4\%$)** hace que el $96\%$ de personas sanas multiplique a los falsos positivos en el denominador de Bayes, superando a los verdaderos positivos.

---

## Sección 4 — Tabla de Gatillos (Reconocimiento en 10 segundos)

| Si el enunciado dice... | Modelo / Herramienta | Trampa Frecuente |
| :--- | :--- | :--- |
| "proporción de grupos + tasa dentro de cada grupo" | Probabilidad Total / Bayes (`pp. 64–65`) | Sumar porcentajes directos sin ponderar por tamaño de grupo. |
| "ocurre a razón constante $\lambda$ (Poisson), tiempo hasta próximo..." | Exponencial `p. 84` ($F(t) = 1 - e^{-\lambda t}$) | Mezclar días con minutos u horas; invertir $\lambda$ con $\beta$. |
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
