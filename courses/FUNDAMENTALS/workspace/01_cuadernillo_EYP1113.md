# Cuadernillo Unidad 1 — `EYP1113`: Probabilidades y Estadística (12 preguntas en ECF)

**Bloques asignados:** `FUND-S1.2` (Teoría breve + Mapa Handbook + `P1–P3`) y `FUND-S1.3` (`P4–P6` autónomos).  
**Flujo obligatorio:** Completa primero la **Página 1** a libro cerrado -> haz tu ficha manuscrita corta revisando las páginas del **FE Handbook 10.1** indicadas -> avanza los 3 escalones (`1A -> 1B -> 2-3`). Las soluciones finales están aisladas en `vault_solutions/FUNDAMENTALS/01_pauta_EYP1113.md`.

---

## Página 1 — Pre-Test Conceptual (10 min, Sin Respuestas)

Responde por escrito antes de abrir tus apuntes o el FE Handbook:

1. Si la llegada de clientes sigue un proceso de Poisson con tasa media $\lambda = 6\ \text{clientes/hora}$, ¿qué distribución sigue el tiempo de espera $T$ hasta el próximo cliente y qué parámetro $\beta$ usa el **FE Handbook 10.1**?
2. Dada una densidad conjunta $f_{X,Y}(x,y)$, escribe cómo se obtiene la densidad marginal $f_X(x)$ y la densidad condicional $f_{Y|X=x}(y)$.
3. En un intervalo de confianza para la media poblacional $\mu$ con muestra pequeña ($n = 16$), ¿qué único dato decide si usas tabla Normal estándar ($Z$) o tabla $t$ de Student ($t_{n-1}$)?
4. En regresión lineal $y = a + b x$ por mínimos cuadrados, ¿qué signo tiene la pendiente $b$ respecto a $S_{x y}$, y por qué punto siempre pasa la línea ajustada?
5. Si un test médico tiene $95\%$ de sensibilidad y una enfermedad afecta solo al $4\%$ de la población, ¿por qué $P(\text{Enfermo} | +)$ suele ser mucho menor que $95\%$?

---

## Páginas 2–3 — Mapa FE Handbook 10.1 (`pp. 63–84`) y Arquetipos

### Guía Rápida de Páginas (`FE_Handbook_10-1_Version_ECF.pdf`)

| Bloque Temático | Páginas Handbook | Qué buscar en el examen |
| :--- | :---: | :--- |
| Media, Varianza, Mediana, Moda | `p. 63` | $\bar{X}$, $s^2$ (divisor $n-1$ muestral vs $N$ poblacional). |
| Conteo y Probabilidad Total | `p. 64` | Permutaciones $P(n,r)$, combinaciones $C(n,r)$, $P(A \cup B)$, $P(A \| B)$. |
| Teorema de Bayes, PDF y CDF | `p. 65` | $P(B_j \| A)$, $\int f(x)\,d x = 1$, $F(x) = P(X \le x)$. |
| Esperanza, Combinaciones Lineales, Binomial, TCL | `pp. 66–67` | $E[X]$, $\text{Var}(a X + b Y) = a^2\sigma_X^2 + b^2\sigma_Y^2$ (indep.), $Z = \frac{\bar{X}-\mu}{\sigma/\sqrt{n}}$. |
| Regresión Lineal y Correlación | `pp. 69–70` | $S_{x x}, S_{x y}, S_{y y}$, $\hat{b}_1 = S_{x y}/S_{x x}$, $\hat{b}_0 = \bar{y} - \hat{b}_1\bar{x}$, $R^2$. |
| Intervalos de Confianza | `pp. 74–75` | Caso $\sigma$ conocida ($Z_{\alpha/2}$) vs $\sigma$ desconocida ($t_{\alpha/2, n-1}$). |
| Tablas Estadísticas | `pp. 76–81` | Normal Unitaria (`p. 76`), $t$ (`p. 77`), $F$ (`p. 78`), $\chi^2$ (`p. 79`), Binomial (`pp. 80–81`). |
| Resumen de Distribuciones | `p. 84` | Uniforme, Binomial, Geométrica, Poisson, Exponencial, Gamma, Normal. |

