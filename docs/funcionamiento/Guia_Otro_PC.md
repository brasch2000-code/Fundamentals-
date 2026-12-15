# Funcionamiento Multi-PC — Guía de Uso desde Otro PC

> **Propósito:** Explicar exactamente qué debes configurar y ejecutar en tu segundo PC (Windows) para estudiar, actualizar `04_error_log.md` o correr rutinas del sistema manteniendo ambos computadores sincronizados sin duplicados ni conflictos.

---

## 1. Qué Sincroniza por GitHub vs. Qué Queda Local

El repositorio privado (`https://github.com/brasch2000-code/Fundamentals-.git`) sincroniza automáticamente toda la capa liviana de estudio, estado y operación. Los archivos pesados de referencia (`raw\`, `Respaldo\`, `vault_solutions\`) y tus credenciales personales quedan fuera por `.gitignore`:

| Carpeta / Archivo | Sincronizado en GitHub | Uso en el Otro PC |
| :--- | :---: | :--- |
| `courses\<SIGLA>\output_pdf\` | **Sí** | Todos tus PDFs de estudio: Perfil del Profesor, Cuadernillos, Hints, Sets Intercalados, Guías 80/20 y Simulacros. |
| `courses\<SIGLA>\workspace\` | **Sí** | Fuentes editables, `04_error_log.md` (tu bitácora de errores) y `06_anki_staging.tsv` (lotes Anki). |
| `docs\output_pdf\` y `docs\funcionamiento\` | **Sí** | Manual Operativo del Sistema y esta guía en PDF/Markdown. |
| `state\` (`semester_state.json`, `wbs_backlog.json`) y `logs\` | **Sí** | Estado de avance dual (`Teoría`/`Ejercicios`), hitos, telemetría y postmortems. |
| `.agents\` y `scripts\` | **Sí** | Skills (`/daily-replan`, `/weekly-audit`, etc.), hooks de gobernanza y compilador Typst. |
| `courses\<SIGLA>\raw\` y `vault_solutions\` | **No** (`.gitignore`) | Videos y PDFs pesados originales (~2.2 GB). Solo necesitas copiar aparte `FE_Handbook_10-1_Version_ECF.pdf` (~4 MB) si quieres tenerlo en el otro PC. |
| `Respaldo\` | **No** (`.gitignore`) | Respaldo histórico crudo (~2.8 GB); no se necesita en el segundo PC. |
| `~/.gemini/config/mcp_config.json` | **No** (secreto local) | Credenciales OAuth de Google Calendar/Tasks. Solo se copia manualmente si vas a ejecutar agentes MCP desde el otro PC. |

---

## 2. Dos Modos de Uso en el Otro PC

### Modo A — Solo estudiar y registrar avance / Error Log (Mínimo)
Ideal si en el otro PC solo quieres leer tus PDFs de estudio, anotar fallos en `04_error_log.md` o importar tarjetas a Anki:
- **Software requerido:**
  1. **Git for Windows** (incluye Git Credential Manager para autenticarse en GitHub una sola vez).
  2. Lector de PDF (navegador o SumatraPDF/Edge).
  3. **Anki** *(opcional)*: inicia sesión con la misma cuenta **AnkiWeb** para sincronizar tu progreso FSRS-6 automáticamente entre PCs sin mover archivos a mano.

### Modo B — Operación completa con Antigravity (Calendar/Tasks + PDFs)
Si además quieres ejecutar `/daily-replan`, `/weekly-audit` o compilar nuevos PDFs desde el otro PC:
- Todo lo del **Modo A**, más:
  1. **Python 3.14+** y **Typst** (`python -m pip install typst` y `pytest`).
  2. **Google Antigravity 2.0** con copia privada de `C:\Users\<TU_USUARIO>\.gemini\config\mcp_config.json` (transferida por canal privado, nunca por Git).

> **¿Necesito Antigravity en el otro PC para el cierre diario y los domingos?**
> - **Si solo estudias allá (Modo A):** No hace falta instalarlo. Haz `git pull --rebase` al llegar, anota tus fallos en `04_error_log.md` si corresponde, ejecuta `git push` al terminar y corre el cierre diario o la auditoría del domingo cuando vuelvas al PC principal.
> - **Si quieres hacer cierres y auditorías allá (Modo B):** Sí necesitas Antigravity + Python + Typst + autenticar Google Calendar/Tasks una sola vez (o copiar `mcp_config.json`), pero **no tienes que reconfigurar reglas ni skills**: todo `.agents\`, `AGENTS.md`, `state\` y `docs\` se sincroniza automático vía GitHub. Consulta además `Rutina_Diaria_y_Semanal.pdf`.

---

## 3. Instalación Única en el Otro PC (Windows PowerShell)

1. Abre PowerShell en la carpeta donde quieras guardar el proyecto (idealmente `D:\Fundamentals` para mantener rutas idénticas):
   ```powershell
   git clone https://github.com/brasch2000-code/Fundamentals-.git D:\Fundamentals
   cd D:\Fundamentals
   ```
   *(La primera vez, Git Credential Manager abrirá ventana para iniciar sesión en GitHub con tu cuenta `brasch2000-code`.)*
2. Configura tu identidad Git en ese equipo (una sola vez):
   ```powershell
   git config user.name "AcademicOps"
   git config user.email "brasch2000@gmail.com"
   ```
3. *(Opcional recomendado para ECF)* Copia manualmente desde un pendrive o Google Drive privado el archivo `FE_Handbook_10-1_Version_ECF.pdf` hacia:
   ```text
   D:\Fundamentals\courses\FUNDAMENTALS\raw\actual\
     00_Info_Examen_y_Handbooks\Handbooks\FE_Handbook_10-1_Version_ECF.pdf
   ```

---

## 4. Rutina Exacta Cada Vez que Usas el Otro PC

### Al llegar a estudiar (Inicio de sesión)
Siempre actualiza antes de abrir o editar cualquier archivo:
```powershell
cd D:\Fundamentals
git pull --rebase
```
- Abre los PDFs en `D:\Fundamentals\courses\FUNDAMENTALS\output_pdf\`.
- Si vas a importar tarjetas generadas, abre Anki → `File > Import` sobre `D:\Fundamentals\courses\FUNDAMENTALS\workspace\06_anki_staging.tsv` al mazo `AcademicOps::FUNDAMENTALS`.

### Al terminar (Si editaste `04_error_log.md`, `state\` o generaste algo)
Nunca dejes cambios locales sin subir al cerrar la sesión; así el otro PC los recibe limpios al instante:
```powershell
cd D:\Fundamentals
git status
git add -A
git commit -m "chore(study): actualizacion desde segundo PC YYYY-MM-DD"
git push
```
*(Si usas Antigravity en ese PC, el agente ejecutará `git commit` + `git push` automáticamente cada vez que cree o modifique archivos versionados.)*

---

## 5. Reglas Anti-Conflicto Entre Ambos PCs

1. **Regla de oro:** Siempre haz `git push` antes de apagar o dejar un PC, y siempre haz `git pull --rebase` antes de empezar en el otro.
2. **Nunca edites PDFs binarios a mano:** los archivos de `output_pdf\` se regeneran desde Markdown/Typst. Si haces anotaciones sobre el PDF en el otro PC, guarda tu copia anotada fuera del repo o regístrala en `04_error_log.md`.
3. **Si aparece un conflicto al hacer `git pull --rebase`:**
   - No uses `git push --force`.
   - En `04_error_log.md`, conserva ambos bloques (`ERR-...`) y luego ejecuta `git add courses\FUNDAMENTALS\workspace\04_error_log.md` seguido de `git rebase --continue`.
   - Si el conflicto ocurre en `state\semester_state.json` o `state\wbs_backlog.json`, ejecuta `git rebase --abort`, revisa qué PC tiene el estado más reciente y pide a Antigravity reconciliarlo contra Calendar/Tasks.
