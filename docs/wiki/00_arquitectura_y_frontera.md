# 00 · Arquitectura del Monorepo y Frontera Humano-Agente

> **Propósito:** Definir la topología Local-First de `academic-ops`, la estructura por asignatura, la división estricta entre carga extrínseca (agente) y carga germana (estudiante), y la micro-mecánica STEM en 4 etapas.

---

## 1. Monorepo Local-First SSOT y Excepción de Repos Externos

La fuente única de verdad (SSOT) reside localmente en `D:\Fundamentals` sobre Windows nativo (PowerShell 5.1 + `python`). Los servicios externos (Google Calendar, Google Tasks, Anki) actúan como proyecciones operativas o interfaces de ejecución, nunca como base de datos maestra.

### Topología General del Repositorio

| Ruta | Responsabilidad | Versionado en Git |
| :--- | :--- | :--- |
| `AGENTS.md` | Invariantes duros (`≤ 4096` bytes UTF-8) e índice wiki | Sí |
| `docs\research\` | Documentos fundacionales y retrospectiva v1/v2 | Sí |
| `docs\wiki\` | Manuales operativos y ADRs (Capa 2) | Sí |
| `state\` | `semester_state.json`, `wbs_backlog.json`, estado operativo | Sí (excepto `file_manifest.json`) |
| `logs\` | Auditorías semanales y postmortems | Sí |
| `scripts\` | `compile_pdf.py`, `scan_changes.py` y plantillas Typst | Sí |
| `.agents\` | `hooks.json`, `guard_mcp.py`, `skills\` | Sí |
| `courses\<SIGLA>\` | Corpus, espacio de trabajo y PDFs compilados por curso | Parcial (`raw\` excluido) |
| `vault_solutions\<SIGLA>\` | Pautas y solucionarios originales del corpus bruto | No (excluido por `.gitignore`) |

### Excepción Única de Repositorios Externos
Los **laboratorios pesados de código o simulación** (por ejemplo, simuladores, proyectos de software con entornos aislados o datasets grandes) pueden residir en repositorios Git externos dedicados para evitar contaminar el monorepo académico. Todo repo externo debe quedar enlazado en `state\wbs_backlog.json` mediante su paquete WBS y un criterio binario de terminado (DoD) verificable por commit y ejecución limpia de tests.

---

## 2. Estructura Interna por Curso

Cada asignatura (por ejemplo `courses\FUNDAMENTALS\`) mantiene cuatro subdirectorios obligatorios más su bóveda aislada:

```text
courses\<SIGLA>\
├── raw\
│   ├── actual\             # Fuente de verdad del semestre/profesor vigente
│   └── otros_semestres\    # Respaldo histórico (solo referencia secundaria)
├── workspace\              # Fuentes editables (fuentes\*.md, 04_error_log.md, 06_anki_staging.tsv)
└── estudio\                # ÚNICA carpeta de estudio (100% PDF, organizada por tramo)
    ├── 00_General\         # Plan Maestro, Plan_Semanal\, Perfil, Diagnóstico, Handbook, Soluciones\
    ├── 01_<tramo>\         # Guía 5 bloques PDF, Hints PDF, 04_Banco_Oficial PDF y Soluciones\*.pdf
    └── 99_Integracion_y_Simulacros\

