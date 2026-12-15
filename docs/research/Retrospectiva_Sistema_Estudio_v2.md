# Retrospectiva y Análisis de Diseño: Sistema de Estudio ICH1104 (Referencia para v2)

> **Contexto real del caso:** Preparación del Examen Final de *ICH1104 – Mecánica de Fluidos (Sección 3, 2026-2, Prof. Megan Williams, PUC)* del **2 al 11 de diciembre de 2026** (con Tarea 3 intermedia y examen de 2 h con ½ hoja Carta).
> **Resultado final:** Objetivo cumplido con éxito (*"lo logramos, nos fue de pana"*).
> **Propósito de este documento:** Destilar decisiones, pivots, aciertos, fallas reales (respaldadas por la conversación y la telemetría de `progreso_estudio.json`) y principios de arquitectura para alimentar el nuevo sistema de estudio que estás construyendo.

---

## 1. Arquitectura General de lo que Construimos (v1)

```mermaid
flowchart LR
    A["1. Ingesta y Orden\n(Profe Actual vs Otros Semestres)"] --> B["2. Calibración\n(Notación, Pautas, Ayudantías)"]
    B --> C["3. Generación de Material\n(30 PDFs: 5 Módulos + 3 Simulacros + ½ Hoja)"]
    C --> D["4. App SRS Local\n(Flashcards_ICH1104.exe + KaTeX offline)"]
    D --> E["5. Replanificación Manual\n(9d → 8d → 7d → 4d → 3d)"]
    E --> F["6. Modo Supervivencia\n(Guía Final 80/20 a 8 h del examen)"]
```

