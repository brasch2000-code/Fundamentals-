# Pauta — Banco Oficial de Ejercicios FIS1514

> **Documento aislado (`Soluciones\`):** Abrir **únicamente** después de intentar cada tanda con `FE_Handbook_10-1_Version_ECF.pdf` (`pp. 107–129`) + `Casio FX-82`.

| Ítem | Fuente | Clave | Ítem | Fuente | Clave |
| :---: | :--- | :---: | :---: | :--- | :---: |
| `B1` | `2018-1 P29` | **a)** | `B11` | `2026-2 P18` | **d)** |
| `B2` | `2016-2 P29` | **d)** | `B12` | `2026-2 P21` | **a)** |
| `B3` | `2017-1 P30` | **c)** | `B13` | `2017-2 P30` | **c)** |
| `B4` | `2019-2 P12` | **b)** | `B14` | `2019-2 P13` | **b)** |
| `B5` | `2026-2 P16` | **c)** | `B15` | `2026-2 P20` | **a)** |
| `B6` | `2026-1 P20` | **d)** | `B16` | `2026-1 P18` | **a)** |
| `B7` | `2026-2 P19` | **d)** | `B17` | `2026-1 P19` | **c)** |
| `B8` | `2026-2 P17` | **d)** | `B18` | `2016-1 P23` | **b)** |
| `B9` | `2026-1 P17` | **c)** | `B19` | `2016-1 P24` | **d)** |
| `B10` | `2026-1 P16` | **c)** | `B20` | `2024-2 P16` | **a)** |

---

## Tanda A (`B1–B4`)

- **`B1` — a) $T_2 = T_1$ (`p. 127`):** El período libre es $T = 2 \pi \sqrt{m / k}$. La componente del peso $m g \sin(\theta)$ es una fuerza constante que únicamente desplaza el punto de equilibrio; no altera ni $m$ ni $k$.
- **`B2` — d) $g / \omega^2$ (`pp. 115, 120`):** En equilibrio vertical $T \cos(\theta) = M g$ y en dirección centrípeta $T \sin(\theta) = M \omega^2 R$. Dividiendo: $\tan(\theta) = \frac{\omega^2 R}{g}$. Por geometría del cono $\tan(\theta) = R / h$, de donde $h = g / \omega^2$.
- **`B3` — c) `7,7 m/s` (`p. 120`):** Trabajo $=$ área bajo la curva $F(x)$: triángulo $\frac{1}{2}(2)(W) = W$ más rectángulo $(2)(W) = 2 W$, total $U = 3 W$. Como $m = W / g$:
  $$3 W = \frac{1}{2} \left(\frac{W}{g}\right) v^2 \implies v = \sqrt{6 g} = \sqrt{6 \cdot \text{9,8}} \approx \text{7,67}\ \text{m/s}$$
- **`B4` — b) `4,0 m` (`p. 109`):** Descomponemos el trapecio en rectángulo ($F_1 = 9 q$, centroide a $\text{4,5}\ \text{m}$ desde la base) y triángulo con punta arriba ($F_2 = \text{4,5}\,q$, centroide a $H / 3 = \text{3,0}\ \text{m}$ desde la base):
  $$\bar{y}_{\text{base}} = \frac{9 q (\text{4,5}) + \text{4,5}\,q (3)}{\text{13,5}\,q} = \frac{\text{40,5} + \text{13,5}}{\text{13,5}} = \frac{54}{\text{13,5}} = \text{4,0}\ \text{m}$$
  *Trampa:* `5,0 m` está medido desde arriba, no desde la base.

---

## Tanda B (`B5–B9`)

- **`B5` — c) constante y distinta de cero:** Sin roce aéreo, la única fuerza es el peso $m g$ durante todo el trayecto, por lo tanto $\mathbf{a} = -g\,\mathbf{j}$ constante en $A$, entre $A$ y $B$, y en $B$.
- **`B6` — d) `25 m/s` (`p. 114`):** De la geometría $\tan(\theta) = 3 / x \implies x = 3 \cot(\theta)$. Derivando respecto al tiempo:
  $$|\dot{x}| = 3 \csc^2(\theta) |\dot{\theta}| = 3 (1 + \cot^2(\theta)) |\dot{\theta}| = 3 \left(1 + \frac{x^2}{9}\right) |\dot{\theta}| = \frac{x^2 + 9}{3} |\dot{\theta}|$$
  En $x = 4\ \text{m}$ y $|\dot{\theta}| = 3\ \text{rad/s}$: $|\dot{x}| = \frac{16 + 9}{3} \cdot 3 = 25\ \text{m/s}$.
- **`B7` — d) $(U + V) \cos(\theta)$:** La separación horizontal entre los collarines es $\Delta x = s \cos(\theta)$ y la vertical $h$ es constante ($s^2 = (\Delta x)^2 + h^2$). Como se alejan a tasa $\frac{d(\Delta x)}{d t} = U + V$, derivando $2 s \dot{s} = 2 \Delta x \frac{d(\Delta x)}{d t}$ se obtiene:
  $$\dot{s} = \frac{\Delta x}{s} (U + V) = (U + V) \cos(\theta)$$
- **`B8` — d) `0,4 mg` (`p. 120`):** Sobre $B$ en reposo, el roce ejercido por $A$ hacia la izquierda equilibra la tensión derecha: $f_{A B} = \text{0,2}\,m g$. Por acción y reacción, $B$ frena a $A$ hacia la derecha con $\text{0,2}\,m g$. Aplicando $\sum F_x = (3 m) a$ sobre $A$ hacia la izquierda:
  $$\text{1,6}\,m g - \text{0,2}\,m g - f_{\text{suelo}} = (3 m) \left(\frac{g}{3}\right) = m g \implies f_{\text{suelo}} = \text{0,4}\,m g$$
- **`B9` — c) `4,1 m/s` (`pp. 115, 120`):** En el despegue la normal se anula ($N = 0$). La componente radial del peso hacia el centro del cilindro provee la aceleración centrípeta:
  $$m g \sin(60^\circ) = m \frac{V^2}{R} \implies V = \sqrt{(\text{9,8})(2) \sin(60^\circ)} = \sqrt{\text{16,974}} \approx \text{4,12}\ \text{m/s}$$

---

## Tanda C (`B10–B14`)

- **`B10` — c) distinta de cero y hacia la izquierda:** En compresión máxima, $v = 0$ pero el resorte ejerce fuerza máxima hacia la izquierda ($F = -k x_{\max}$), luego $a = -k x_{\max} / m$ apunta hacia la izquierda.
- **`B11` — d) `-3,75 J` (`p. 120`):** Por Pitágoras, el largo del resorte en $A$ es $O A = \sqrt{\text{0,30}^2 + \text{0,40}^2} = \text{0,50}\ \text{m}$, luego su elongación inicial es $\Delta_A = \text{0,50} - \text{0,40} = \text{0,10}\ \text{m}$. En $B$, $O B = \text{0,40}\ \text{m} = L_0 \implies \Delta_B = 0$.
  $$V_{e,A} = \frac{1}{2} (1000) (\text{0,10})^2 = \text{5,00}\ \text{J}$$
  $$T_A + V_{e,A} + W_r = T_B + V_{e,B} \implies 0 + \text{5,00} + W_r = \text{1,25} + 0 \implies W_r = -\text{3,75}\ \text{J}$$
- **`B12` — a) $N_A < N_C < N_B$ (`p. 115`):** En $A$ (cima convexa), $m g - N_A = m V^2 / R \implies N_A = m g - m V^2 / R < m g$. En $C$ (recta horizontal), $N_C = m g$. En $B$ (valle cóncavo), $N_B - m g = m v_B^2 / R \implies N_B > m g$.
- **`B13` — c) `0,58 D` (`pp. 120–121`):** Cuando el resorte vuelve a su largo natural y la masa $m$ se despega de la pared, $v_1 = 0$ y la masa $2 m$ tiene toda la energía: $\frac{1}{2} (2 m) v_0^2 = \frac{1}{2} k D^2$. Desde ahí se conserva el momento lineal; en la compresión máxima ambos bloques comparten la velocidad del centro de masa $v_{\text{CM}} = \frac{2 m v_0}{3 m} = \frac{2}{3} v_0$:
  $$\frac{1}{2} k x_{\max}^2 = \frac{1}{2} (2 m) v_0^2 - \frac{1}{2} (3 m) \left(\frac{2}{3} v_0\right)^2 = m v_0^2 \left(1 - \frac{2}{3}\right) = \frac{1}{3} \left(\frac{1}{2} k D^2\right)$$
  Por lo tanto $x_{\max} = \frac{D}{\sqrt{3}} \approx \text{0,577}\,D \approx \text{0,58}\,D$.
- **`B14` — b) $(1 - \text{0,01} P)^k H$:** En cada rebote se conserva la fracción $(1 - P / 100) = (1 - \text{0,01} P)$ de la energía mecánica (y por tanto de la altura máxima $h = E / (m g)$). Tras $k$ rebotes sucesivos: $h_k = (1 - \text{0,01} P)^k H$.

---

## Tanda D (`B15–B20`)

- **`B15` — a) `2` (`p. 125`):** Resultantes sobre la placa: $\sum F_x = 4 Q - 2 Q = 2 Q$ y $\sum F_y = F + 2 F = 3 F$. Como $\mathbf{a}_G$ es paralela a la diagonal $(4 L, 3 L)$:
  $$\frac{\sum F_y}{\sum F_x} = \frac{3 F}{2 Q} = \frac{3 L}{4 L} = \frac{3}{4} \implies \frac{F}{Q} = \frac{1}{2} \implies \frac{Q}{F} = 2$$
- **`B16` — a) $60^\circ$ (`p. 124`):** Cuando $O A$ apunta verticalmente hacia abajo, el lado $O B$ (a $60^\circ$ antihorario desde $O A$) forma $60^\circ$ con la vertical hacia abajo, es decir, $30^\circ$ **bajo la horizontal**. Como la placa gira en torno a $O$, $\mathbf{v}_B$ es perpendicular a $O B$, por lo que forma $90^\circ - 30^\circ = 60^\circ$ con la horizontal.
- **`B17` — c) `-56 J` (`pp. 125, 129`):** Para la barra articulada en $O$, $I_O = \frac{1}{3} m L^2 = \frac{1}{3} (10) (4) = \frac{40}{3}\ \text{kg}\cdot\text{m}^2$. Cuando el extremo inferior tiene rapidez $5\ \text{m/s}$, $\omega = 5 / 2 = \text{2,5}\ \text{rad/s}$:
  $$T_2 = \frac{1}{2} I_O \omega^2 = \frac{1}{2} \left(\frac{40}{3}\right) (\text{2,5})^2 = \text{41,67}\ \text{J}$$
  El centro de masa desciende $L / 2 = 1\ \text{m}$, luego $W_g = m g (1) = 98\ \text{J}$. Por trabajo-energía: $W_r = T_2 - W_g = \text{41,67} - 98 = -\text{56,33}\ \text{J} \approx -56\ \text{J}$.
- **`B18` — b) $2 L / 3$ (`pp. 125, 129`):** Sin reacción horizontal en $O$, el impulso angular y lineal satisfacen $F \Delta t = m v_G = m (\alpha \Delta t)(L / 2)$ y $F h \Delta t = I_O \alpha \Delta t = \left(\frac{1}{3} m L^2\right) \alpha \Delta t$. Dividiendo ambas:
  $$h = \frac{\frac{1}{3} m L^2}{\frac{1}{2} m L} = \frac{2 L}{3}$$
- **`B19` — d) `22 J` (`pp. 109, 129`):** Por Steiner respecto al centro común:
  - Disco mayor: $I_M = \frac{1}{2} (16) (\text{1,0})^2 = \text{8,0}\ \text{kg}\cdot\text{m}^2$.
  - Cada disco pequeño: $I_m = \frac{1}{2} (4) (\text{0,50})^2 + 4 (\text{0,50})^2 = \text{0,50} + \text{1,00} = \text{1,50}\ \text{kg}\cdot\text{m}^2$.
  - Total: $I_{\text{tot}} = \text{8,0} + 2 (\text{1,50}) = \text{11,0}\ \text{kg}\cdot\text{m}^2$.
  - Trabajo para detenerlo: $|W| = T = \frac{1}{2} (11) (2)^2 = 22\ \text{J}$.
- **`B20` — a) $\frac{5}{7} \frac{g}{L}$ (`pp. 109, 125`):** La distancia desde la esquina $O$ al centro de masa es $d = \sqrt{(L/2)^2 + (L/2)^2} \implies d^2 = \text{0,50}\,L^2$. Por Steiner:
  $$I_O = I_{\text{CM}} + m d^2 = \text{0,20}\,m L^2 + \text{0,50}\,m L^2 = \text{0,70}\,m L^2$$
  El brazo horizontal del peso respecto a $O$ es $L / 2 = \text{0,50}\,L$, entonces $\tau_O = m g (\text{0,50}\,L)$:
  $$\alpha = \frac{\tau_O}{I_O} = \frac{\text{0,50}\,m g L}{\text{0,70}\,m L^2} = \frac{5}{7} \frac{g}{L}$$
