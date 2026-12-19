# Pauta Aislada — Diagnóstico Inicial ECF (20 Preguntas)

> **Uso exclusivo posterior al intento completo (`60 min`).** Todo ítem fallado o adivinado (`*`) debe registrarse en `courses/FUNDAMENTALS/workspace/04_error_log.md` (editado manualmente por el estudiante) con su fase MAPS y categoría de defecto.

## Tabla Maestra de Respuestas

| # | Código Fuente | Respuesta | Justificación Breve | Ref. `FE Handbook 10.1` |
| :---: | :--- | :---: | :--- | :--- |
| 1 | `MAT1610-6-2` | **d) $0$** | $f(0)=2$, $f(1)=1-3+2=0$, $f(2)=8-6+2=4 \implies \min = 0$. | Mat. pp. 45–47 |
| 2 | `MAT1620-5-2` | **c) $p > 1$** | $\ln(x) < x^{\epsilon}$ para $x$ grande; comparando con $x^{-(p-\epsilon)}$ converge si y solo si $p > 1$. | Mat. p. 49 |
| 3 | `MAT1630-6-2` | **a) `<-1, 0, 1>`** | $\nabla f = (y,\; x+2 z y,\; y^2)$; en $(0,-1,0)$ da $(-1, 0, 1)$. | Mat. p. 60 |
| 4 | `MAT1640-2-1` | **d) $T' = k(A - T)^3$** | Si $T < A$, $T$ sube ($T' > 0$), y $A - T > 0$; $k > 0$. Ojo: $(A-T)^3 \neq A^3-T^3$. | Mat. p. 51 |
| 5 | `MAT1203-6-1` | **c) I y III** | $x^T(A+B)x = x^T A x + x^T B x > 0$ (I); $(A B)^T = B^T A^T = B A \neq A B$ en general (II falsa); inversa de operación elemental es elemental (III). | Mat. pp. 57–58 |
| 6 | `EYP1113-2-1` | **b) `0,31`** | Prob. total: $0,25(0,42)+0,45(0,34)+0,30(0,17) = 0,105+0,153+0,051 = 0,309 \approx 0,31$. | Prob. p. 64 |
| 7 | `EYP1113-6-10` | **b) `[2973,30 ; 3002,90]`** | $\sigma$ conocida $\implies z_{0,05}=1,645$ (p. 75); $E = 1,645 \cdot \frac{54}{\sqrt{36}} = 14,805 \implies 2988,1 \pm 14,80$. | Prob. pp. 74–75 |
| 8 | `FIS1514-2-4` | **c) Constante $\neq 0$** | En caída libre ideal, $\vec{a} = \vec{g}$ es constante en $A$, entre $A$ y $B$, y en el ápice $B$. | Dinámica p. 114 |
| 9 | `FIS1514-3-5` | **d) `0,4 mg`** | En $B$ ($v=0$): roce sobre $B$ hacia izq. $= T = 0,2 m g \implies$ reacción sobre $A$ hacia der. $= 0,2 m g$. En $A$: $F - 0,2 m g - f_{\text{suelo}} = (3 m)(g/3) = m g \implies f_{\text{suelo}} = 1,6 m g - 0,2 m g - m g = 0,4 m g$. | Estática/Din. pp. 107, 118 |
| 10 | `FIS1533-1-8` | **c) La de `12 V`** | En paralelo ambas quedan a $12\ \text{V}$. $R_{12} = 12^2/5 = 28,8\,\Omega \implies P = 5\ \text{W}$. $R_{24} = 24^2/10 = 57,6\,\Omega \implies P = 12^2/57,6 = 2,5\ \text{W}$. | ECE pp. 355–356 |
| 11 | `FIS1533-4-3` | **a) `10 mJ`** | Régimen permanente ($t \to \infty$): $V_C = 100\ \text{V}$; $U = \frac{1}{2} C V^2 = 0,5(2\times 10^{-6})(10^4) = 0,01\ \text{J} = 10\ \text{mJ}$. | ECE p. 358 |
| 12 | `QIM100E-7.3-2` | **a) $A$** | Misma concentración inicial ($0,10\ \text{M}$): menor $\text{pH} \implies$ mayor $[H^+] \implies$ mayor grado de disociación $\implies$ mayor $K_a$. | Química p. 90 |
| 13 | `QIM100E-9.2-2` | **b) `-1,10 V`** | $E^{\circ}_{\text{celda}} = E^{\circ}_{\text{cát}} - E^{\circ}_{\text{án}} = 0,34 - (-0,76) = +1,10\ \text{V}$ (espontánea, positivo). La afirmación b dice $-1,10\ \text{V}$ (INCORRECTA). | Química p. 92 |
| 14 | `FIS1523-2-1` | **b) Los $30\ \text{g}$ cambian** | Calor disponible del agua hasta $0^{\circ}\text{C}$: $100 \cdot 1 \cdot 30 = 3000\ \text{cal}$. Fundir todo el hielo requiere $30 \cdot 80 = 2400\ \text{cal} < 3000\ \text{cal}$. Se funden los $30\ \text{g}$ completos. | Termo. p. 143 |
| 15 | `FIS1523-6-4` | **a) `320 K`** | $1 - \frac{T_F}{T_C} = 0,25 \implies T_F = 0,75 T_C$. Luego $1 - \frac{T_F - 80}{T_C} = 0,50 \implies \frac{T_F - 80}{T_C} = 0,50$. Restando: $\frac{80}{T_C} = 0,25 \implies T_C = 320\ \text{K}$. | Termo. p. 151 |
| 16 | `ICS1513-1.3-1` | **d) Beneficio neto `USD 4.000`** | Margen contribución: $500(140 - 110) = 15.000$. Costos relevantes: $5.000$ (evitable) $+ 6.000$ (costo oportunidad arriendo) $= 11.000$. Neto $= 15.000 - 11.000 = +4.000$. Moldes (`50.000`) son costo hundido. | Ing. Econ. pp. 230–237 |
| 17 | `ICS1513-3.3-1` | **a) `PSI = 600`** | Competencia: $150 - 3 Q_c = 30 \implies Q_c = 40$. Monopolio: $\text{IMg} = 150 - 6 Q_m = 30 \implies Q_m = 20,\; P_m = 90$. Triángulo $\text{PSI} = \frac{1}{2}(90 - 30)(40 - 20) = 600$. | (Microeconomía base) |
| 18 | `IIC1103-3-2` | **c) `5`** | Indentación clave: `return True` está dentro del `for i`, pero después del `for j`. Termina `j = 0,1,2,3,4` ($5$ `"Hola"`) y retorna de la función en `i = 0`. | (Python) |
| 19 | `TRANS-3` | **d) `Ex ADO`** | `IZQUIERDA("Excel"; 2)` $\to$ `"Ex"`; `DERECHA("Avanzado"; 3)` $\to$ `"ado"` $\to$ `MAYUSC` $\to$ `"ADO"`. Resultado: `"Ex ADO"`. | (Excel) |
| 20 | `FIL188-3-3` | **d) Transparencia y veracidad** | Ocultar o sesgar deliberadamente una métrica mostrada al público viola directamente la veracidad y transparencia de la información. | Ética / Código |
