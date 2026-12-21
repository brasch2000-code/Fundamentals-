# Pauta Aislada — Guía de Estudio Unidad 2: `FIS1514` Dinámica (`P1–P6`)

> **Aislamiento estricto:** Abrir únicamente tras completar el intento o agotar el corte de 15 min + Hints. Registra cualquier fallo en `courses\FUNDAMENTALS\workspace\04_error_log.md`. Todos los valores están verificados con $g = \text{9,8}\ \text{m/s}^2$.

## Soluciones Detalladas (`P1–P6`)

### `P1` (Proyectil desde altura $h_0 = 20\ \text{m}$)
- $v_{0x} = \text{20,0}\ \text{m/s}$, $v_{0y} = \text{15,0}\ \text{m/s}$.
- **(a)** $h_{\max} = 20 + \frac{15^2}{2(\text{9,8})} = \text{31,48}\ \text{m}$.
- **(b)** $\text{4,9} t^2 - 15 t - 20 = 0 \implies t = \text{4,065}\ \text{s}$; $R = \text{20,0}(\text{4,065}) = \text{81,31}\ \text{m}$.
- **(c)** $v_y = 15 - \text{9,8}(\text{4,065}) = -\text{24,84}\ \text{m/s} \implies v = \sqrt{\text{20,0}^2 + (-\text{24,84})^2} = \text{31,89}\ \text{m/s}$.

### `P2` (Newton y roce en plano inclinado) — **Sí desliza; $a = \text{1,05}\ \text{m/s}^2$**
- Normal: $N = 10(\text{9,8}) \cos 30^\circ = \text{84,87}\ \text{N}$.
- Componente peso paralela al plano: $W_\parallel = 10(\text{9,8}) \sin 30^\circ = \text{49,00}\ \text{N}$ (bajando).
- Fuerza neta sin roce: $F - W_\parallel = \text{85,00} - \text{49,00} = \text{36,00}\ \text{N}$ (subiendo).
- Roce estático máximo: $f_{s,\max} = \text{0,40}(\text{84,87}) = \text{33,95}\ \text{N}$. Como $\text{36,00} > \text{33,95}$, **sí desliza hacia arriba**.
- Roce cinético (opuesto al movimiento, bajando): $f_k = \text{0,30}(\text{84,87}) = \text{25,46}\ \text{N}$.
- Aceleración:
  $$a = \frac{\text{85,00} - \text{49,00} - \text{25,46}}{10} = \text{1,054} \approx \text{1,05}\ \text{m/s}^2 \text{ (hacia arriba)}$$

### `P3` (Trabajo-Energía con resorte y roce) — **(a) $\text{6,17}\ \text{m/s}$ · (b) $\text{8,16}\ \text{m}$**
- Energía elástica inicial: $V_{e,1} = \frac{1}{2}(500)(\text{0,40})^2 = \text{40,00}\ \text{J}$.
- Roce cinético: $f_k = \text{0,25}(\text{2,0})(\text{9,8}) = \text{4,90}\ \text{N}$.
- **(a) Al abandonar el resorte ($d = \text{0,40}\ \text{m}$):**
  $$T = \text{40,00} - \text{4,90}(\text{0,40}) = \text{38,04}\ \text{J} \implies v = \sqrt{\frac{2(\text{38,04})}{\text{2,0}}} = \text{6,168} \approx \text{6,17}\ \text{m/s}$$
- **(b) Distancia total hasta detenerse:**
  $$\text{40,00} - \text{4,90}\,d_{\text{tot}} = 0 \implies d_{\text{tot}} = \frac{\text{40,00}}{\text{4,90}} = \text{8,163} \approx \text{8,16}\ \text{m}$$

### `P4` (Choque frontal con $e = \text{0,50}$) — **(a) $v_1' = -\text{3,0}\ \text{m/s}$, $v_2' = +\text{1,5}\ \text{m/s}$ · (b) $\Delta T = \text{40,5}\ \text{J}$**
- Tomando $+$ hacia la derecha: $v_1 = +\text{6,0}\ \text{m/s}$, $v_2 = -\text{3,0}\ \text{m/s}$.
- Conservación de momento lineal:
  $$P_i = 2(\text{6,0}) + 4(-\text{3,0}) = 0 \implies 2 v_1' + 4 v_2' = 0 \implies v_1' = -2 v_2'$$
- Restitución:
  $$v_2' - v_1' = \text{0,50}\,[\text{6,0} - (-\text{3,0})] = \text{4,5}\ \text{m/s}$$
- Sustituyendo: $v_2' - (-2 v_2') = 3 v_2' = \text{4,5} \implies v_2' = +\text{1,50}\ \text{m/s}$ (derecha) y $v_1' = -\text{3,00}\ \text{m/s}$ (izquierda).
- Energía cinética perdida:
  $$T_i = \frac{1}{2}(2)(6^2) + \frac{1}{2}(4)(-3)^2 = 36 + 18 = \text{54,0}\ \text{J}$$
  $$T_f = \frac{1}{2}(2)(-3)^2 + \frac{1}{2}(4)(\text{1,5})^2 = 9 + \text{4,5} = \text{13,5}\ \text{J}$$
  $$\Delta T_{\text{perdida}} = \text{54,0} - \text{13,5} = \text{40,5}\ \text{J}$$

### `P5` (Rodadura sin deslizar) — **(a) Cilindro $\text{6,26}\ \text{m/s}$, Esfera $\text{6,48}\ \text{m/s}$ · (b) $a_{\text{cil}} = \text{3,27}\ \text{m/s}^2$**
- De $m g h = \frac{1}{2}(1 + c)\,m v_G^2 \implies v_G = \sqrt{\frac{2 g h}{1 + c}}$:
  - Cilindro macizo ($c = \text{0,5}$): $v_G = \sqrt{\frac{2(\text{9,8})(\text{3,0})}{\text{1,5}}} = \sqrt{\text{39,2}} = \text{6,261} \approx \text{6,26}\ \text{m/s}$.
  - Esfera maciza ($c = \text{0,4}$): $v_G = \sqrt{\frac{2(\text{9,8})(\text{3,0})}{\text{1,4}}} = \sqrt{\text{42,0}} = \text{6,481} \approx \text{6,48}\ \text{m/s}$.
- **(b) Aceleración del cilindro ($\theta = 30^\circ$):**
  $$a_G = \frac{g \sin 30^\circ}{1 + \text{0,5}} = \frac{\text{4,90}}{\text{1,5}} = \text{3,267} \approx \text{3,27}\ \text{m/s}^2$$

### `P6` (Coordenadas `n-t` y peralte) — **(a) $6000\ \text{N}$, $\mu_{s,\min} = \text{0,51}$ · (b) $\theta = \text{27,0}^\circ$**
- Aceleración normal: $a_n = \frac{v^2}{\rho} = \frac{20^2}{80} = \text{5,00}\ \text{m/s}^2$.
- **(a)** Fuerza de roce mínima: $f_s = m a_n = 1200(\text{5,00}) = 6000\ \text{N}$. Coeficiente mínimo: $\mu_{s,\min} = \frac{a_n}{g} = \frac{\text{5,00}}{\text{9,8}} = \text{0,510}$.
- **(b)** Peralte ideal sin roce: $\tan(\theta) = \frac{v^2}{\rho g} = \frac{\text{5,00}}{\text{9,8}} = \text{0,5102} \implies \theta = \arctan(\text{0,5102}) = \text{27,03}^\circ \approx \text{27,0}^\circ$.
