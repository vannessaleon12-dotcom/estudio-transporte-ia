import pandas as pd
from optimizacion import generate_proposals


def test_genera_propuesta_con_umbral():
    df = pd.DataFrame({
        "categoria_detectada": ["Congesti\u00f3n"] * 5,
        "ubicacion_detectada": ["Ricaurte"] * 5,
        "franja": ["hora pico de la tarde"] * 5,
    })
    out = generate_proposals(df, min_mentions=4)
    assert len(out) == 1
    assert out.iloc[0]["prioridad"] == "Media"
