import requests
from bs4 import BeautifulSoup
import json

kilder = ["https://recordere.dk", "https://techcrunch.com"]
emner = ["AI", "Xbox", "Sony", "Apple", "iPhone", "Samsung", "Battlefield 6", "Call of Duty", "ChatGPT", "Claude", "Gemini", "Google", "Google AI Studio", "GitHub", "Lovable", "Suno AI", "Playstation", "PS5", "PS6", "Vibe coding", "Kodning", "Fodbold", "Football", "Superliga", "FCK", "LaLiga", "Premier League", "Ballon d'Or", "Messi", "Ronaldo", "Mbappe", "Xiaomi", "Grafikkort", "RTX", "NVIDIA", "AMD", "Intel", "Computer", "Priser", "Hardware", "Processor", "Bundkort"]

nyheder_liste = []

for link in kilder:
    side = requests.get(link)
    suppe = BeautifulSoup(side.content, "html.parser")
    overskrifter = suppe.find_all(["h1", "h2", "h3"]) # Vi tager lidt flere typer overskrifter med

    for overskrift in overskrifter:
        tekst = overskrift.text.strip()
        if any(emne.lower() in tekst.lower() for emne in emner):
            # Gemmer hver nyhed som en lille pakke
            nyheder_liste.append({"kilde": link, "titel": tekst})

# Gemmer det hele i den nye json-fil
with open("nyheder.json", "w", encoding="utf-8") as f:
    json.dump(nyheder_liste, f, ensure_ascii=False, indent=4)

print(f"Færdig! Jeg fandt {len(nyheder_liste)} nyheder og gemte dem i nyheder.json")
