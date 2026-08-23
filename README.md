# Prototipo IA - Transporte publico en Bogota

Proyecto academico para analizar mensajes sobre transporte publico, identificar problemas recurrentes y generar propuestas de apoyo a la decision.

## Instalacion

```bash
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\Scripts\activate       # Windows
pip install -r requirements.txt
python -m spacy download es_core_news_sm
```

## Ejecucion

```bash
python main.py
pytest -q
```

## Modulo de recoleccion

`recoleccion.py` utiliza Selenium y `WebDriverWait`. La interfaz de X cambia con frecuencia y puede requerir autenticacion o ajustes del selector. Para que los resultados del informe sean reproducibles, `main.py` utiliza una muestra controlada incluida en `datos/comentarios_controlados.csv`.

## Estructura

- `recoleccion.py`: recoleccion automatizada con Selenium.
- `analisis.py`: preprocesamiento con spaCy, clasificacion por reglas y extraccion de ubicaciones.
- `optimizacion.py`: generacion de propuestas con umbrales.
- `main.py`: ejecucion, tablas y graficos.
- `tests/`: pruebas PyTest y pruebas de propiedades con Hypothesis.
