import pytest
hypothesis = pytest.importorskip("hypothesis")
from hypothesis import given, strategies as st
from analisis import classify_issue, extract_location

ALLOWED = {
    "Tiempo de espera", "Congesti\u00f3n", "Baja frecuencia", "Retrasos", "Seguridad",
    "Informaci\u00f3n", "Estado del veh\u00edculo", "Otro / no clasificado",
}


@given(st.text(max_size=300))
def test_clasificacion_no_falla_con_texto_arbitrario(text):
    assert classify_issue(text) in ALLOWED


@given(st.text(max_size=300))
def test_extraccion_ubicacion_siempre_retorna_texto(text):
    assert isinstance(extract_location(text), str)
