# 04 · Gobernanza en 3 Capas, Hooks y Sincronización Multi-PC

> **Propósito:** Documentar el modelo de gobernanza determinista de `academic-ops`, el contrato `PreToolUse` de Antigravity 2.0, el ciclo de vida de `config_freeze_enabled`, los scripts de higiene/compilación y el flujo Multi-PC en GitHub.

---

## 1. Arquitectura Documental en 3 Capas

Para proteger la ventana de contexto del agente y mantener latencia baja sin perder rigor operativo, las instrucciones se separan en tres niveles:

| Capa | Ubicación | Carga | Contenido |
| :--- | :--- | :--- | :--- |
| **Capa 1 (Constitución)** | `AGENTS.md` | Siempre en contexto (`≤ 4096` bytes UTF-8) | Únicamente invariantes duros no negociables e índice a `docs\wiki\`. |
| **Capa 2 (Manuales y ADRs)** | `docs\wiki\00..04.md` | Bajo demanda cuando el flujo requiere detalle | Arquitectura, ADRs, Rolling Wave, restricciones MCP/Anki y gobernanza. |
| **Capa 3 (Ejecución y Estado)** | `.agents\skills\*`, `.agents\hooks.json`, `state\*`, `scripts\*` | Carga progresiva de Skills + validación determinista | Procedimientos paso a paso (`/daily-replan`, `/weekly-audit`, etc.), estado SSOT y guardas automáticas. |

---

## 2. Contrato `PreToolUse` (Antigravity 2.0) y `.agents\guard_mcp.py`

Antigravity 2.0 invoca ganchos declarados en `.agents\hooks.json` antes de ejecutar herramientas sensibles. El contrato de entrada por `stdin` utiliza esquema **camelCase**:

- **`toolCall.name`**: Nombre de la herramienta invocada (por ejemplo `call_mcp_tool`, `edit_file`, `write_file`, `run_command`).
- **`toolCall.args`**: Diccionario de argumentos de la llamada (en `call_mcp_tool`, incluye `ServerName`, `ToolName` y `Arguments`).

El script `.agents\guard_mcp.py` evalúa la llamada de forma determinista y emite por `stdout` un JSON de decisión (`allow` o `deny` / confirmación cuando aplique) haciendo cumplir cuatro controles clave:

1. **Protección de calendarios `read_only`:** Rechaza (`deny`) cualquier escritura MCP (`create_event`, `update_event`, `delete_event`, `respond_to_event`) cuyo `calendarId` no figure como `read_write` en `state\semester_state.json` (protegiendo explícitamente calendarios como `Planning, Efficiency`).
2. **Invariante YAML en eventos nuevos:** Rechaza `create_event` si `description` omite cualquiera de las claves obligatorias (`wbs_id:`, `task_id:`, `course:`, `mode:`, `tier:`, `dod:`).
3. **Resguardo de operaciones destructivas:** Intercepta borrados (`delete_event`, `delete_task`) para evitar eliminación accidental de trazabilidad fuera de revisión explícita.
4. **Aplicación de Config Freeze:** Bloquea escrituras sobre archivos de gobernanza (`.agents\*`, `AGENTS.md`, configuración MCP) cuando `config_freeze_enabled: true` fuera de la ventana de mantenimiento permitida.

---

## 3. Ciclo de Vida de `config_freeze_enabled` (`ADR-012`)

Para equilibrar agilidad en construcción inicial con estabilidad durante semestres regulares exigentes, el parámetro `config_freeze_enabled` en `state\semester_state.json` opera en dos regímenes:

- **Modo Construcción / Verano (`config_freeze_enabled: false`):** Activo durante periodos de verano o implementación (como el piloto `FUNDAMENTALS`) cuando existe holgura horaria para iterar libremente sobre skills, reglas y flujos. Las guardas duras de integridad (`read_only`, `wbs_id:`, `force_ask` en borrados y protección de `04_error_log.md`) siguen **100% activas**.
- **Modo Semestre Regular (`config_freeze_enabled: true`):** Se activa al iniciar un semestre regular multi-ramo. Bloquea escrituras en gobernanza/skills de **Lunes 00:00 a Domingo 17:59 (`America/Santiago`)** (y 100% en certámenes/Modo Emergencia), habilitando cambios solo en la ventana dominical (**18:00–18:30**) tras `/weekly-audit`.

---

## 4. Scripts Operativos de Higiene y Compilación

| Script | Invocación (Windows PowerShell) | Función y contrato |
| :--- | :--- | :--- |
| **`scan_changes.py`** | `python scripts\scan_changes.py` | Escanea cambios recientes en `courses\*\raw\` y actualiza `state\file_manifest.json` (ignorado en Git) para alimentar la Telemetría Híbrida de `/daily-replan` sin inspecciones manuales costosas. |
| **`compile_pdf.py`** | `python scripts\compile_pdf.py --input <fuente> --output <pdf>` | Compila fuentes de estudio a PDF en `estudio\` mediante **Typst** y verifica **`0` errores matemáticos** antes de liberar el documento al estudiante. |

> **Regla de entorno:** Ejecutar siempre con `python` nativo en PowerShell 5.1. Nunca usar `python3`, comandos POSIX ni `cron`.

---

## 5. Flujo Operativo Multi-PC en GitHub (Repositorio Privado)

El repositorio privado en GitHub (`https://github.com/brasch2000-code/Fundamentals-.git`) sincroniza estado, wiki, logs, scripts y fuentes livianas entre estaciones Windows:

### Ciclo Diario / Por Sesión
1. **Al iniciar sesión en cualquier PC:**
   ```powershell
   git pull --rebase
   ```
   Verificar que el árbol de trabajo esté alineado antes de ejecutar `/daily-replan`, `/weekly-audit` o editar `workspace\`.
2. **Siempre que se creen o modifiquen archivos versionados (y al cerrar `/daily-replan`, `/weekly-audit` o artefactos aprobados):**
   ```powershell
   git status
   git add -A
   git commit -m "chore(ops): sync cambios YYYY-MM-DD"
   git push
   ```

### Qué Se Versiona vs. Qué Permanece Local (`.gitignore`)
- **Versionado en GitHub privado:** `AGENTS.md`, `docs\`, `state\semester_state.json`, `state\wbs_backlog.json`, `logs\`, `.agents\`, `scripts\`, `tests\`, `courses\*\workspace\`, `courses\*\estudio\` (excluyendo copias de `FE_Handbook*.pdf`).
- **Excluido estrictamente (`.gitignore`):** `Respaldo/`, `courses/*/raw/`, `courses/*/estudio/**/FE_Handbook*.pdf`, `vault_solutions/`, `state/file_manifest.json`, multimedia/comprimidos (`*.mp4`, `*.zip`, etc.), entornos Python (`.venv/`, `__pycache__/`) y secretos (`mcp_config.json`, `.env`, `*.secret`).

### Aprovisionamiento de una PC Windows Nueva
1. Instalar **Python**, **Typst**, **Git** y **Anki** (con FSRS activado).
2. Clonar el repositorio privado en `D:\Fundamentals` (o ruta equivalente configurada).
3. Configurar localmente `mcp_config.json` con credenciales OAuth propias de Google Calendar y Google Tasks (nunca copiar credenciales al repo).
4. Transferir por canal privado cifrado o unidad externa las carpetas locales excluidas de Git (`courses\*\raw\`, `vault_solutions\`, `Respaldo\`) y verificar con `python scripts\scan_changes.py`.
