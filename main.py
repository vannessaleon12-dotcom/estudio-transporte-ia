from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from analisis import load_and_analyze, MODEL_NAME
from optimizacion import generate_proposals

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "datos" / "comentarios_controlados.csv"
OUT = ROOT / "resultados"
OUT.mkdir(exist_ok=True)


def save_bar(series, title, xlabel, out_path, top=None):
    s = series.copy()
    if top:
        s = s.head(top)
    fig, ax = plt.subplots(figsize=(8.3, 4.6))
    s.sort_values().plot(kind="barh", ax=ax)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("")
    ax.grid(axis="x", alpha=0.2)
    fig.tight_layout()
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


def main():
    analyzed = load_and_analyze(DATA)
    analyzed.to_csv(OUT / "analisis_mensajes.csv", index=False)

    issues = analyzed["categoria_detectada"].value_counts()
    issue_df = issues.rename_axis("problema").reset_index(name="menciones")
    issue_df["porcentaje"] = (issue_df["menciones"] / len(analyzed) * 100).round(1)
    issue_df.to_csv(OUT / "resumen_problemas.csv", index=False)

    locations = analyzed["ubicacion_detectada"].value_counts()
    loc_df = locations.rename_axis("ubicacion").reset_index(name="menciones")
    loc_df.to_csv(OUT / "resumen_ubicaciones.csv", index=False)

    periods = analyzed["franja"].value_counts()
    periods.rename_axis("franja").reset_index(name="menciones").to_csv(OUT / "resumen_franjas.csv", index=False)

    proposals = generate_proposals(analyzed, min_mentions=4)
    proposals.to_csv(OUT / "propuestas.csv", index=False)

    save_bar(issues, "Problemas identificados en la muestra controlada", "N\u00famero de mensajes", OUT / "problemas.png")
    save_bar(locations, "Ubicaciones con mayor n\u00famero de reportes", "N\u00famero de mensajes", OUT / "ubicaciones.png")

    expected_match = (analyzed["categoria_detectada"] == analyzed["categoria_esperada"]).mean() * 100
    location_match = (analyzed["ubicacion_detectada"] == analyzed["ubicacion_esperada"]).mean() * 100

    print("PROTOTIPO DE ANALISIS DE TRANSPORTE PUBLICO")
    print(f"Registros procesados: {len(analyzed)}")
    print(f"Pipeline spaCy utilizado: {MODEL_NAME}")
    print(f"Coincidencia de categoria en muestra controlada: {expected_match:.1f}%")
    print(f"Coincidencia de ubicacion en muestra controlada: {location_match:.1f}%")
    print("\nProblemas principales:")
    print(issue_df.to_string(index=False))
    print("\nPropuestas generadas:", len(proposals))
    if not proposals.empty:
        print(proposals[["ubicacion", "problema", "menciones", "prioridad"]].head(10).to_string(index=False))


if __name__ == "__main__":
    main()
