# Pauta — Banco Oficial de Ejercicios EYP1113

> **Documento aislado (`Soluciones\`):** Abrir **únicamente** después de completar `B1–B6` en papel con `FE_Handbook_10-1_Version_ECF.pdf` + `Casio FX-82`.

| Ítem | Fuente Oficial | Clave | Tema / Handbook |
| :---: | :--- | :---: | :--- |
| **`B1`** | `2026-2` Preg. 10 (`EYP1113-2-1`) | **b) `0,31`** | Probabilidad total (`p. 63`) |
| **`B2`** | `2026-1` Preg. 10 (`EYP1113-2-1`) | **a) `0,18`** | Partición + independencia (`p. 63`) |
| **`B3`** | `2026-1` Preg. 12 (`EYP1113-3-7`) | **c) `5,86%`** | Binomial negativa (`p. 84`) |
| **`B4`** | `2026-1` Preg. 13 (`EYP1113-4-1`) | **d) `50,0%`** | Densidad conjunta uniforme (`p. 65`) |
| **`B5`** | `2026-2` Preg. 14 (`EYP1113-6-10`) | **b) `[2973,30 ; 3002,90]`** | IC media con $\sigma$ conocida (`pp. 74, 76`) |
| **`B6`** | `2026-1` Preg. 15 (`EYP1113-7-2`) | **a) Al `10%` sí** | Bondad de ajuste $\chi^2$ (`p. 78`) |

---

### `B1` — Probabilidad Total (`p. 63`)
Sea $I$ el evento *"usa herramientas de IA"*, y sean $E_1$ (`<= 21`), $E_2$ (`22–40`) y $E_3$ (`>= 41`) los tres tramos que particionan la población:

$$P(I) = P(I \mid E_1) \cdot P(E_1) + P(I \mid E_2) \cdot P(E_2) + P(I \mid E_3) \cdot P(E_3)$$
$$P(I) = (\text{0,42})(\text{0,25}) + (\text{0,34})(\text{0,45}) + (\text{0,17})(\text{0,30}) = \text{0,105} + \text{0,153} + \text{0,051} = \text{0,309} \approx \text{0,31}$$

- **Respuesta:** **b)**.
- **Trampa ECF:** `0,69` es el complemento $P(I^c) = 1 - \text{0,309}$.

### `B2` — Independencia y Partición (`p. 63`)
Primero obtenemos la marginal de $A$ sumando los eventos disjuntos que lo componen:

$$P(A) = P(A \cap B) + P(A \cap B^c) = \text{0,20} + \text{0,25} = \text{0,45}$$

Como $C$ es independiente de $A$, entonces $C^c$ también es independiente de $A$, con $P(C^c) = 1 - P(C) = 1 - \text{0,60} = \text{0,40}$:

$$P(A \cap C^c) = P(A) \cdot P(C^c) = (\text{0,45})(\text{0,40}) = \text{0,18}$$

- **Respuesta:** **a)**.
- **Trampa ECF:** `0,27` corresponde a $P(A \cap C) = (\text{0,45})(\text{0,60})$.

### `B3` — Binomial Negativa / Ensayos Totales (`p. 84`)
Para que la décima encuesta exitosa ($r = 10$) ocurra **exactamente** en la llamada número $x = 20$, se requiere que:
1. En las primeras $x - 1 = 19$ llamadas hayan ocurrido exactamente $r - 1 = 9$ éxitos y $10$ fracasos; y
2. La llamada número $20$ sea un éxito ($p = \text{0,40}$).

$$P(X = 20) = \binom{20 - 1}{10 - 1} \cdot (\text{0,40})^{10} \cdot (\text{0,60})^{10} = \binom{19}{9} \cdot (\text{0,40})^{10} \cdot (\text{0,60})^{10}$$

Evaluando en `Casio FX-82`: $\binom{19}{9} = 92\,378$ y $(\text{0,24})^{10} = \text{6,3403} \times 10^{-7}$:

$$P(X = 20) = 92\,378 \times \text{6,3403} \times 10^{-7} \approx \text{0,05857} = \text{5,86\%}$$

- **Respuesta:** **c)**.
- **Trampa ECF:** Usar $\binom{20}{10}$ (Binomial común) entrega $\text{0,1171}$ ($2\times$ el valor real), porque permite que la décima encuesta haya ocurrido antes de la llamada $20$.

### `B4` — Probabilidad Conjunta Continua (`p. 65`)
Como $f_{X,Y}\,(x, y) = \text{0,25}$ es constante sobre el cuadrado $(0, 2) \times (0, 2)$ (área $4$, volumen total $4 \times \text{0,25} = 1$), la probabilidad equivale al área del rectángulo de interés multiplicada por la altura $\text{0,25}$:

$$P(X > \text{0,5},\, Y < 4/3) = \text{0,25} \cdot (2 - \text{0,5}) \cdot \left(\frac{4}{3} - 0\right) = \text{0,25} \cdot \text{1,5} \cdot \frac{4}{3} = \text{0,50} = \text{50,0\%}$$

- **Respuesta:** **d)**.
- **Trampa ECF:** Olvidar que el soporte superior de $X$ es $2$ (o no multiplicar por la densidad $\text{0,25}$).

### `B5` — Intervalo de Confianza Normal con $\sigma$ Conocida (`pp. 74, 76`)
Como $\sigma = 54\ \text{K}$ es **conocida**, corresponde el estadístico $Z$ (no $t$). Para $90\%$ de confianza, $\alpha = \text{0,10} \implies \alpha / 2 = \text{0,05}$, y en la tabla `Unit Normal Distribution` (`p. 76`) $z_{\text{0,05}} = \text{1,645}$:

$$\text{ME} = z_{\text{0,05}} \cdot \frac{\sigma}{\sqrt{n}} = \frac{\text{1,645} \cdot 54}{\sqrt{36}} = \frac{\text{1,645} \cdot 54}{6} = \text{1,645} \cdot 9 = \text{14,805}\ \text{K}$$
$$\text{IC}_{90\%} = [\text{2988,1} - \text{14,805} \; ; \; \text{2988,1} + \text{14,805}] = [\text{2973,30} \; ; \; \text{3002,90}]\ \text{K}$$

- **Respuesta:** **b)**.
- **Trampa ECF:** La alternativa a) usa $z_{\text{0,025}} = \text{1,96}$ (IC del $95\%$) y la c) usa $z = \text{1,282}$ (IC del $80\%$).

### `B6` — Prueba $\chi^2$ de Bondad de Ajuste (`p. 78`)
1. **Estadístico observado:** sumamos la última columna de la tabla:
   $$C = \text{0,20} + \text{2,24} + \text{1,56} + \text{0,53} = \text{4,53}$$
2. **Grados de libertad:** tenemos $K = 4$ categorías y $s = 1$ parámetro estimado ($\hat{\lambda}$), por lo que:
   $$\nu = K - s - 1 = 4 - 1 - 1 = 2$$
3. **Valores críticos en tabla $\chi^2$ (`p. 78`, fila $\nu = 2$):**
   - $\chi^2_{\text{0,10},\, 2} = \text{4,605}$
   - $\chi^2_{\text{0,05},\, 2} = \text{5,991}$
   - $\chi^2_{\text{0,01},\, 2} = \text{9,210}$
4. **Decisión:** Se rechaza $H_0$ (que los datos siguen Poisson) solo si $C > \chi^2_{\alpha,\, 2}$. Como $\text{4,53} < \text{4,605}$, **no se rechaza $H_0$ ni siquiera con $\alpha = 10\%$** (por lo tanto tampoco al $5\%$ ni al $1\%$).

- **Respuesta:** **a)**.
- **Trampa ECF:** Olvidar restar $s = 1$ (usar $\nu = 3$ por error) o invertir la dirección del criterio de rechazo.
