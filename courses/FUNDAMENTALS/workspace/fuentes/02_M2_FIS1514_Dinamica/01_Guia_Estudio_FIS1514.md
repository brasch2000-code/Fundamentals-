# Guía de Estudio — Unidad 2 (M2): `FIS1514` Dinámica (12 preg. ECF)

**Bloques asignados:** `FUND-S2.7` a `FUND-S2.16` (`16,0 h`, Zona Roja #1 del Diagnóstico Inicial).  
**Material obligatorio:** `00_General\FE_Handbook_10-1_Version_ECF.pdf` (`pp. 107–129`) + calculadora `Casio FX-82TL/FX-82MS`. **Prohibido** buscar fórmulas en internet.

---

## Sección 1 — Pre-Test Conceptual (10 min, Libro Cerrado)

Responde por escrito **antes** de leer el repaso teórico o abrir el FE Handbook. Es calentamiento diagnóstico, no nota: **las respuestas razonadas están en la Sección 3** al terminar la teoría.

1. En un lanzamiento vertical hacia arriba (sin roce), cuando el objeto está en su altura máxima ($v_y = 0$), ¿cuánto vale su aceleración y hacia dónde apunta?
2. Un bloque reposa en el suelo horizontal con $\mu_s = \text{0,45}$ y $\mu_k = \text{0,30}$ ($m = 20\ \text{kg}$, $g = \text{9,8}\ \text{m/s}^2$). Si lo empujas horizontalmente con $F = 70\ \text{N}$, ¿cuál es la magnitud de la fuerza de roce que actúa sobre el bloque?
3. Si una partícula describe una trayectoria curva de radio de curvatura $\rho$ con rapidez $v$ **decreciente**, ¿qué signos/direcciones tienen las componentes tangencial ($a_t$) y normal ($a_n$) de su aceleración?
4. En un choque frontal con coeficiente de restitución $e = \text{0,5}$ entre dos cuerpos aislados, ¿qué magnitud se conserva siempre y qué ocurre con la energía cinética total?
5. Un cilindro macizo ($I_G = \frac{1}{2} m R^2$) y una esfera maciza ($I_G = \frac{2}{5} m R^2$) ruedan sin deslizar desde el reposo por el mismo plano inclinado. ¿Cuál llega primero abajo y por qué?

**Espacio breve para tus notas de respuesta (1–5):**
- 1) `____________________________________________________________________________`
- 2) `____________________________________________________________________________`
- 3) `____________________________________________________________________________`
- 4) `____________________________________________________________________________`
- 5) `____________________________________________________________________________`

<!-- pagebreak -->

## Sección 2 — Repaso Teórico Estructurado (`FE Handbook pp. 107–129`)

> **Cómo usar esta sección:** Abre `FE_Handbook_10-1_Version_ECF.pdf` en paralelo en cada página indicada. Domina **qué significa cada variable**, **las condiciones de borde** y **dónde hallar cada ecuación en menos de 10 segundos**.

### 2.1 Cinemática 1D, Aceleración Constante y Proyectiles (`pp. 114, 117–118`)

- **Relaciones diferenciales generales (válidas SIEMPRE):**
  $$v = \frac{d s}{d t}, \qquad a = \frac{d v}{d t} = v \frac{d v}{d s}$$
  *Distinción crítica:* **desplazamiento** $\Delta x = \int_{t_1}^{t_2} v(t)\,d t$ vs. **distancia total recorrida** $d = \int_{t_1}^{t_2} |v(t)|\,d t$ (debes partir el intervalo en cada instante donde $v(t) = 0$).
- **Aceleración constante ($a = a_0$):** solo usar cuando $a$ NO depende de $t$, $s$ ni $v$:
  $$v = v_0 + a_0 t, \qquad s = s_0 + v_0 t + \frac{1}{2} a_0 t^2, \qquad v^2 = v_0^2 + 2 a_0 (s - s_0)$$
