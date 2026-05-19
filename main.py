from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import pandas as pd

app = FastAPI()

# Sag FastAPI, wo deine HTML-Dateien liegen
templates = Jinja2Templates(directory="templates")


# NEU: Diese Route liefert jetzt die fertige HTML-Seite inklusive Grafik aus!
@app.get("/", response_class=HTMLResponse)
def zeige_grafik_seite(request: Request):
    try:
        df = pd.read_csv("chefkoch_trends.csv").head(5)

        # Wir trennen die Spalten in Listen auf, damit JavaScript sie versteht
        namen_liste = df["Titel"].tolist()
        stimmen_liste = df["Anzahl_Bewertungen"].tolist()

        # Wir übergeben die Daten an das HTML-Template
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "rezepte_namen": namen_liste,
                "rezepte_stimmen": stimmen_liste,
            },
        )
    except FileNotFoundError:
        return "<h1>Fehler: Keine CSV-Daten gefunden. Bitte starte 'analyse.py'!</h1>"


# Deine bestehende JSON-Schnittstelle bleibt unter /api/trends erreichbar
@app.get("/api/trends")
def hole_aktuelle_trends():
    try:
        df = pd.read_csv("chefkoch_trends.csv")
        return {
            "ergebnis": "Erfolg",
            "anzahl_analysiert": len(df),
            "top_trends": df.head(5).to_dict(orient="records"),
        }
    except FileNotFoundError:
        return {"fehler": "Keine Trenddaten gefunden."}