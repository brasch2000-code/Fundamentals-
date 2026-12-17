# Decisiones Operativas del Piloto FUNDAMENTALS (ECF C2013/C2020)

Este documento registra las decisiones operativas aprobadas para el piloto `FUNDAMENTALS` y el sistema general dentro de `academic-ops` (ver consolidación oficial en `docs/wiki/01_registro_decisiones_adr.md`).

## ADR-009: Arquitectura Semanal en 3 Capas (Piso Sostenible + Buffer + Extra Opcional)

- **Estado:** Aprobado (Piloto FUNDAMENTALS, 2026-12-15).
- **Contexto:** Ventana de estudio `2026-12-17` -> `2027-02-04` (7 semanas intensivas), bloqueo absoluto de vacaciones `2027-02-05` -> `2027-02-23` (0 horas de estudio), y repaso liviano `2027-02-24` previo al ECF (`2027-02-25` y `2027-02-26`). Durante las vacaciones de verano existe riesgo real de perder uno o más bloques diarios.
- **Decisión:** Estructurar la semana en **3 capas desacopladas** en lugar de sobrecargar 6 días fijos:
  1. **Capa 1 — Core (Lun–Vie, 10 bloques / 15 h/sem):** Dos bloques diarios fijos de 90 min (`10:00–11:30` Deep Work P0 y `15:00–16:30` Práctica / Insight). Piso mínimo aceptable: cumplir los bloques Core protege la trayectoria crítica sin fatiga.
  2. **Capa 2 — Buffer Semanal + Auditoría (Sáb 10:00–11:30 + Dom 18:00–18:45):** El sábado opera exclusivamente como **amortiguador CCPM** para absorber cualquier bloque `PARTIAL` o perdido Lun–Vie; si la semana cerró al 100%, se usa para adelantar ejercicios o descansar. El domingo a las `18:00` se ejecuta `/weekly-audit`.
  3. **Capa 3 — Extra Opcional (tarde ~17:30–18:30/18:45, 60–75 min):** Para tener visibilidad inmediata ("llegar y hacer") sin inflar la carga comprometida (`rho_base = 16.5 / 32.5 = 0.51`), se agenda en el calendario **`Horario`** como eventos `Libre` (`AVAILABILITY_FREE`, color gris Graphite `17:30–18:30`, solo en días sin tope) vinculados a una única tarea semanal `[OPT|FUND][FUND-OPT-W<N>]` en **`Mis tareas`** (`~default`) con el menú priorizado (0 deuda y 0 atraso si se omite). Se activa solo con energía disponible, respetando tope diario duro `<= 4.25 h/día` y priorización por días restantes `T`:
     - `T >= 7` días al próximo hito/cierre: ampliar ejercicios de la unidad P0 o adelantar teoría breve de la siguiente unidad.
     - `3 <= T <= 6`: resolver ejercicios de ayudantías vigentes y simulacros parciales.
     - `T <= 2`: prohibido material nuevo; solo Error Log, flashcards vencidas y Guía 80/20.

## ADR-010: Estrategia 80/20, Diagnóstico Inicial y Flujo Teoría Breve -> Ejercicios

- **Estado:** Aprobado (Piloto FUNDAMENTALS, 2026-12-15).
- **Orden 80/20 de materias:**
  - **Tier P0 (7 ramos x 12 preguntas = 84/110 = 76.4% del ECF):** `EYP1113`, `ICS1513`, `IIC1103` (Semana 1–2) -> `FIS1514`, `FIS1533`, `FIS1523`, `QIM100E` (Semana 2–5).
  - **Tier P1 (26/110 = 23.6%):** `MAT1203` (6), `MAT1620` (4), `MAT1630` (4), `MAT1640` (4), `ETI188` (8) en bloques tardíos e intercalados una vez asegurado P0.
  - **Tier P2:** `MAT1610` (solo 2 preguntas).
