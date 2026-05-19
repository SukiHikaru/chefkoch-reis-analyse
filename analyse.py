import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

from fastapi import FastAPI



suchbegriff = "Reis"
# OPTION 1: Wir suchen nach ALLEM (""), sortieren aber nach den meisten Bewertungen
# OPTION 2: Der direkte Endpunkt für die am besten bewerteten Rezepte
api_url = f"https://api.chefkoch.de/v2/recipes?search={suchbegriff}&limit=100"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
response = requests.get(url=api_url, headers=headers)

if response.status_code == 200:
    daten = response.json()

    rezepte = daten.get("results", [])
    #pprint.pprint(rezepte)
    rezept_liste = []

    for r in rezepte:
       
        recipe_object = r.get("recipe", {})
        titel = recipe_object.get("title")
      
        rating_meta = recipe_object.get("rating", {})
        bewertung  = recipe_object.get("rating")
        stimmen = rating_meta.get('numVotes', 0)
        dauer = recipe_object.get('preparationTime', 0)           
        schwierigkeit = recipe_object.get('difficulty', 1)

        rezept_liste.append({
            "Titel": titel,
            "Bewertung_Sterne": bewertung,
            "Anzahl_Bewertungen": stimmen,
            "Dauer_Minuten": dauer,
            "Schwierigkeit": schwierigkeit
        })
    #In Pandas DataFrame konvertieren
    df = pd.DataFrame(rezept_liste)
    # Nach trend sortieren 
    df_trends = df.sort_values(by="Anzahl_Bewertungen", ascending=False)

    df_trends.to_csv('chefkoch_trends.csv', index=False)

else:
    print(f"API-Fehler: Status Code {response.status_code}")
    
    
