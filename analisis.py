from __future__ import annotations
import re
import unicodedata
from pathlib import Path
import pandas as pd
import spacy
from spacy.matcher import PhraseMatcher

LOCATIONS = [
    "Portal del Norte", "Portal de las Am\u00e9ricas", "Portal 80", "Ricaurte",
    "Avenida Jim\u00e9nez", "Banderas", "Calle 100", "Tunal", "Universidades",
]

KEYWORDS = {
    "Tiempo de espera": ["esperando", "tiempo de espera", "la espera", "minutos y el servicio no llega"],
    "Congesti\u00f3n": ["congestion", "aglomeracion", "demasiado lleno", "filas", "colapsado"],
    "Baja frecuencia": ["pocos buses", "frecuencia", "mas buses", "intervalo entre buses"],
    "Retrasos": ["retraso", "retrasos", "llegando tarde", "servicio viene demorado"],
    "Seguridad": ["inseguridad", "robo", "seguridad", "peligrosa", "vigilancia"],
    "Informaci\u00f3n": ["informacion", "pantalla", "avisos", "orientacion", "ruta no aparece"],
    "Estado del veh\u00edculo": ["mal estado", "mantenimiento", "vehiculo", "sucio", "puerta fallando", "estado del bus"],
}


def strip_accents(text: str) -> str:
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def build_nlp():
    try:
        nlp = spacy.load("es_core_news_sm")
        model_name = "es_core_news_sm"
    except OSError:
        nlp = spacy.blank("es")
        model_name = "spacy.blank('es') - modo de respaldo"
    if "sentencizer" not in nlp.pipe_names:
        nlp.add_pipe("sentencizer")
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    matcher.add("LOC", [nlp.make_doc(x) for x in LOCATIONS])
    return nlp, matcher, model_name


NLP, LOCATION_MATCHER, MODEL_NAME = build_nlp()


def preprocess_text(text: str) -> str:
    text = re.sub(r"https?://\\S+", " ", str(text))
    doc = NLP(text.lower())
    tokens = []
    for t in doc:
        if t.is_space or t.is_punct:
            continue
        lemma = t.lemma_.strip() if t.lemma_ else t.text
        tokens.append(lemma)
    return " ".join(tokens)


def classify_issue(text: str) -> str:
    norm = strip_accents(str(text).lower())
    scores = {}
    for category, words in KEYWORDS.items():
        scores[category] = sum(1 for w in words if strip_accents(w.lower()) in norm)
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "Otro / no clasificado"


def extract_location(text: str) -> str:
    doc = NLP(str(text))
    matches = LOCATION_MATCHER(doc)
    if matches:
        match_id, start, end = matches[0]
        return doc[start:end].text
    norm = strip_accents(str(text).lower())
    for loc in LOCATIONS:
        if strip_accents(loc.lower()) in norm:
            return loc
    return "Sin ubicaci\u00f3n"


def analyze_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if out.empty:
        out["texto_normalizado"] = []
        out["categoria_detectada"] = []
        out["ubicacion_detectada"] = []
        return out
    out["texto_normalizado"] = out["texto"].astype(str).map(preprocess_text)
    out["categoria_detectada"] = out["texto"].astype(str).map(classify_issue)
    out["ubicacion_detectada"] = out["texto"].astype(str).map(extract_location)
    return out


def load_and_analyze(csv_path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    return analyze_dataframe(df)