- **Proyectiles (`p. 118`, sin roce):** movimiento independiente en $x$ ($a_x = 0$) e $y$ ($a_y = -g$):
  $$x(t) = x_0 + v_{0x} t, \qquad y(t) = y_0 + v_{0y} t - \frac{1}{2} g t^2$$
  $$v_x(t) = v_{0x}, \qquad v_y(t) = v_{0y} - g t$$
  *Trampa ECF:* la fórmula $R = \frac{v_0^2 \sin(2 \theta)}{g}$ solo sirve si el lanzamiento y el aterrizaje están a la **misma altura** ($y = y_0$). Si sale desde un acantilado $h_0 > 0$, resuelve $y(t) = 0$ cuadrática para $t$ y luego $R = v_{0x} t$.

### 2.2 Coordenadas Normal-Tangencial (`n-t`) y Polares (`r-theta`) (`pp. 115–116`)

- **Normal-tangencial (`n-t`, trayectoria curva plana):**
  $$\mathbf{a} = a_t\,\mathbf{e}_t + a_n\,\mathbf{e}_n, \qquad a_t = \dot{v}, \qquad a_n = \frac{v^2}{\rho}$$
  - $a_t$: cambia la **rapidez** (módulo de $\mathbf{v}$). Positiva si acelera, negativa si frena.
  - $a_n$: cambia la **dirección** de $\mathbf{v}$; **siempre** apunta hacia el centro de curvatura ($\ge 0$).
  - Magnitud total: $|\mathbf{a}| = \sqrt{a_t^2 + a_n^2}$.
- **Polares (`r-theta`, `p. 115`):**
  $$\mathbf{v} = \dot{r}\,\mathbf{e}_r + r \dot{\theta}\,\mathbf{e}_\theta$$
  $$\mathbf{a} = (\ddot{r} - r \dot{\theta}^2)\,\mathbf{e}_r + (r \ddot{\theta} + 2 \dot{r} \dot{\theta})\,\mathbf{e}_\theta$$
  - Caso circular puro ($r = R = \text{cte} \implies \dot{r} = \ddot{r} = 0$, `p. 116`): $a_r = -R \omega^2$ (hacia adentro) y $a_\theta = R \alpha$ (tangencial).

### 2.3 Movimiento Relativo y Ligaduras de Poleas (`p. 118`)

- **Velocidad y aceleración relativa (traslación de marcos):**
  $$\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A}, \qquad \mathbf{a}_B = \mathbf{a}_A + \mathbf{a}_{B/A}$$
  *Chequeo de índices:* "velocidad de $B$ vista desde $A$" se escribe $\mathbf{v}_{B/A} = \mathbf{v}_B - \mathbf{v}_A$ (el subíndice $A$ se cancela en el producto conceptual: $B = A + B/A$).
- **Ligaduras de cuerda inextensible:**
  1. Fija un origen fijo (ej. techo o pared).
  2. Escribe la longitud total $L = c_1 s_A + c_2 s_B + \text{cte}$ contando **cuántos tramos verticales** tiran de cada bloque.
  3. Deriva respecto al tiempo: $c_1 v_A + c_2 v_B = 0$ y $c_1 a_A + c_2 a_B = 0$.
  *Micro-ejemplo:* si una polea móvil sostiene a $B$ con 2 tramos verticales y la cuerda libre se jala hacia abajo ($v_A = +2\ \text{m/s}$), entonces $v_A + 2 v_B = 0 \implies v_B = -1\ \text{m/s}$ ($1\ \text{m/s}$ hacia arriba).

### 2.4 Leyes de Newton y Roce Estático vs. Cinético (`pp. 107, 110, 119`)

