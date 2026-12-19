# Hints Graduados — Unidad 1: `EYP1113` (`P2–P6`)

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
