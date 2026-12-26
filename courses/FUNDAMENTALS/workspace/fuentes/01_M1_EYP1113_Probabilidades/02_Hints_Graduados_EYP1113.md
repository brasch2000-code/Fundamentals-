# Hints Graduados — Unidad 1: EYP1113 (P2–P11)

> **REGLA DE CORTE DURO (15 MINUTOS):** Intenta el problema en papel en silencio. Solo abre el **Nivel 1** tras 15 minutos reales de bloqueo (o si llevas >3 min sin arrancar). Avanza de a **un nivel** (`Nivel 1 -> Nivel 2 -> Nivel 3`); el **Nivel 4** solo da chequeos parciales sin revelar la respuesta final (aislada en `Soluciones\03_Pauta_EYP1113.pdf` dentro de esta misma carpeta).

---

## `P2` (`EYP1113-3-8` — Tiempo hasta próxima notificación)

- **Nivel 1 (Concepto / FE Handbook):** En un proceso de Poisson de tasa $\lambda$, el tiempo $T$ entre eventos consecutivos sigue una distribución **Exponencial** (`p. 84`, con $\beta = 1/\lambda$).
- **Nivel 2 (Planteo):** Pregunta por "dentro de los próximos $30\text{ min}$", es decir, la acumulada $P(T \le t) = F(t) = 1 - e^{-t/\beta} = 1 - e^{-\lambda t}$.
- **Nivel 3 (Paso algebraico):** Como el producto $\lambda t$ es adimensional, basta multiplicar la tasa diaria ($8.2 / \text{día}$) por la fracción de día correspondiente a $30\text{ min}$ ($30 / 1440 = 1/48$).
- **Nivel 4 (Chequeo parcial):** El exponente $\lambda t$ está cerca de $0,1708$. Cuidado: $e^{-0,1708} \approx 0,8430$ es la probabilidad de que **NO** ocurra en $30\text{ min}$; debes restarlo de $1$. Verifica en la pauta aislada.

---

## `P3` (`EYP1113-4-2` — Densidad condicional $f_{Y|X=0,2}(y)$)

- **Nivel 1 (Concepto / FE Handbook):** Definición de densidad condicional en `p. 65`: $f_{Y|X}(y | x) = \frac{f_{X,Y}(x, y)}{f_X(x)}$.
- **Nivel 2 (Planteo):** Para fijar $X = 0,2$, reemplaza $x = 0,2$ en $f_{X,Y}$ y obtén $f_X(0,2)$ integrando respecto a $y$ en todo su soporte $(0, 1)$.
- **Nivel 3 (Paso algebraico):** Calcula $\int_0^1 (0,8 + y)\,d y = [0,8 y + \frac{y^2}{2}]_0^1$. Ese número será el denominador constante de la condicional.
- **Nivel 4 (Chequeo parcial):** Amplifica numerador y denominador por $10$ para eliminar decimales (`0,8 -> 8`, `1 -> 10`). Verifica que $\int_0^1 f_{Y|X=0,2}(y)\,d y = 1$. Compara en la pauta aislada.

---

## `P4` (`EYP1113-8-2` — Regresión lineal desde sumatorias)

- **Nivel 1 (Concepto / FE Handbook):** Fórmulas de mínimos cuadrados en `pp. 69–70`:
  $$S_{x x} = \sum x_i^2 - \frac{(\sum x_i)^2}{n}, \qquad S_{x y} = \sum x_i y_i - \frac{(\sum x_i)(\sum y_i)}{n}$$
- **Nivel 2 (Planteo):** Calcula primero $S_{x x}$ y $S_{x y}$ con $n = 5$. Luego $b = \frac{S_{x y}}{S_{x x}}$ y $a = \bar{y} - b \bar{x}$ (la recta siempre pasa por $(\bar{x}, \bar{y})$).
- **Nivel 3 (Paso algebraico):** Aquí $\bar{x} = 3.0 / 5 = 0,6$ y $\bar{y} = 354.8 / 5 = 70,96$. Nota que $S_{x x} = 1,9 - \frac{9}{5}$ es un decimal muy limpio (`0,1`).
- **Nivel 4 (Chequeo parcial):** Si $b \approx 51$, comprueba qué intercepto $a$ hace que $a + b(0,6) \approx 70,96$. Verifica signo y valor exacto en la pauta aislada.

---

