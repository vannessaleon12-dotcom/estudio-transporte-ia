import pandas as pd
from analisis import classify_issue, extract_location, analyze_dataframe


def test_clasifica_tiempo_espera():
    text = "Llevo 35 minutos esperando el bus en Portal del Norte"
    assert classify_issue(text) == "Tiempo de espera"


def test_extrae_ubicacion():
    assert extract_location("Hay mucha congestion en Avenida Jim\u00e9nez") == "Avenida Jim\u00e9nez"


def test_dataframe_vacio():
    df = pd.DataFrame(columns=["texto"])
    out = analyze_dataframe(df)
    assert list(out.columns)[-3:] == ["texto_normalizado", "categoria_detectada", "ubicacion_detectada"]