- **Segunda Ley (`p. 119`):** $\sum \mathbf{F} = m \mathbf{a}$ (en componentes $x$-$y$ o $n$-$t$). Hacer **siempre** el Diagrama de Cuerpo Libre (DCL) aislado por cuerpo antes de escribir ecuaciones.
- **Roce seco (`p. 110`) — la trampa #1 de Dinámica:**
  - **Estático (sin deslizamiento relativo):** $0 \le f_s \le \mu_s N$. **NO** es igual a $\mu_s N$ salvo en *movimiento inminente*. En reposo, $f_s$ toma exactamente el valor necesario para equilibrar las demás fuerzas paralelas al plano.
  - **Cinético (deslizamiento relativo):** $f_k = \mu_k N$, **opuesto a la velocidad relativa** de la superficie del bloque respecto a la otra superficie.
  - *Procedimiento anti-error:* (1) calcular $N$ desde $\sum F_y = 0$ (eje perpendicular al plano); (2) suponer reposo y despejar $f_{s,\text{req}}$; (3) comparar $|f_{s,\text{req}}|$ vs. $\mu_s N$. Si es menor o igual, NO desliza ($a = 0$, $f_s = f_{s,\text{req}}$); si es mayor, SÍ desliza y se recalcula $a$ con $f_k = \mu_k N$.
- **Sistema de bloques / Máquina de Atwood:** para dos masas unidas por cuerda ideal sin roce ($m_2 > m_1$):
  $$a = \frac{m_2 - m_1}{m_1 + m_2}\,g, \qquad T = \frac{2 m_1 m_2}{m_1 + m_2}\,g$$

### 2.5 Trabajo, Energía, Resortes y Potencia (`pp. 119–120`)

- **Teorema Trabajo-Energía (`p. 120`):**
  $$T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$$
  - Energía cinética: $T = \frac{1}{2} m v^2$ (traslación) + $\frac{1}{2} I_G \omega^2$ (rotación).
  - Potencial gravitatoria: $V_g = m g y$.
  - Potencial elástica (resorte lineal de constante $k$): $V_e = \frac{1}{2} k (\Delta x)^2$, siempre positiva (da igual si comprime o estira).
  - Trabajo de roce cinético: $U_{f_k} = -f_k\,d < 0$ (donde $d$ es la **longitud total recorrida** por la superficie en contacto, siempre positiva).
- **Potencia instantánea y eficiencia (`p. 120`):**
  $$P = \mathbf{F} \cdot \mathbf{v} = F v \cos(\phi), \qquad \eta = \frac{P_{\text{salida}}}{P_{\text{entrada}}}$$
  *Unidades:* $1\ \text{W} = 1\ \text{J/s} = 1\ \text{N}\cdot\text{m/s}$. Si un motor sube una masa a rapidez constante ($a = 0$), $F = m g$ y $P = m g v$.

### 2.6 Impulso, Cantidad de Movimiento y Choques (`pp. 121–122`)

- **Impulso y momento lineal (`p. 121`):**
  $$m \mathbf{v}_1 + \int_{t_1}^{t_2} \mathbf{F}\,d t = m \mathbf{v}_2$$
  Si no hay fuerzas externas impulsivas en un eje, se conserva el momento lineal: $m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2'$.
- **Coeficiente de restitución (`p. 122`, impacto frontal directo):**
  $$e = \frac{v_2' - v_1'}{v_1 - v_2}, \qquad 0 \le e \le 1$$
  - **$e = 1$:** perfectamente elástico (conserva **momento y energía cinética**).
  - **$0 < e < 1$:** inelástico (conserva momento, **pierde** energía cinética).
  - **$e = 0$:** perfectamente plástico/inelástico (quedan pegados: $v_1' = v_2' = v_f$).
  *Cuidado con signos:* fija un sentido positivo único (ej. derecha $+$) antes de sustituir $v_1, v_2$. Un cuerpo que va a la izquierda lleva signo **negativo**.

### 2.7 Cuerpo Rígido Plano: Inercia, Torque y Rodadura (`pp. 109, 123–129`)

- **Momento de inercia de masa y Teorema de Steiner / Ejes Paralelos (`pp. 109, 129`):**
  $$I_O = I_G + m d^2$$
  donde $I_G$ es respecto al eje que pasa por el **centro de masa** $G$ y $d$ es la distancia perpendicular entre ejes paralelos.
  - **Tabla rápida (`p. 129`):**
    - Barra delgada de largo $L$: $I_G = \frac{1}{12} m L^2$ (respecto a un extremo: $\frac{1}{3} m L^2$).
    - Cilindro/disco macizo de radio $R$: $I_G = \frac{1}{2} m R^2$.
    - Aro/cilindro hueco delgado de radio $R$: $I_G = m R^2$.
    - Esfera maciza de radio $R$: $I_G = \frac{2}{5} m R^2$.