## `P5` (Teorema de Bayes — Inspección por ultrasonido)

- **Nivel 1 (Concepto / FE Handbook):** Árbol de probabilidades + Ley de Probabilidad Total (`p. 64`) + Bayes (`p. 65`): $P(D | +) = \frac{P(+ | D)P(D)}{P(+)}$.
- **Nivel 2 (Planteo):** Descompón el denominador en dos ramas exclusivas: piezas falladas positivas ($P(+ | D)P(D)$) más piezas sanas positivas ($P(+ | D^c)P(D^c)$).
- **Nivel 3 (Paso algebraico):** Usa $P(D^c) = 1 - 0,04 = 0,96$. Calcula por separado el numerador (`0,95 * 0,04`) y el término de falso positivo (`0,10 * 0,96`).
- **Nivel 4 (Chequeo parcial):** Como la falla es rara ($4\%$) y hay muchos sanos ($96\%$) con $10\%$ de falsos positivos, los falsos positivos superan ampliamente a los verdaderos positivos, así que $P(D | +)$ debe resultar menor al $35\%$. Revisa el valor exacto en la pauta.

---

## `P6` (Intervalo de Confianza $t$ para $\mu$)

- **Nivel 1 (Concepto / FE Handbook):** Caso de varianza poblacional $\sigma^2$ desconocida (`p. 74`):
  $$\bar{x} \pm t_{\alpha/2,\, n-1} \frac{s}{\sqrt{n}}$$
- **Nivel 2 (Planteo):** Con $95\%$ de confianza, $\alpha = 0,05$, por lo que cada cola tiene área $\alpha/2 = 0,025$. Los grados de libertad son $\nu = n - 1 = 15$ (no $16$).
- **Nivel 3 (Paso algebraico):** En la tabla $t$ (`p. 77`), busca fila $\nu = 15$ y columna de cola superior $\alpha = 0,025$ (dos colas $\implies 95\%$ de confianza). El error estándar es $\frac{s}{\sqrt{n}} = \frac{2.00}{4} = 0,50\ \Omega$.
- **Nivel 4 (Chequeo parcial):** Verifica que $t_{0,025,\,15}$ sea ligeramente superior a $Z_{0,025} = 1,96$ (ronda entre $2,1$ y $2,2$). Contrasta el intervalo final con la pauta aislada.

---

## `P7` (`EYP1113-2-6` — Gamma / Erlang en Proceso Poisson)

- **Nivel 1 (Concepto / FE Handbook):** En un proceso de Poisson de tasa $\lambda$, el tiempo entre llegadas consecutivas es Exponencial con media $\beta = 1/\lambda$, y la suma de $k$ tiempos consecutivos independientes sigue una distribución **Gamma / Erlang** (`p. 84` / `PDF 60`).
- **Nivel 2 (Planteo):** Calcula primero el parámetro de escala $\beta = \frac{1}{\lambda}$ en horas a partir de $\lambda = 20\text{ autos/hora}$. Recuerda que en el FE Handbook la Gamma se parametriza por forma $\alpha$ y escala $\beta$ (no tasa $\lambda$).
- **Nivel 3 (Paso algebraico):** Evalúa cada afirmación usando $E[\text{Exp}(\beta)] = \beta$ y $E[\text{Gamma}(\alpha, \beta)] = \alpha \beta$. Compara $\alpha \beta$ con $10 \cdot \beta$.
- **Nivel 4 (Chequeo parcial):** Cuidado con mezclar la convención UC ($\nu = 20$) con la del Handbook ($\beta = 0,05$); el enunciado especifica explícitamente la convención del Handbook. Revisa cuántas afirmaciones son verdaderas en la pauta aislada.

---

## `P8` (Binomial Negativa — Ensayos Totales vs. Fracasos Previos)