> **ALERTA ROJA DE CONVENCIÓN (`p. 84`):** En el FE Handbook, la distribución **Exponencial** está parametrizada por su **media** $\beta = 1/\lambda$: $f(x) = \frac{1}{\beta} e^{-x/\beta}$ y $F(x) = 1 - e^{-x/\beta}$ ($x \ge 0$). Verifica siempre si el enunciado da la **tasa** ($\lambda$, eventos/unidad de tiempo) o la **media** ($\beta$, tiempo/evento) y homogeneiza las unidades antes de sustituir.

### Tabla de Gatillos (Reconocimiento en 10 segundos)

| Si el enunciado dice... | Modelo / Herramienta | Trampa Frecuente |
| :--- | :--- | :--- |
| "proporción de grupos + tasa dentro de cada grupo" | Probabilidad Total / Bayes (`pp. 64–65`) | Sumar porcentajes directos sin ponderar por tamaño de grupo. |
| "ocurre a razón constante $\lambda$ (Poisson), tiempo hasta próximo..." | Exponencial `p. 84` ($F(t) = 1 - e^{-\lambda t}$) | Mezclar días con minutos u horas; invertir $\lambda$ con $\beta$. |
| "densidad $f(x)$ o $f(x,y)$ en soporte $[a,b]$" | Integral definida de $x\,f(x)$ o $f_{X,Y}/f_X$ (`p. 65`) | Olvidar restringir los límites de integración al soporte real. |
| "muestra normal, desv. estándar poblacional $\sigma$ conocida" | IC $Z$: $\bar{x} \pm Z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$ (`pp. 74–76`) | Confundir $Z_{\alpha/2}$ (dos colas, ej. $90\% \to 1,645$) con $Z_\alpha$ ($1,282$). |
| "muestra normal, desv. estándar muestral $s$ ($\sigma$ desconocida)" | IC $t$: $\bar{x} \pm t_{\alpha/2, n-1}\frac{s}{\sqrt{n}}$ (`pp. 74, 77`) | Entrar a tabla $t$ con $n$ en vez de $\nu = n - 1$ grados de libertad. |
| "datos resumidos $\sum x_i, \sum y_i, \sum x_i^2, \sum x_i y_i$" | Regresión lineal (`pp. 69–70`) | Calcular $S_{x y}$ sin restar $\frac{(\sum x_i)(\sum y_i)}{n}$ o invertir $a$ y $b$. |

---

## Páginas 4+ — Práctica Graduada (`1A -> 1B -> 2-3`)

### Nivel 1A — Ejemplo Resuelto Completo (`P1`, `EYP1113-3-4`)

**Enunciado:** Sea $W$ una variable aleatoria continua con densidad $f_W(w) = 2(w - 1)$ para $1 < w < 2$ (y $0$ fuera de ese intervalo). Determine la esperanza $E[W]$.  
Opciones: a) `0,667` | b) `1,000` | c) `1,500` | d) `1,667`.

**Resolución guiada:**

- **Paso 1 — Verificación de soporte:** Integrar únicamente en $(1, 2)$, no en $(-\infty, \infty)$ ni $(0, 2)$. Check rápido: $\int_1^2 2(w-1)\,d w = [(w-1)^2]_1^2 = 1 - 0 = 1$.
- **Paso 2 — Definición de esperanza (`p. 66`):**
  $$E[W] = \int_1^2 w \cdot 2(w - 1)\,d w = 2\int_1^2 (w^2 - w)\,d w$$
- **Paso 3 — Evaluación:**
  $$E[W] = 2\left[\frac{w^3}{3} - \frac{w^2}{2}\right]_1^2 = 2\left[\left(\frac{8}{3} - 2\right) - \left(\frac{1}{3} - \frac{1}{2}\right)\right] = 2\left(\frac{2}{3} + \frac{1}{6}\right) = \frac{5}{3} \approx 1,667$$
- **Paso 4 — Control de coherencia:** Como $f_W(w)$ es lineal creciente de $0$ (en $w=1$) a $2$ (en $w=2$), el centroide del triángulo queda en $1 + \frac{2}{3}(2 - 1) = \frac{5}{3} \approx 1,667$. Respuesta: **d)**.

---

### Nivel 1B — Ejemplos Desvanecidos (Completa los espacios en papel)

#### `P2` (`EYP1113-3-8` — Proceso Poisson y Tiempo de Espera)
Un cliente de un banco recibe notificaciones a razón de $8,2$ notificaciones por día, siguiendo un proceso de Poisson. Si acaba de recibir una notificación, ¿cuál es el valor **MÁS CERCANO** a la probabilidad de que reciba la próxima dentro de los próximos $30$ minutos?  
Opciones: a) `0,0166` | b) `0,1570` | c) `0,8430` | d) `0,9834`.