- **Ecuaciones de movimiento en plano (`p. 124`):**
  $$\sum F_x = m a_{G x}, \qquad \sum F_y = m a_{G y}, \qquad \sum M_G = I_G \alpha$$
  (o respecto a un pivote fijo $O$: $\sum M_O = I_O \alpha$).
- **Rodadura sin deslizar (`p. 123`):** el punto de contacto instantáneo con el suelo tiene velocidad nula:
  $$v_G = \omega R, \qquad a_G = \alpha R$$
  - Energía cinética total de un cuerpo de $I_G = c\,m R^2$ rodando sin deslizar:
    $$T = \frac{1}{2} m v_G^2 + \frac{1}{2} I_G \omega^2 = \frac{1}{2}(1 + c)\,m v_G^2$$
  - Aceleración bajando un plano inclinado de ángulo $\theta$ sin deslizar:
    $$a_G = \frac{g \sin(\theta)}{1 + c}, \qquad v_G = \sqrt{\frac{2 g h}{1 + c}}$$
    *Intuición:* mientras **menor** sea $c = I_G/(m R^2)$, menos energía "se desvía" a girar y más rápido baja el objeto (esfera $c=\text{0,4}$ le gana a cilindro $c=\text{0,5}$, y este al aro $c=\text{1,0}$).
  - **Trampa clásica:** en rodadura sin deslizar, el roce estático $f_s$ **NO realiza trabajo** (el punto de contacto no se desplaza).

<!-- pagebreak -->

## Sección 3 — Clave Rápida del Pre-Test (Página 1)

1. **Aceleración $= g = \text{9,8}\ \text{m/s}^2$ dirigida verticalmente hacia abajo.** Aunque $v_y = 0$ en el punto más alto, la gravedad sigue actuando (si $a$ fuera 0, la pelota quedaría flotando).
2. **`70 N` (no se mueve).** El roce estático máximo es $f_{s,\max} = \mu_s N = \text{0,45}(20)(\text{9,8}) = \text{88,2}\ \text{N}$. Como la fuerza aplicada ($70\ \text{N}$) es menor que $\text{88,2}\ \text{N}$, el bloque permanece en reposo y $f_s = F = 70\ \text{N}$.
3. **$a_t < 0$ (opuesta a la velocidad, frenando) y $a_n = v^2/\rho > 0$ (apuntando hacia el centro de curvatura).**
4. **Se conserva siempre la cantidad de movimiento lineal** (en ausencia de impulsos externos). Como $e < 1$, la energía cinética total **disminuye** (se disipa como calor/sonido/deformación).
5. **La esfera maciza ($c = \text{0,4}$).** Al tener menor factor de inercia relativo que el cilindro ($c = \text{0,5}$), una mayor fracción de $m g h$ se transforma en traslación ($\frac{1}{2} m v_G^2$) en lugar de rotación ($\frac{1}{2} I_G \omega^2$), dando $v_G = \sqrt{2 g h/(1+c)}$ mayor.

---

## Sección 4 — Tabla de Gatillos (Reconocimiento en 10 Segundos)

