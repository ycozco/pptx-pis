# Guia de trabajo para informes `.docx`

## Objetivo

Esta carpeta queda preparada para recibir informes individuales en formato `.docx`, extraer su contenido con Python y consolidarlos en un informe grupal en Markdown.

## Estructura esperada

- `informes individuales 05 07 2026/`
- `scripts/extract_docx_text.py`
- `requirements.txt`
- `.venv/` (entorno virtual local)

Para nuevos lotes, puedes crear otra carpeta con un nombre similar, por ejemplo:

- `informes individuales 12 07 2026/`

## Preparacion del entorno

Si el entorno virtual ya existe:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Si necesitas recrearlo:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Extraer texto de documentos

Para leer todos los `.docx` de una carpeta:

```powershell
.\.venv\Scripts\python.exe .\scripts\extract_docx_text.py ".\informes individuales 05 07 2026"
```

Para leer un solo archivo:

```powershell
.\.venv\Scripts\python.exe .\scripts\extract_docx_text.py ".\informes individuales 05 07 2026\Informe_Elvis_Nifla_Zanca_05-07-2026.docx"
```

## Flujo sugerido para un nuevo informe grupal

1. Copiar los nuevos `.docx` a una carpeta de lote.
2. Ejecutar el script de extraccion para revisar el contenido.
3. Consolidar la informacion en un archivo Markdown con este formato:
   - Datos generales
   - Resumen de actividades
   - Productos de trabajos generados
   - Logros y valor agregado
   - Impedimentos / Riesgos
   - Proximos pasos
   - Anexos
4. Guardar el archivo con una fecha clara, por ejemplo `informe grupal 06-07-2026.md`.
5. Revisar cambios con Git y sincronizar con GitHub.

## Sincronizacion con GitHub

Inicializacion del repo:

```powershell
git init
git remote add origin https://github.com/ycozco/pptx-pis.git
git branch -M main
git add .
git commit -m "docs: agrega informe grupal y flujo de trabajo"
git push -u origin main
```

Para siguientes actualizaciones:

```powershell
git add .
git commit -m "docs: actualiza informes"
git push
```

## Nota

El archivo grupal puede usar como fecha de emision el dia de consolidacion, aunque los informes individuales pertenezcan al dia anterior. Si eso ocurre, conviene indicarlo explicitamente en la seccion de datos generales.