vault_solutions\<SIGLA>\    # Pautas y solucionarios originales pesados del corpus (excluidos de Git)
```

**Regla de Fuente de Verdad del Curso:** `raw\actual\` dicta notación, convenciones de signo, alcance temático y formato de rúbrica. `raw\otros_semestres\` jamás sobrescribe las convenciones del profesor vigente.

**Regla de Autocontención por Carpeta (`ADR-016`):** Todo contenido, guía, banco de ejercicios o set mencionado en el Plan Maestro o en cualquier Plan Semanal debe vivir compilado en PDF dentro de su respectiva carpeta en `courses\<SIGLA>\estudio\` (ej. `01_Guia_Estudio_<SIGLA>.pdf`, `02_Hints_Graduados_<SIGLA>.pdf`, `04_Banco_Oficial_<SIGLA>.pdf` y pautas en `Soluciones\`, o sets mixtos en `99_Integracion_y_Simulacros\`). Queda prohibido mandar al estudiante a buscar archivos fuera de la carpeta del tramo (como `raw\` o `vault_solutions\`).

---

## 3. Teoría de Carga Cognitiva (CLT) y Frontera Humano-Agente

La memoria de trabajo humana tiene capacidad limitada. La arquitectura divide el esfuerzo en tres tipos de carga según la Teoría de Carga Cognitiva (CLT):

- **Carga intrínseca:** Dificultad propia de los conceptos y su interactividad; se maneja con descomposición modular y escalones de andamiaje.
- **Carga extrínseca:** Fricción logística, orden de archivos, formateo, búsqueda de pautas, cálculo de buffers y armado de horarios; **el agente la absorbe**.
- **Carga germana:** Construcción activa de esquemas mentales, derivación en papel, discriminación de método y autopsia de fallos; **pertenece exclusivamente al estudiante**.

### Contratos de Frontera y Ownership Gate

| Dimensión | Agente (`Antigravity`) | Estudiante (Humano) |
| :--- | :--- | :--- |
| **Material teórico** | Prohibido generar resúmenes narrativos o "clases extensas" para lectura pasiva. | Toma apuntes a mano, sintetiza a libro cerrado y verifica hipótesis. |
| **Resolución** | Genera cuadernillos escalonados, pistas graduadas y sets intercalados limpios. | Resuelve siempre en papel/pizarra; registra evidencia escrita antes de pedir pista. |
| **Error Log (`04_error_log.md`)** | **Solo lectura.** Parsea fallos cerrados para generar tarjetas y práctica intercalada. | **Único autor.** Escribe `error_id`, fase, categoría, nivel de pista y estado. |
| **Salida de estudio** | Compila todo documento de estudio a PDF vía `python scripts\compile_pdf.py` (`0` errores matemáticos). | Estudia únicamente sobre PDFs compilados (evitando edición accidental de fuentes). |
| **Control de ejecución** | Opera en **Planning Mode**; exige **`Request review`** antes de lotes o escrituras MCP. | Revisa artefactos y aprueba explícitamente; prohibido aprobar con `Shift+A` masivo. |

---

## 4. Ciclo de Estudio STEM en 4 Etapas

### Etapa 1 · Ingesta, Calibración y No-Suposición
- **Paso 0 (Perfil del Profesor):** Antes de generar cuadernillos o simulacros, el agente extrae de `raw\actual\` las convenciones de signos, notación exacta, pesos de pautas pasadas, trampas frecuentes y rúbricas conceptuales (por ejemplo, rúbrica de 3 piezas: *Definición → Ecuación/Mecanismo → Física/Límite*).
- **Regla de No-Suposición y Verificación de Fuentes:** Resolver un ejercicio aislado nunca marca un tema como dominado. Antes de planificar cualquier guía, tarea o certamen, el agente debe leer el enunciado fuente real y listar todos sus sub-ítems (`a, b, c, d, e...`) explícitamente.
- **Progreso Dual Independiente:** Cada módulo rastrea dos estados separados —**`Teoría` (%)** y **`Ejercicios` (%)**— para impedir que leer apuntes oculte deuda práctica.

### Etapa 2 · Andamiaje y Práctica Graduada
- **Cuadernillo PDF con doble progresión** (aumenta dificultad, disminuye ayuda):
  - **Escalón 1A (Worked Example):** Problema resuelto paso a paso explicitando *por qué* se elige cada hipótesis o condición de borde.
  - **Escalón 1B (Faded):** Enunciado con planteamiento parcial visible, sin cierre numérico/algebraico.
  - **Escalones 2–3 (Autónomo):** Enunciados limpios calibrados al nivel del profesor vigente.
- **Pistas Graduadas (`03_hints_graduados.pdf`) y Corte Duro:**
  - **Nivel 1 (5 min sin avance):** Pista regulatoria de encuadre.
  - **Nivel 2 (9 min):** Pista meta-cognitiva (qué principio o herramienta física discriminar).
  - **Nivel 3 (13 min):** Pista de sub-paso o condición de borde crítica.
  - **Nivel 4 (15 min o 2 fallos tras Nivel 2):** **Corte duro obligatorio.** Se detiene el bloqueo, se reconstruye el paso en papel sin mirar la pauta y se registra el episodio en `04_error_log.md`.

### Etapa 3 · Diagnóstico y Consolidación
- El estudiante registra sus fallos en `courses\<SIGLA>\workspace\04_error_log.md` clasificándolos por categoría (`CONCEPTO`, `METODO`, `BORDE`, `SIGNO`, `UNIDAD`, `ALGEBRA`, `DECODIFICACION`).
- El agente lee `04_error_log.md` (sin editarlo) y produce dos artefactos en lote controlado:
  1. `06_anki_staging.tsv` (`≤ 10` notas por lote) para revisión humana e importación manual a Anki FSRS-6 (`AcademicOps::<SIGLA>`).
  2. `05_interleaved_set.pdf` limpio, mezclando unidades y tipos de problema para entrenar selección de método sin piloto automático.

### Etapa 4 · Consolidación de Examen
1. **Síntesis a libro cerrado:** El estudiante reconstruye mapas de teoremas, condiciones de validez y formulario desde cero.
2. **Guía de Supervivencia 80/20 (PDF):** Tabla de reconocimiento rápido (*Si el enunciado dice X → ecuación Y → trampa Z*), top problemas tipo y checklist de signos/unidades/rescate.
3. **Simulacro cronometrado:** Ejecución en condiciones reales de tiempo, formulario permitido y autoevaluación contra pauta PDF en `estudio\99_Integracion_y_Simulacros\Soluciones\` (o corpus en `vault_solutions\<SIGLA>\`).
