# Hints Graduados — Unidad 2: `FIS1514` Dinámica (`P2–P6`)

> **REGLA DE CORTE DURO (15 MINUTOS):** Intenta el problema en papel en silencio. Solo abre el **Nivel 1** tras 15 minutos reales de bloqueo (o si llevas >3 min sin saber arrancar). Avanza de a **un nivel** (`Nivel 1 -> 2 -> 3 -> 4`). La pauta completa está aislada en `Soluciones\03_Pauta_FIS1514.pdf`.

---

## `P2` (Newton y roce en plano inclinado)

- **Nivel 1 (Concepto / Handbook):** Roce seco en `p. 110` y Segunda Ley en `p. 119`. Primero verifica si se rompe el equilibrio estático comparando contra $f_{s,\max} = \mu_s N$.
- **Nivel 2 (Planteo):** En ejes paralelos/perpendiculares al plano ($30^\circ$): $N = m g \cos 30^\circ$ y la componente del peso bajando es $m g \sin 30^\circ$.
- **Nivel 3 (Paso clave):** Como $F = 85\ \text{N}$ supera a $m g \sin 30^\circ = 49\ \text{N}$, el bloque tiende a subir; luego el roce apunta **hacia abajo del plano**. Compara $36\ \text{N}$ con $f_{s,\max} = \text{0,40} N$.
- **Nivel 4 (Chequeo parcial):** $f_{s,\max} \approx \text{33,95}\ \text{N} < 36\ \text{N}$, así que **sí desliza** hacia arriba. Debes recalcular la fricción con $\mu_k = \text{0,30}$ ($\approx \text{25,46}\ \text{N}$) y dividir la fuerza neta por $m = 10\ \text{kg}$. Verifica en la pauta.

---

## `P3` (Trabajo-Energía con resorte y roce)

- **Nivel 1 (Concepto / Handbook):** Teorema Trabajo-Energía con fuerzas no conservativas (`p. 120`): $T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$.
- **Nivel 2 (Planteo):** Solo la energía elástica inicial $\frac{1}{2} k x_0^2$ impulsa el bloque; el único trabajo no conservativo es $-f_k d$, donde $f_k = \mu_k m g$.
- **Nivel 3 (Paso clave):** $V_{e,1} = \text{0,5}(500)(\text{0,40})^2 = 40\ \text{J}$ y $f_k = \text{0,25}(2)(\text{9,8}) = \text{4,90}\ \text{N}$. Para (a), $d = x_0 = \text{0,40}\ \text{m}$; para (b), $T_2 = 0$ y $V_{e,2} = 0$.
- **Nivel 4 (Chequeo parcial):** Al soltarse del resorte conserva cerca de $38\ \text{J}$ cinéticos ($v$ entre $\text{6,0}$ y $\text{6,3}\ \text{m/s}$), y la distancia total supera ligeramente los $8\ \text{m}$. Contrasta con la pauta.

---

## `P4` (Choque frontal con coeficiente de restitución)

- **Nivel 1 (Concepto / Handbook):** Conservación de cantidad de movimiento lineal (`p. 121`) + ecuación de restitución (`p. 122`): $e = \frac{v_2' - v_1'}{v_1 - v_2}$.
- **Nivel 2 (Planteo):** Define $+$ hacia la derecha. Entonces $v_1 = +\text{6,0}\ \text{m/s}$ y **$v_2 = -\text{3,0}\ \text{m/s}$**. La velocidad relativa de aproximación es $v_1 - v_2 = \text{9,0}\ \text{m/s}$.
- **Nivel 3 (Paso clave):** Calcula el momento inicial total $P_i = m_1 v_1 + m_2 v_2$ (resulta ser $0$, simplificando todo el sistema). De restitución: $v_2' - v_1' = \text{0,50}(\text{9,0}) = \text{4,5}\ \text{m/s}$.
- **Nivel 4 (Chequeo parcial):** Como $P_f = 0$, $v_1' = -2 v_2'$. Ambas esferas rebotan invirtiendo su sentido original, y se pierde el $75\%$ de la energía cinética inicial ($T_i = 54\ \text{J}$). Revisa en la pauta.

---

## `P5` (Rodadura sin deslizar)

- **Nivel 1 (Concepto / Handbook):** Energía mecánica de cuerpo rígido (`p. 125`) + momentos de inercia (`p. 129`). En rodadura pura $v_G = \omega R$ y el roce estático no realiza trabajo.
- **Nivel 2 (Planteo):** $m g h = \frac{1}{2} m v_G^2 + \frac{1}{2}(c\,m R^2)\left(\frac{v_G}{R}\right)^2 = \frac{1}{2}(1 + c)\,m v_G^2$. Nota que la masa $m$ y el radio $R$ se cancelan.
- **Nivel 3 (Paso clave):** Para el cilindro macizo $c = \frac{1}{2}$ ($1 + c = \text{1,5}$); para la esfera maciza $c = \frac{2}{5}$ ($1 + c = \text{1,4}$). Para (b), usa $v_G^2 = 2 a_G s$ con $h = s \sin(\theta)$, lo que da $a_G = \frac{g \sin(\theta)}{1+c}$.
- **Nivel 4 (Chequeo parcial):** Ambas rapideces están entre $\text{6,2}$ y $\text{6,5}\ \text{m/s}$ (la esfera un poco mayor), y la aceleración del cilindro es $\frac{2}{3}$ de la aceleración sin roce ($g \sin 30^\circ = \text{4,9}\ \text{m/s}^2$). Verifica en la pauta.

---

## `P6` (Coordenadas `n-t` y peralte)

- **Nivel 1 (Concepto / Handbook):** Componentes normal-tangencial (`p. 115`) y Newton en eje radial (`p. 119`). Como $v$ es constante, $a_t = 0$ y $a_n = v^2/\rho$.
- **Nivel 2 (Planteo):** En pista plana, la única fuerza horizontal hacia el centro de la curva es el roce estático: $f_s = m a_n \le \mu_s m g$.
- **Nivel 3 (Paso clave):** $a_n = 20^2 / 80 = \text{5,0}\ \text{m/s}^2$. Para el peralte ideal sin roce: $N \cos(\theta) = m g$ y $N \sin(\theta) = m v^2/\rho$.
- **Nivel 4 (Chequeo parcial):** Divide ambas ecuaciones del peralte para obtener $\tan(\theta) = \frac{v^2}{\rho g} = \mu_{s,\min}$ (muy cerca de $\text{0,51}$). El ángulo queda alrededor de $27^\circ$. Contrasta en la pauta.