**Activos generados en v1:**
- **Organización del corpus:** separación estricta en `Profe Actual/` (35 archivos, fuente de verdad) y `Otros semestres/` (129 archivos, respaldo).
- **Biblioteca de estudio (`Estudio/`):** 30+ PDFs con renderizado KaTeX verificado (`raw-latex-errors=[]`), 5 módulos completos (`Clase/Resumen`, `Ejercicios Progresivos`, `Solucionario Comentado`, `Flashcards y Conceptuales`, `Material Original Clave`), 3 Simulacros de 2 h con rúbrica de 6,0 puntos, ½ hoja de formulario (1 cara) y una Guía Final de Supervivencia (7 págs.).
- **Aplicación local SRS:** `Flashcards_ICH1104.exe` (lanzador C# sin consola) + servidor Python stdlib + SPA offline con KaTeX + 165 tarjetas únicas + persistencia atómica en `progreso_estudio.json`.

---

## 2. Cronología de Decisiones y Pivots (Cómo Evolucionó el Plan)

| Fecha | Hito / Evento real | Decisión tomada | Por qué cambió |
| :--- | :--- | :--- | :--- |
| **2 dic (AM)** | Carga y orden de archivos + diseño inicial | Plan de **9 días** en 2 capas (`Core 6 h` + `Extra +2–6 h`), 5 módulos, 3 simulacros, ½ hoja y banco de flashcards. | Evitar el agotamiento de un plan plano de 12 h sin renunciar a tener material extra listo. |
| **2 dic (AM)** | Error de proceso del agente | El agente empezó a generar antes de aprobación; el usuario lo frenó. | Necesidad de **gates de aprobación explícitos** entre planificación y ejecución. |
| **2 dic (AM)** | Construcción de App SRS | Crear dashboard + `.exe` con **Día 1 estricto** (solo tema del día) y **Día 2+ intercalado** con horizonte acotado al examen. | Un SM-2 clásico agenda repasos *después* del examen; había que comprimir intervalos al horizonte real. |
| **2 dic (PM)** | Imprevisto personal (no se pudo estudiar) | Pivot a **Plan de 8 días** (`Jue 3 → Jue 10`) + Bitácora diaria de check-in. | Un plan estático genera culpa al primer día perdido; se introdujo la idea de ajuste diario. |
| **3 dic (Mediodía)** | Fatiga tras 1 hora de estudio continuo | Pasar de bloques rígidos de 2 h a tramos **50/10** (y luego **45/10**) + micro-reset de 1 min en examen. | La concentración en materia nueva satura a los 50–60 min; la resistencia de 2 h se entrena en simulacros. |
| **3 dic (Noche)** | Bloqueo mirando la pantalla + **Tarea 3 movida al dom 15:00 h** | Pivot a **Plan de 7 días** (`Vie 4 → Jue 10`), liberando presión del viernes. | Aprovechar la extensión de T3 para construir U4–U5 sin sacrificar los 3 simulacros. |
| **6 dic (15:00 h)** | Semana difícil por cansancio/temas personales; T3 parcial (`P1 a,b,d` y `P2`) | Pivot a **Plan de 4 días** integrando pendientes reales de T3 (`P1c, P1e, P3, P4`). | Correcciones críticas del usuario: no asumir nada como sabido, verificar enunciado real de T3 y respetar método **Apuntes a mano → Ejercicios**. |
| **6 dic (15:30 h)** | Reflexión sobre ejercicios progresivos | Definir metodología de **3 Escalones de Andamiaje** (Ejemplo activo → Chequeo planteamiento → Sin ayuda). | Los PDFs solo progresaban en dificultad, no en nivel de guía; eso causaba fricción al arrancar. |
| **8 dic (02:36 h)** | Teoría M2–M3 dominada, pero faltan ejercicios | Pivot a **Plan de 3 días** + recalibración de Bloques Extra (priorizar Simulacros y Ayudantías actuales; usar Extra para adelantar Core). | Con ≤ 3 días, *Otros semestres* tiene bajo ROI frente a simulacros a medida y ayudantías de la profe. |
| **11 dic (00:17 h)** | Inseguridad a 8 horas del examen | **Guía Final de Supervivencia (7 págs.)**: Mapa de reconocimiento en 10 s + 10 problemas tipo + 12 conceptuales + checklist signos/unidades. | En la recta final no sirve estudiar volumen; sirve reconocimiento rápido, recetas seguras y dormir 5–6 h. |

---

## 3. Qué Funcionó Muy Bien (Mantener y Potenciar en v2)

### 3.1 Calibración estricta a la "Fuente de Verdad" del curso
- Separar `Profe Actual/` (dicta dificultad, convención $+\nabla\phi$, formato de pauta y ayudantías) de `Otros semestres/` evitó estudiar materia irrelevante o con signos invertidos ($-\nabla\phi$).
- **Para v2:** el sistema debe tener un paso formal de **"Extracción del Perfil del Profesor"** (notación, convenciones de signo, distribución de puntaje de pautas pasadas, tipos de preguntas conceptuales).

### 3.2 Arquitectura de Dos Capas (`Core` + `Extra`) con uso flexible
- El concepto de tener un **Core realista (6 h)** y un **Extra pre-armado** redujo la ansiedad de "tener que buscar material".
- La mejora descubierta por el usuario fue clave: **usar el tiempo Extra para adelantar el Core del día siguiente** (en vez de dispersarse en material viejo) y hacer un *checkpoint* al cerrar todos los módulos.

### 3.3 Los 3 artefactos de mayor retorno en crisis
1. **½ Hoja de Formulario de Examen** diseñada desde el inicio (sirve tanto para estudiar como para ubicar fórmulas en el examen).
2. **Guía Final de Supervivencia (80/20):** tabla de *"Si el enunciado dice X → ecuación Y → trampa Z"* + 10 problemas tipo con pasos numerados y regla de rescate (hipótesis + ecuación + CBs = 50–60 % del puntaje).
3. **Rúbrica Conceptual en 3 Piezas** (*Definición → Ecuación/Mecanismo → Física/Límite*), calibrada directamente de `Pauta_I1` y `Pauta_I2`.

### 3.4 Ingeniería del motor SRS y calidad de PDFs
- **Horizonte de examen en SRS:** limitar intervalos para que ninguna tarjeta se agende después del examen, junto con **Día 1 estricto** (solo tema de hoy) y **Día 2+ priorizado + intercalado**, funcionó exactamente como se diseñó.
- **Verificación automática:** el chequeo de LaTeX sin renderizar (`raw-latex-errors=[]`) y la inspección visual de PNGs detectaron errores reales (tablas partidas en 1–2 filas huérfanas, escapes rotos) antes de entregarte los PDFs.

---

## 4. Qué NO Funcionó o Falló (Errores Críticos a Corregir en v2)

### Falla 1 — No capturar el Perfil de Estudio del usuario antes de planificar
- **Qué pasó:** el plan inicial asumió una regla genérica (*"lee 15 min y salta a ejercicios"*, *"70/30"*), chocando con tu método real (**estudiar teoría tomando apuntes a mano primero, y luego pasar a ejercicios**).
- **Solución en v2:** incluir un **Onboarding / Entrevista de Perfil** obligatoria antes de diseñar el plan:
  - *¿Cómo aprendes teoría?* (apuntes a mano, mapas conceptuales, videos, lectura rápida).
  - *¿Duración óptima de foco?* (25/5, 45/10, 50/10).
  - *¿Horas reales promedio vs. pico?* y *¿nivel actual de energía/estrés?*

### Falla 2 — Ejercicios "progresivos" solo en dificultad, sin progresión de ayuda (Scaffolding)
- **Qué pasó:** los `02_Ejercicios_Progresivos.pdf` tenían enunciados 100 % en blanco desde el Ejercicio 1.1. Al venir cansado o inseguro, chocar con un problema en blanco al principio generó fricción y bloqueo (*"miré la pantalla y no pude"*).
- **Solución en v2:** todo módulo debe generar ejercicios con **doble progresión** (↑ dificultad, ↓ ayuda):
  - **Nivel 1A (Worked Example):** ejercicio resuelto paso a paso con anotaciones de *"por qué se eligió esta hipótesis/CB"*.
  - **Nivel 1B (Faded / A medio resolver):** enunciado + bloque visible de *Planteamiento/Pistas* (sin resultado final) para desbloquear el arranque.
  - **Nivel 2–3 (Autónomo):** enunciado limpio calibrado a ayudantías y exámenes.

### Falla 3 — Asumir dominio implícito y no inspeccionar la fuente completa
- **Qué pasó:** al decir que habías resuelto `T3 P1 a,b,d` y `P2`, el sistema asumió que ya dominabas esos temas, llamó erróneamente "Couette" a `P2` (era Cinemática M2) y omitió `P1e` hasta que tú lo corregiste.
- **Solución en v2:**
  1. **Regla de no-suposición:** resolver 1 ejercicio aislado *nunca* marca un tema como dominado; el usuario debe confirmar dominio conceptual + procedimental por separado.
  2. **Regla de verificación de fuentes:** antes de referenciar cualquier evaluación/tarea en un plan, el sistema debe parsear automáticamente su texto real y listar cada sub-ítem `(a, b, c, d, e)`.

### Falla 4 — Replanificación manual frágil y estado duplicado
- **Qué pasó:** pasamos por **5 versiones del plan** (`9 → 8 → 7 → 4 → 3 días`). Cada cambio obligó a editar a mano el script de PDF, `srs_engine.py`, `index.html`, `styles.css`, `app.js`, recompilar/re-testear, lidiar con archivos PDF bloqueados por estar abiertos y pedirte reiniciar el servidor `.exe`.
- **Solución en v2:** **Fuente Única de Verdad (`plan_state.json`)**:
  - Un solo archivo JSON define fechas, módulos, estado por módulo (`no_iniciado`, `teoria_lista`, `ejercicios_listos`, `dominado`) y hitos.
  - Tanto la App/Dashboard como los generadores de PDF leen dinámicamente ese JSON (cero días hardcodeados en HTML/CSS/Python).
  - Un botón **"Recalibrar Plan desde Hoy"** dentro del dashboard que recalcula el cronograma en 1 clic según tu avance real y días restantes.

### Falla 5 — Abandono de la App de Flashcards tras la primera sesión (Telemetría real)
- **Evidencia real (`progreso_estudio.json`):**
  - El **8 de diciembre** hiciste una sesión real excelente: **17 tarjetas únicas (26 evaluaciones, 12 correctas, 3 reintentos, 9,4 minutos activos)**, todas estrictamente de M2 y M3.
  - Los días **9 y 10 de diciembre** hubo **0 repasos**.
- **Por qué ocurrió:** bajo fatiga y presión de tiempo, una cola default de **30 tarjetas** (que toma ~18–20 min) en una app separada se siente como "otra tarea grande más" y compite con hacer ejercicios.
- **Solución en v2:**
  - **Micro-sprints por defecto (10–12 tarjetas · 4–5 min)** en vez de 30, con botón opcional *"Hacer 10 más"*.
  - Integración directa con el cierre de cada bloque de estudio + **Modo Emergencia** (cuando faltan ≤ 48 h, ofrece automáticamente solo *Caja Roja + Banco Maestro*).

### Falla 6 — Priorización estática del Bloque Extra sin considerar días restantes
- **Qué pasó:** cuando quedaban 3 días, el Bloque Extra seguía sugiriendo exámenes de `Otros semestres/` en lugar de subir los **Simulacros a medida** y las **Ayudantías actuales** pendientes.
- **Solución en v2:** el motor de recomendación debe usar una **función de prioridad dependiente del tiempo restante ($T$):**
  - $T \ge 7$ días: `Extra` = amplitud (otros semestres, libros, guías).
  - $3 \le T \le 6$ días: `Extra` = ayudantías actuales pendientes + adelantar Core + ítems por tema de Simulacros.
  - $T \le 2$ días: `Extra` = solo Simulacros a medida + Cuaderno de Errores + Guía de Supervivencia 80/20 (cero material externo nuevo).

### Falla 7 — Ejecución prematura sin Gate de Aprobación
- **Qué pasó:** al inicio el agente se lanzó a generar material antes de cerrar la discusión del formato.
- **Solución en v2:** arquitectura de máquina de estados explícita donde cada fase termina en un **Checkpoint de Confirmación** antes de consumir tiempo/tokens generando entregables.

---

## 5. Blueprint Recomendado para tu Nuevo Sistema (v2)

Si vas a construir un sistema con más pasos usando esta experiencia como base, esta arquitectura de **7 módulos** corrige todas las fallas de v1:

```mermaid
flowchart TD
    S1["Fase 1: Ingesta y Clasificación\n(Fuente de Verdad vs Respaldo + Parser de Tareas/Pautas)"] --> S2["Fase 2: Perfil del Estudiante\n(Método: Apuntes→Ejercicios, bloques 45/10, energía, meta)"]
    S2 --> S3["Fase 3: Calibración del Profesor\n(Convenciones, rúbrica conceptual, temas de mayor peso)"]
    S3 --> S4["Fase 4: Generación Modular con Doble Progresión\n(Teoría + 3 Escalones de Ejercicios + ½ Hoja + Simulacros)"]
    S4 --> S5["Fase 5: Motor de Planificación Dinámica\n(plan_state.json único + Core/Extra dependiente de T)"]
    S5 --> S6["Fase 6: Loop Diario Adaptativo\n(Check-in 2 min + Micro-sprints SRS 10 tarj. + Auto-replan)"]
    S6 -->|"Si T <= 24h o fatiga alta"| S7["Fase 7: Modo Supervivencia Automático\n(Mapa 10 s + Top 10 Problemas Tipo + Checklist signos)"]
    S6 -->|"Día siguiente"| S5
```

### Reglas de Oro para alimentar el prompt / especificación de v2
1. **Separar estado teórico vs. práctico por módulo:** cada módulo rastrea dos barras independientes (`Teoría/Apuntes %` y `Ejercicios %`), nunca un único porcentaje mezclado.
2. **Doble progresión obligatoria en ejercicios:** *Ejemplo resuelto comentado → Ejercicio con pistas de planteamiento → Enunciado libre nivel examen*.
3. **Nunca asumir dominio por 1 ejercicio resuelto** y **nunca inventar estructura de una tarea/prueba sin leer el archivo fuente**.
4. **Un solo archivo de estado (`plan_state.json`)** compartido entre calendario, dashboard, SRS y generador de reportes (cero replanificaciones manuales en código).
5. **Micro-sesiones SRS (10 tarjetas / 5 min)** en lugar de colas largas de 30 tarjetas cuando el horizonte es corto.
6. **Bloque Extra adaptativo por horizonte temporal ($T$):** a menor tiempo restante, mayor peso a simulacros a medida y ayudantías actuales, y menor peso a material de otros semestres.
7. **Incluir el "Modo Supervivencia" desde el diseño:** generar automáticamente la guía 80/20 (Mapa de reconocimiento + Top problemas tipo + Checklist de rescate) como parte estándar del sistema, no solo como salvavidas de última hora.
8. **Diseño humano-céntrico (anti-culpa y anti-fatiga):** tramos configurables (`45/10` o `50/10`), replanificación en 1 clic sin fricción emocional tras un mal día, y protección explícita de horas de sueño pre-examen.