| Si el enunciado dice... | Aplicar método / ecuación (`Handbook`) | Trampa a evitar |
| :--- | :--- | :--- |
| *"Se pide **distancia total** con $v(t)$ que cambia de signo"* | Hallar raíces $v(t)=0$ y sumar $|\Delta x|$ por tramo (`p. 114`). | Integrar $v(t)$ directo solo da el **desplazamiento**. |
| *"Proyectil lanzado desde altura $h_0 > 0$"* | $y(t) = h_0 + v_{0y} t - \frac{1}{2}gt^2 = 0$, luego $R = v_{0x} t$ (`p. 118`). | Usar $R = v_0^2 \sin(2 \theta)/g$ (solo vale si $\Delta y = 0$). |
| *"Bloque sobre suelo rugoso con $\mu_s$ y $\mu_k$"* | Primero chequear $|f_{s,\text{req}}| \le \mu_s N$ (`p. 110`). | Usar $f_k = \mu_k N$ sin comprobar si realmente desliza. |
| *"Curva con rapidez constante o variando"* | Ejes `n-t`: $a_n = v^2/\rho$, $a_t = \dot{v}$, $|\mathbf{a}| = \sqrt{a_t^2+a_n^2}$ (`p. 115`). | Olvidar que a rapidez constante igual existe $a_n \neq 0$. |
| *"Resorte + alturas + roce"* | $T_1 + V_1 - f_k d = T_2 + V_2$ (`p. 120`). | Usar Newton cuando no piden tiempo ni aceleración. |
| *"Choque frontal con $e$ o quedan pegados"* | Conservación de $P$ + $e = (v_2'-v_1')/(v_1-v_2)$ (`pp. 121–122`). | Omitir el signo negativo en velocidades opuestas. |
| *"Rueda sin deslizar"* / *"momento respecto a extremo"* | $v_G = \omega R$, $T = \frac{1}{2}(1+c)m v_G^2$, $I_O = I_G + m d^2$ (`pp. 109, 129`). | Sumar trabajo de roce estático en rodadura pura (es $0$). |

---

## Sección 5 — Práctica Graduada (`1A -> 1B -> 2–3`)

*Usa $g = \text{9,8}\ \text{m/s}^2$, `FE_Handbook_10-1_Version_ECF.pdf` y `Casio FX-82`. Pistas en `02_Hints_Graduados_FIS1514.pdf` (corte duro 15 min) y pauta completa en `Soluciones\03_Pauta_FIS1514.pdf`.*

### `P1` — Nivel `1A` (Resuelto con Hipótesis) · Proyectil desde altura
Un proyectil se lanza desde un techo de altura $h_0 = 20\ \text{m}$ con rapidez $v_0 = 25\ \text{m/s}$ y ángulo $\theta = \text{36,87}^\circ$ ($\cos(\theta) = \text{0,80}$, $\sin(\theta) = \text{0,60}$). Despreciando el aire ($g = \text{9,8}\ \text{m/s}^2$), hallar: **(a)** altura máxima sobre el suelo, **(b)** tiempo de vuelo y alcance $R$, y **(c)** rapidez al impactar el suelo.

- *Hipótesis:* sin roce aéreo $\implies a_x = 0$, $a_y = -g$.
- *Componentes iniciales:* $v_{0x} = 25(\text{0,80}) = \text{20,0}\ \text{m/s}$, $v_{0y} = 25(\text{0,60}) = \text{15,0}\ \text{m/s}$.
- *(a) Altura máxima:* $v_y = 0 \implies h_{\max} = h_0 + \frac{v_{0y}^2}{2g} = 20 + \frac{225}{\text{19,6}} = \text{31,48}\ \text{m}$.
- *(b) Tiempo y alcance:* $0 = 20 + 15 t - \text{4,9} t^2 \implies t = \frac{15 + \sqrt{225 + 392}}{\text{9,8}} = \text{4,065}\ \text{s}$. Luego $R = \text{20,0}(\text{4,065}) = \text{81,31}\ \text{m}$.
- *(c) Rapidez final:* $v_y = \text{15,0} - \text{9,8}(\text{4,065}) = -\text{24,84}\ \text{m/s}$; $v = \sqrt{\text{20,0}^2 + (-\text{24,84})^2} = \text{31,89}\ \text{m/s}$. *(Chequeo rápido por energía: $\sqrt{25^2 + 2(\text{9,8})(20)} = \sqrt{1017} = \text{31,89}\ \text{m/s}$.)*

