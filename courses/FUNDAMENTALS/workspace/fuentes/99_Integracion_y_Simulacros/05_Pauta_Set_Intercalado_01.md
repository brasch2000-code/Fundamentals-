# Pauta — Set Intercalado #1 (EYP1113 + FIS1514)

> **Documento aislado (`Soluciones\`):** Abrir solo en los últimos `20 min` de `FUND-S3.13` tras intentar `M1–M6` sin pistas.

| Ítem | Ramo / Subtema | Clave | Referencia Handbook |
| :---: | :--- | :---: | :---: |
| **`M1`** | `FIS1514` · Trabajo-energía con polea y roce | **b) `2,21 m/s`** | `p. 120` |
| **`M2`** | `EYP1113` · TCL para suma muestral | **b) `15,9%`** | `pp. 71, 76` |
| **`M3`** | `FIS1514` · Rodadura sin deslizar | **c) `0,92 m`** | `pp. 125, 129` |
| **`M4`** | `EYP1113` · Prob. total + exponencial | **b) `0,202`** | `pp. 63, 84` |
| **`M5`** | `FIS1514` · Impulso y momento lineal | **d) `5,25 kN`** | `p. 121` |
| **`M6`** | `EYP1113` · Cuantiles normal estándar | **d) `1,35 σ`** | `p. 76` |

---

### `M1` — Polea con Roce (`FIS1514`, `p. 120`)
Por trabajo-energía sobre el sistema completo ($m_A + m_B = 6\ \text{kg}$), el roce sobre $A$ es $f_k = \mu_k m_A g = (\text{0,25})(4)(\text{9,8}) = \text{9,8}\ \text{N}$:

$$m_B g h - f_k h = \frac{1}{2} (m_A + m_B) v^2$$
$$(19,6 - \text{9,8})(\text{1,5}) = 3 v^2 \implies \text{14,7} = 3 v^2 \implies v = \sqrt{\text{4,9}} \approx \text{2,21}\ \text{m/s}$$

- **Respuesta:** **b)**.

### `M2` — TCL para Suma de Variables (`EYP1113`, `pp. 71, 76`)
Sea $S = \sum_{i=1}^{36} X_i$. Por el Teorema Central del Límite, $E[S] = n \mu = 36 \cdot 48 = 1728\ \text{kg}$ y $\text{DS}(S) = \sigma \sqrt{n} = 6 \cdot 6 = 36\ \text{kg}$:

$$Z = \frac{1764 - 1728}{36} = \frac{36}{36} = \text{1,00}$$

En la tabla `Unit Normal Distribution` (`p. 76`), $R(\text{1,00}) = P(Z > \text{1,00}) = \text{0,1587} \approx \text{15,9\%}$.

- **Respuesta:** **b)**.

### `M3` — Aro Subiendo Rampa sin Deslizar (`FIS1514`, `pp. 125, 129`)
Para un aro delgado $c = 1$ ($I_G = m R^2$), toda la energía cinética es $T = \frac{1}{2} m v_G^2 + \frac{1}{2} I_G (v_G / R)^2 = m v_G^2$:

$$m v_G^2 = m g h_{\max} \implies h_{\max} = \frac{v_G^2}{g} = \frac{9}{\text{9,8}} \approx \text{0,92}\ \text{m}$$

- **Respuesta:** **c)**. *(Trampa: olvidar la rotación entrega `0,46 m`.)*

### `M4` — Mezcla Exponencial por Probabilidad Total (`EYP1113`, `pp. 63, 84`)
$$P(T > 30) = (\text{0,70}) e^{-30/20} + (\text{0,30}) e^{-30/16} = (\text{0,70})(\text{0,2231}) + (\text{0,30})(\text{0,1534}) = \text{0,2022}$$

- **Respuesta:** **b)**. *(Trampa: `0,798` es $P(T \le 30)$.)*

### `M5` — Impulso Lineal Vectorial (`FIS1514`, `p. 121`)
Definiendo el sentido positivo hacia la derecha, $v_1 = -30\ \text{m/s}$ y $v_2 = +40\ \text{m/s}$:

$$F_{\text{med}} = \frac{m (v_2 - v_1)}{\Delta t} = \frac{(\text{0,15})(40 - (-30))}{\text{0,0020}} = \frac{\text{10,5}}{\text{0,0020}} = 5250\ \text{N} = \text{5,25}\ \text{kN}$$

- **Respuesta:** **d)**. *(Trampa: restar magnitudes `40 - 30` entrega `0,75 kN`.)*

### `M6` — Rango Intercuartil Normal (`EYP1113`, `p. 76`)
Buscamos $z_{\text{0,25}}$ tal que $P(Z > z_{\text{0,25}}) = \text{0,25}$. En la tabla normal estándar (`p. 76`), $R(\text{0,6745}) = \text{0,25}$ ($\approx \text{0,674}$):

$$\text{IQR} = (\mu + \text{0,6745}\,\sigma) - (\mu - \text{0,6745}\,\sigma) = \text{1,349}\,\sigma \approx \text{1,35}\,\sigma$$

- **Respuesta:** **d)**.