- **Paso 1 (Uniformar unidad temporal):** $1\text{ día} = 24\text{ horas} = 48$ bloques de $30$ minutos.
- **Paso 2 (Tasa por intervalo de $30\text{ min}$):** $\lambda_{30} = \frac{8.2}{48} \approx 0,17083\text{ eventos}/(30\text{ min})$, o bien en días $t = \frac{1}{48}\text{ día}$ con $\lambda = 8.2 / \text{día}$ ($\beta = 1 / 8.2$).
- **Paso 3 (Tu trabajo — escribe la CDF de la Exponencial, `p. 84`):**
  $$P(T \le 30\text{ min}) = F(t) = 1 - e^{-(\text{________})} = \text{____________}$$
- **Paso 4 (Tu trabajo — evalúa en calculadora y marca alternativa):** `____________`

#### `P3` (`EYP1113-4-2` — Densidad Condicional Bivariada)
Dos variables aleatorias $X$ e $Y$ tienen densidad conjunta $f_{X,Y}(x, y) = 1 - x + y$ para $0 < x < 1$, $0 < y < 1$. Determine la densidad condicional $f_{Y|X=0,2}(y)$ (en su soporte $0 < y < 1$).  
Opciones: a) $\frac{2+10y}{7}$ | b) $\frac{10+2y}{11}$ | c) $\frac{8+10y}{13}$ | d) $\frac{10+8y}{14}$.

- **Paso 1 (Evaluar la conjunta en $x = 0,2$):**
  $$f_{X,Y}(0,2,\, y) = 1 - 0,2 + y = 0,8 + y, \quad 0 < y < 1$$
- **Paso 2 (Tu trabajo — hallar la marginal $f_X(0,2)$, `p. 65`):**
  $$f_X(0,2) = \int_{\text{___}}^{\text{___}} (0,8 + y)\,d y = \text{____________}$$
- **Paso 3 (Tu trabajo — formar el cociente $f_{Y|X=0,2}(y)$ y simplificar a fracción entera):**
  $$f_{Y|X=0,2}(y) = \frac{f_{X,Y}(0,2,\,y)}{f_X(0,2)} = \text{________________}$$

---

### Nivel 2–3 — Práctica Autónoma Cronometrada (Corte duro: 15 min antes de abrir Hints)

#### `P4` (`EYP1113-8-2` — Regresión Lineal Mínimos Cuadrados)
En un campo de árboles frutales se estudió durante $n = 5$ años la relación lineal entre precipitación total anual $x$ (mm) y fruta cosechada $y$ (toneladas):

$$\sum_{i=1}^5 x_i = 3,0 \qquad \sum_{i=1}^5 y_i = 354,8 \qquad \sum_{i=1}^5 x_i^2 = 1,9 \qquad \sum_{i=1}^5 y_i^2 = 25613 \qquad \sum_{i=1}^5 x_i y_i = 218$$

Para el modelo $E(Y) = a + b \cdot x$, ¿cuál es la recta estimada más cercana?
- a) $y = -3632,5 + 51,2 x$
- b) $y = 2,12 + 114,7 x$
- c) $y = 40,2 + 51,2 x$
- d) $y = 70,9 + 0,012 x$

#### `P5` (Teorema de Bayes — Test Diagnóstico)
Una falla estructural poco frecuente ocurre en el $4\%$ de las piezas fabricadas ($P(D) = 0,04$). Una inspección por ultrasonido detecta la falla cuando está presente con probabilidad $0,95$ ($P(+ | D) = 0,95$), pero arroja falso positivo en el $10\%$ de las piezas sanas ($P(+ | D^c) = 0,10$). Si una pieza elegida al azar da resultado positivo ($+$), calcule $P(D | +)$ en porcentaje (con 1 decimal).

#### `P6` (Intervalo de Confianza con $\sigma$ Desconocida)
Se midió la resistencia eléctrica de una muestra aleatoria de $n = 16$ componentes provenientes de una población normal, obteniéndose una media muestral $\bar{x} = 100,40\,\Omega$ y una desviación estándar muestral $s = 2,00\,\Omega$ (se desconoce $\sigma$). Usando la tabla $t$ del FE Handbook (`p. 77`), construya el intervalo de confianza del $95\%$ para la resistencia media poblacional $\mu$.
