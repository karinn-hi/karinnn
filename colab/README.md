# Proyecto IA en Google Colab

Este repositorio contiene todo lo necesario para probar una IA usando modelos de Hugging Face en Google Colab.

## Estructura de carpetas
- modelo/: Archivos y modelos descargados
- notebooks/: Notebooks de Colab
- scripts/: Scripts auxiliares
- data/: Datos de prueba

## Uso rápido en Colab
1. Clona el repositorio en Colab:
   ```python
   !git clone https://github.com/usuario/nombre-repo.git
   ```
2. Instala dependencias:
   ```python
   !pip install transformers torch --quiet
   ```
3. Ejecuta el notebook principal en notebooks/

## Selección y descarga del modelo

Puedes usar el modelo por defecto del script (`distilbert-base-uncased` para análisis de sentimientos) o cambiarlo por cualquier otro de Hugging Face.

### Opción 1: Descarga automática
El script descargará el modelo automáticamente la primera vez que lo ejecutes. Solo debes modificar el nombre del modelo en el código si quieres usar otro.

Ejemplo en `webui.py`:
```python
classifier = pipeline("sentiment-analysis", model="distilbert-base-uncased")
```

Para otros modelos, consulta: https://huggingface.co/models

### Opción 2: Descarga manual
1. Ve al modelo que te interesa en Hugging Face (por ejemplo: https://huggingface.co/distilbert-base-uncased).
2. Descarga los archivos del modelo (puedes usar el botón "Download" o `git lfs clone`).
3. Coloca los archivos descargados en la carpeta `modelo/`.
4. Modifica el script para cargar el modelo desde la carpeta local:
```python
classifier = pipeline("sentiment-analysis", model="./modelo/distilbert-base-uncased")
```

---

Si tienes dudas sobre cómo descargar modelos manualmente, revisa la documentación oficial de Hugging Face: https://huggingface.co/docs/transformers/model_sharing

## Más información
Agrega aquí instrucciones adicionales según avances.
