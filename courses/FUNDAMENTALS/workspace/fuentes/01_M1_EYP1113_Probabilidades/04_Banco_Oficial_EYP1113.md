# Banco Oficial de Ejercicios — Unidad 1 (M1): EYP1113 Probabilidades y Estadística

**Bloque asignado:** `FUND-S3.2` (Mar 29 dic · `11:00–12:30`, resolver `B1–B6` después de cerrar `P9–P11` en `01_Guia_Estudio_EYP1113.pdf`).  
**Material permitido:** **únicamente** `00_General\FE_Handbook_10-1_Version_ECF.pdf` (`pp. 63–84`) + calculadora `Casio FX-82TL/FX-82MS`.  
**Pauta aislada:** `Soluciones\04_Pauta_Banco_Oficial_EYP1113.pdf` (dentro de esta misma carpeta).  
**Cobertura:** `6` problemas oficiales recientes (`2026-1` y `2026-2`) **sin duplicados** respecto a `P1–P11` ni a `EVAL-01`.

> **Regla de ejecución:** Resuelve cada ítem en papel cronometrando `4–5 min/pregunta`. Marca `*` si adivinaste o `H` si ubicaste la fórmula en el Handbook. Registra cualquier fallo real en `workspace\04_error_log.md`.

---

<!-- keep-start -->
### `B1` (`EYP1113-2-1` — Guía Oficial `2026-2`, Preg. 10)
En una localidad, según un estudio, un $42\%$ de sus habitantes de hasta $21$ años utiliza herramientas de inteligencia artificial en su vida cotidiana. Entre los habitantes de $22$ a $40$ años, esa proporción es del $34\%$, y en el grupo de $41$ años o más es del $17\%$.

A su vez, la población total de la localidad se distribuye por edad en: $25\%$ hasta $21$ años, $45\%$ entre $22$ y $40$ años, y $30\%$ de $41$ años o más. Si se elige una persona al azar de esta localidad, ¿cuál es el valor **MÁS CERCANO** a la probabilidad de que utilice herramientas de inteligencia artificial?

- a) `0,17`
- b) `0,31`
- c) `0,69`
- d) `0,93`
<!-- keep-end -->

<!-- keep-start -->
### `B2` (`EYP1113-2-1` — Guía Oficial `2026-1`, Preg. 10)
Considere tres eventos $A$, $B$ y $C$ de un mismo espacio muestral. Se sabe que el evento $C$ es **independiente** de $A$ y de $B$. Además, se conocen las siguientes probabilidades:

$$P(A \cap B) = \text{0,20}, \qquad P(A \cap B^c) = \text{0,25}, \qquad P(A^c \cap B) = \text{0,15}$$
$$P(A^c \cap B^c) = \text{0,40}, \qquad P(C) = \text{0,60}$$

¿Cuál de las siguientes alternativas corresponde a $P(A \cap C^c)$?

- a) `0,18`
- b) `0,27`
- c) `0,33`
- d) `0,40`
<!-- keep-end -->

<!-- keep-start -->
### `B3` (`EYP1113-3-7` — Guía Oficial `2026-1`, Preg. 12)
En un centro de llamados, una telefonista llama a distintos residentes de una localidad para completar una encuesta. Su meta del día es lograr exactamente $10$ encuestas exitosas. La probabilidad de que un residente cualquiera responda y complete la encuesta es del $40\%$, de forma independiente entre llamados.

¿Cuál es el valor **MÁS CERCANO** a la probabilidad de que la telefonista haya tenido que llamar **exactamente a $20$ residentes** para lograr su décima encuesta completa?

- a) `0,13%`
- b) `3,84%`
- c) `5,86%`
- d) `24,5%`
<!-- keep-end -->

<!-- keep-start -->
### `B4` (`EYP1113-4-1` — Guía Oficial `2026-1`, Preg. 13)
Considere dos variables aleatorias continuas $X$ e $Y$ con función de densidad conjunta constante:

$$f_{X,Y}\,(x, y) = \text{0,25}, \qquad 0 < x < 2, \quad 0 < y < 2$$

(y $f_{X,Y}\,(x, y) = 0$ fuera de esa región). ¿Cuál de las siguientes alternativas corresponde al valor **MÁS CERCANO** a la probabilidad conjunta $P(X > \text{0,5},\, Y < 4/3)$?

- a) `8,33%`
- b) `16,67%`
- c) `25,0%`
- d) `50,0%`
<!-- keep-end -->

<!-- keep-start -->
### `B5` (`EYP1113-6-10` — Guía Oficial `2026-2`, Preg. 14)
Un fabricante de bombillas LED estudia la luminosidad (en Kelvin, $\text{K}$) de un modelo tras un mes de uso. Se dejaron encendidas $n = 36$ bombillas durante un mes y se obtuvo una luminosidad promedio muestral de $\overline{L} = \text{2988,1}\ \text{K}$.

Se sabe que la luminosidad poblacional sigue una distribución normal con media $\mu$ desconocida y desviación estándar poblacional **conocida** $\sigma = 54\ \text{K}$. Usando la tabla normal del FE Handbook (`p. 76`), ¿cuál intervalo es el **MÁS CERCANO** al intervalo de confianza del $90\%$ para $\mu$?

- a) `[2970,46 ; 3005,74]`
- b) `[2973,30 ; 3002,90]`
- c) `[2976,57 ; 2999,63]`
- d) `[2979,10 ; 2997,10]`
<!-- keep-end -->

<!-- keep-start -->
### `B6` (`EYP1113-7-2` — Guía Oficial `2026-1`, Preg. 15)
La administración de un edificio estudia el número de encomiendas recibidas por hora durante $40$ horas laborales. Para evaluar si es razonable modelar la llegada con una distribución Poisson($\lambda$), se estimó la tasa media desde los mismos datos ($\hat{\lambda} = \text{5,15}$, por lo tanto $s = 1$ parámetro estimado) y se resumieron $K = 4$ categorías:

| Encomiendas por hora | Frec. Observada ($O_i$) | Frec. Esperada ($E_i$) | $(O_i - E_i)^2 / E_i$ |
| :--- | :---: | :---: | :---: |
| Entre `0` y `2` | `6` | `5,00` | `0,20` |
| Entre `3` y `5` | `13` | `19,64` | `2,24` |
| Entre `6` y `7` | `14` | `10,04` | `1,56` |
| Más de `7` | `7` | `5,32` | `0,53` |

El estadístico de bondad de ajuste es $C = \sum_{i=1}^{K} \frac{(O_i - E_i)^2}{E_i} \sim \chi^{2}\,(\nu)$ con $\nu = K - s - 1$ grados de libertad. Usando la tabla $\chi^2$ del FE Handbook (`p. 78`), ¿qué conclusión corresponde?

- a) Con un `10%` de significancia sí se puede asumir Poisson.
- b) Con un `5%` de significancia sí, pero con un `10%` de significancia no.
- c) Con un `1%` de significancia sí, pero con un `5%` de significancia no.
- d) Con un `1%` de significancia no se puede asumir Poisson.
<!-- keep-end -->
