from __future__ import annotations
import pandas as pd

ACTIONS = {
    "Tiempo de espera": "Revisar tiempos programados y ajustar la oferta en la franja con mayor reporte.",
    "Congesti\u00f3n": "Reforzar gesti\u00f3n de filas, accesos y despacho; evaluar servicios de apoyo en hora pico.",
    "Baja frecuencia": "Analizar intervalos y aumentar frecuencia si los datos operacionales confirman la demanda.",
    "Retrasos": "Contrastar con tiempos reales de operaci\u00f3n y revisar causas recurrentes del retraso.",
    "Seguridad": "Priorizar verificaci\u00f3n con el equipo de seguridad y reforzar presencia en la franja reportada.",
    "Informaci\u00f3n": "Actualizar se\u00f1alizaci\u00f3n, pantallas y canales digitales con informaci\u00f3n verificable.",
    "Estado del veh\u00edculo": "Escalar a mantenimiento preventivo y verificar el estado de la flota asociada.",
}


def generate_proposals(df: pd.DataFrame, min_mentions: int = 4) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(columns=["ubicacion", "problema", "menciones", "franja_prioritaria", "prioridad", "propuesta"])
    valid = df[df["categoria_detectada"] != "Otro / no clasificado"].copy()
    grouped = valid.groupby(["ubicacion_detectada", "categoria_detectada"]).size().reset_index(name="menciones")
    grouped = grouped[grouped["menciones"] >= min_mentions].copy()
    rows = []
    for _, row in grouped.iterrows():
        loc = row["ubicacion_detectada"]
        issue = row["categoria_detectada"]
        subset = valid[(valid["ubicacion_detectada"] == loc) & (valid["categoria_detectada"] == issue)]
        if "franja" in subset.columns and not subset.empty:
            period = subset["franja"].value_counts().idxmax()
        else:
            period = "Por determinar"
        mentions = int(row["menciones"])
        priority = "Alta" if mentions >= 6 else "Media"
        rows.append({
            "ubicacion": loc,
            "problema": issue,
            "menciones": mentions,
            "franja_prioritaria": period,
            "prioridad": priority,
            "propuesta": ACTIONS.get(issue, "Revisar el caso con datos operacionales antes de tomar una decisi\u00f3n."),
        })
    return pd.DataFrame(rows).sort_values(["menciones", "ubicacion"], ascending=[False, True]).reset_index(drop=True)