- **Punto de partida:** Bloque `FUND-S1.1` (`2026-12-17 10:00–11:30`) ejecuta el **Diagnóstico Inicial de 20 preguntas oficiales** (`00b_diagnostico_inicial.pdf`) con FE Handbook 10.1 y calculadora autorizada, para medir línea base real y ajustar la profundidad de cada unidad P0.
- **Flujo obligatorio por unidad (Teoría -> Ejercicios):**
  1. **Teoría breve + Mapa FE Handbook (máx. 30–40 min):** Pre-test conceptual de 5 ítems sin mirar soluciones + ficha manuscrita corta (máx. 1 hoja) + ubicación exacta de páginas/tablas en `FE_Handbook_10-1_Version_ECF.pdf`. Prohibido leer o transcribir teoría extensa.
  2. **Ejercicios en 3 escalones (`1A -> 1B -> 2-3`):** Ejemplo resuelto guiado (`1A`) -> ejemplos desvanecidos (`1B`) -> práctica autónoma cronometrada (`2-3`) con corte duro de 15 min usando `03_hints_graduados_<SIGLA>.pdf` separado.
  3. **Consolidación:** Error Log (`04_error_log.md` editado por el estudiante) -> `/anki-compiler` (`06_anki_staging.tsv`, `<= 10` notas/lote) -> Set intercalado limpio (`05_interleaved_set.pdf`).

## Operación Rolling Wave: Cómo se Generan las Semanas 2 a 7

No se pre-agendan las 7 semanas completas ni se generan todos los cuadernillos por adelantado, porque la velocidad real y los errores de cada semana recalibran qué unidades requieren refuerzo. El sistema funciona en **tres cadencias**:

| Cadencia | Cuándo la ejecutas | Qué hace el agente | Qué obtienes |
| :--- | :--- | :--- | :--- |
| **Diaria (`/daily-replan`, 5 min)** | Al terminar el día de estudio (o en la mañana siguiente). | Registra estado (`DONE`/`PARTIAL`), actualiza `Teoría`/`Ejercicios` en `semester_state.json`, mueve pendientes al Buffer del sábado y lee `04_error_log.md`. | Mañana ajustada + lote Anki (`<= 10` tarjetas) cuando haya errores nuevos. |
| **Semanal (`/weekly-audit`, Dom 18:00)** | Cada domingo alrededor de las `18:00` (o cuando abras sesión ese día). | Ejecuta `scan_changes.py`, calcula PPC/Churn, genera los **PDFs de las unidades siguientes**, agenda los 12 bloques de la nueva semana en Calendar/Tasks y sincroniza GitHub. | Nueva semana lista en PDF, Calendar y Tasks con calibración real. |
| **Bajo demanda (mitad de semana)** | Si terminas el material de la semana antes del viernes o quieres cambiar el orden. | Pides directamente generar el siguiente cuadernillo/unidad y se ajusta el WBS manteniendo la carga semanal. | Continuidad inmediata sin esperar al domingo. |

*Nota sobre automatización (`schedule`):* En Antigravity también puedes programar recordatorios automáticos con `/schedule` para no olvidar el cierre o la auditoría del domingo, aunque la generación de PDFs y cambios en Calendar/Tasks siempre pasará por tu aprobación previa (*Planning Mode + Request review*).

## ADR-011 y ADR-012: Enrutamiento `Horario` vs. `<SIGLA>`, Tasks Híbrido y *Config Freeze* Flexible

- **Calendarios (`ADR-011`):** **Todo evento con horario inicio–fin** (bloques Core, Buffer, Audit, Opcionales grises `Libre` y las franjas horarias de pruebas `<ID>-HITO-SLOT`) vive en el calendario **`Horario`** para apagar todos los bloques horarios con 1 clic. Los calendarios por curso (`FUNDAMENTALS`, etc.) conservan **únicamente eventos Todo el día** (`<ID>-HITO-ALLDAY` y vacaciones).
- **Google Tasks Híbrido (`ADR-011`):** La lista **`Mis tareas`** (`~default`) concentra todo lo ejecutable activo (`7–14 días`), buffers, rutinas y menú opcional de todos los ramos, ordenable en el teléfono por **fecha** gracias a prefijos consistentes (`[P0|<SIGLA>]`, `[P1|<SIGLA>]`, `[BUF|<SIGLA>]`, `[AUDIT|<SIGLA>]`, `[OPT|<SIGLA>]`, `[RUTINA|<SIGLA>]`). Las listas dedicadas por curso guardan solo los hitos/pruebas oficiales (`[HITO|P0|<SIGLA>]`) con `deadlineDate`.
- **Ciclo de Config Freeze (`ADR-012`):** `config_freeze_enabled: false` permanece **desactivado durante este ciclo de verano/construcción** para poder refinar flujos, skills y reglas libremente, y se activará (`true`) al iniciar un semestre regular multi-ramo.
