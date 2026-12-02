# Portal académico — ejercicio no oficial

Aplicación independiente de demostración con datos sintéticos. No es un portal institucional ni un registro académico oficial. No utiliza fotografías personales, marcas universitarias ni credenciales.

## Ejecutar desde VS Code

1. Descomprime el ZIP y abre la carpeta `portal_academico_v2` en VS Code.
2. Abre Terminal > Nueva terminal. Utiliza Python 3.11 o 3.12, por ejemplo.
3. Crea el entorno e instala las dependencias:

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Windows (PowerShell, sin necesidad de activar el entorno):

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Abre http://localhost:8501 si el navegador no se abre automáticamente. Para detener, presiona Ctrl+C.

## Compartir la demostración en Internet

1. Crea un repositorio en GitHub y sube `app.py`, `requirements.txt`, `.streamlit/config.toml`, `.gitignore` y este README.
2. Ingresa a https://share.streamlit.io/ y conecta tu cuenta de GitHub.
3. Selecciona Create app, elige el repositorio y su rama, e indica `app.py` como archivo principal.
4. Pulsa Deploy. Cuando finalice, copia el enlace `.streamlit.app` que genere la plataforma.

El enlace localhost solo funciona en el equipo local; no es el enlace público. La publicación requiere tu cuenta y no está incluida en el ZIP.

Documentación oficial: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## Funcionalidad

- Diseño adaptable con cabecera azul y pestañas.
- Seis materias de ejemplo, notas sintéticas y resultados ponderados 30/30/40.
- Calculadora interactiva de notas hipotéticas.
- Indicadores de aprobación y promedio simple; no ponderado por créditos.
- Avisos permanentes de demostración y ausencia de validez institucional.