### `P2` — Nivel `1B` (Desvanecido) · Newton y roce en plano inclinado
Un bloque de $m = 10\ \text{kg}$ descansa en un plano inclinado $\theta = 30^\circ$ ($\mu_s = \text{0,40}$, $\mu_k = \text{0,30}$). Se aplica una fuerza $F = 85\ \text{N}$ paralela al plano hacia arriba. Determina si el bloque desliza y calcula su aceleración $a$.

- *Completa:* Normal $N = m g \cos 30^\circ$ = `_______ N` · Componente del peso $m g \sin 30^\circ$ = `_______ N`.
- *Completa:* Fuerza neta intentando mover hacia arriba: $F - m g \sin 30^\circ$ = `_______ N`.
- *Completa:* Compara contra $f_{s,\max} = \mu_s N$ = `_______ N`. ¿Desliza? `Sí / No`.
- *Completa:* Si desliza, calcula $f_k = \mu_k N$ = `_______ N` y despeja $a = \frac{F - m g \sin 30^\circ - f_k}{m}$ = `_______ m/s²`.

### `P3` — Nivel `1B` (Desvanecido) · Trabajo-Energía con resorte y roce
Un bloque de $m = \text{2,0}\ \text{kg}$ comprime $x_0 = \text{0,40}\ \text{m}$ un resorte de constante $k = 500\ \text{N/m}$ (sin estar adherido a él) sobre una mesa horizontal rugosa ($\mu_k = \text{0,25}$). Se libera desde el reposo. Calcula: **(a)** la rapidez del bloque justo al abandonar el resorte ($x = 0$), y **(b)** la distancia total $d_{\text{tot}}$ recorrida desde el punto de liberación hasta detenerse.

- *Completa:* Energía elástica inicial $V_{e,1} = \frac{1}{2} k x_0^2$ = `_______ J`.
- *Completa:* Fuerza de roce cinético $f_k = \mu_k m g$ = `_______ N`.
- *Completa (a):* En $x = 0$, $\frac{1}{2} m v^2 = V_{e,1} - f_k x_0 \implies v$ = `_______ m/s`.
- *Completa (b):* Al detenerse ($T_2 = 0$, $V_{e,2} = 0$), $V_{e,1} - f_k d_{\text{tot}} = 0 \implies d_{\text{tot}}$ = `_______ m`.

### `P4` — Nivel `2–3` (Autónomo) · Choque frontal con restitución
Dos esferas se mueven en la misma línea recta: $m_1 = \text{2,0}\ \text{kg}$ a $v_1 = \text{6,0}\ \text{m/s}$ hacia la derecha, y $m_2 = \text{4,0}\ \text{kg}$ a $v_2 = \text{3,0}\ \text{m/s}$ hacia la izquierda. Si chocan con coeficiente de restitución $e = \text{0,50}$, determina: **(a)** las velocidades finales $v_1'$ y $v_2'$ (indicando signo/sentido), y **(b)** la energía cinética perdida en el impacto.

### `P5` — Nivel `2–3` (Autónomo) · Cuerpo rígido: rodadura sin deslizar
Un cilindro macizo homogéneo ($I_G = \frac{1}{2} m R^2$) y una esfera maciza homogénea ($I_G = \frac{2}{5} m R^2$) se liberan desde el reposo y ruedan sin deslizar por un plano inclinado de altura $h = \text{3,0}\ \text{m}$ e inclinación $\theta = 30^\circ$. Halla: **(a)** la rapidez $v_G$ de cada cuerpo al llegar a la base, y **(b)** la aceleración lineal $a_G$ del cilindro a lo largo del plano.

### `P6` — Nivel `2–3` (Autónomo) · Coordenadas `n-t` y peralte
Un automóvil de $m = 1200\ \text{kg}$ recorre una curva horizontal plana de radio $\rho = 80\ \text{m}$ con rapidez constante $v = 20\ \text{m/s}$. Calcula: **(a)** la fuerza de roce mínima y el coeficiente $\mu_s$ mínimo para no derrapar, y **(b)** el ángulo de peralte ideal $\theta$ si la curva fuera totalmente lisa (sin roce).