- **Nivel 1 (Concepto / FE Handbook):** Detenerse al obtener el **$r$-ésimo éxito** corresponde a una **Binomial Negativa** (`p. 84` / `PDF 60`). No es Binomial porque $n$ no es fijo; lo fijo es $r = 3$ éxitos.
- **Nivel 2 (Planteo):** Si el 3er éxito ocurre en el ensayo $X = 5$, el **5to ensayo debe ser éxito**, y en los **4 ensayos previos** debe haber exactamente $r - 1 = 2$ éxitos y $y = 5 - 3 = 2$ fracasos.
- **Nivel 3 (Paso algebraico):** Arma el producto $\binom{5-1}{3-1} p^3 (1-p)^2$ con $p = 0,25$ y $1 - p = 0,75$. Para las medias, distingue $E[X]$ (ensayos totales, `Mean` del Handbook = $r/p$) de $E[Y] = E[X] - r = \frac{r(1-p)}{p}$ (fracasos previos).
- **Nivel 4 (Chequeo parcial):** Como $p = 1/4$, se espera $1$ éxito cada $4$ piezas, así que $E[X]$ debe ser mayor que $E[Y]$ exactamente en $r = 3$ unidades. Además el coeficiente $\binom{4}{2} = 6$ es menor que $\binom{5}{3} = 10$. Verifica en la pauta aislada.

---

## `P9` (`EYP1113-3-5` — Distribución Log-Normal)

- **Nivel 1 (Concepto / FE Handbook):** La **Log-Normal no está en `p. 84`**. Usa su definición directa: si $P \sim \text{Log-Normal}(\lambda, \zeta)$, entonces $\ln(P) \sim N(\lambda, \zeta^2)$ y debes usar la tabla `Unit Normal Distribution` (`p. 76` / `PDF 52`).
- **Nivel 2 (Planteo):** Transforma el evento aplicando $\ln$ a ambos lados de la desigualdad: $P(P < 18) = P(\ln(P) < \ln(18))$. Luego estandariza $Z = \frac{\ln(18) - \lambda}{\zeta}$.
- **Nivel 3 (Paso algebraico):** Calcula $\ln(18)$ en la Casio ($\approx 2,8904$), réstale $\lambda = 3$ y divide por $\zeta = 0,2$. Obtendrás un valor $z$ **negativo**.
- **Nivel 4 (Chequeo parcial):** Por simetría de la Normal estándar, $P(Z < -a) = R(a)$ (cola derecha en `p. 76`). Como $z$ cae casi a mitad de camino entre $-0,5$ y $-0,6$, interpola entre $R(0,5)$ y $R(0,6)$ y verifica en la pauta aislada.

---

## `P10` (`EYP1113-3-1` — Binomial Acumulada con Tabla `p. 81`)

- **Nivel 1 (Concepto / FE Handbook):** Es un conteo de $n = 20$ ensayos independientes con probabilidad constante: distribución **Binomial** (`pp. 80–81, 84`). La tabla `p. 81` (`PDF 57`) entrega acumuladas **hacia la izquierda** $P(Y \le y)$.
- **Nivel 2 (Planteo):** La tabla tiene $p = 0,1$ directamente disponible si defines $Y =$ **número de pacientes que faltan**. Traduce "asisten $18$ o más" a una desigualdad sobre $Y$.
- **Nivel 3 (Paso algebraico):** Si asisten $\ge 18$ de $20$, faltan a lo más $20 - 18 = 2$ pacientes ($Y \le 2$). En `p. 81`, ubica el bloque `n = 20`, columna `0.1`, y fila `x = 2`.
- **Nivel 4 (Chequeo parcial):** Verifica que el valor leído sea mayor que $0,50$ (ya que el promedio de inasistencias es $n p = 2$) y menor que $0,87$ (que corresponde a $x = 3$). Confirma la alternativa exacta en la pauta aislada.

---

## `P11` (`EYP1113-2-2` — Exponencial Trasladada)

- **Nivel 1 (Concepto / FE Handbook):** Propiedad de **traslación**: si $X = Y + c$ con $c$ constante, $E[X] = E[Y] + c$ pero $\text{Var}(X) = \text{Var}(Y)$. Revisa la Exponencial en `p. 84` (`PDF 60`).
- **Nivel 2 (Planteo):** Define $Y = X - 1$ (ahora $y > 0$). ¿Qué densidad y qué parámetro $\lambda$ (o $\beta = 1/\lambda$) tiene $Y$?
- **Nivel 3 (Paso algebraico):** $f_Y(y) = 2 e^{-2y}$ para $y > 0$, por lo que $\lambda = 2$ ($\beta = 1/2$). Calcula $\text{Var}(Y) = \beta^2 = 1/\lambda^2$.
- **Nivel 4 (Chequeo parcial):** No sumes el desplazamiento $c = 1$ (ni $1^2$) a la varianza: mover toda la curva a la derecha **no** cambia su dispersión. Verifica en la pauta aislada.
