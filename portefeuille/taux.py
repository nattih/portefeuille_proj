# Module de conversion entre devises via API, avec taux de secours

import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
URL_BASE = os.getenv("API_URL")   # dans .env

# Chemin du fichier de secours
CHEMIN_SECOURS = "data/taux_secours.json"

def charger_taux_secours():
    # Charge les taux de secours depuis le fichier JSON.
    try:
        with open(CHEMIN_SECOURS, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}   # pas de fichier = pas de secours


def obtenir_taux(devise_source, devise_cible):

    # Récupère le taux devise_source -> devise_cible.
    # En cas d'échec réseau, utilise le taux de secours.
    
    url = f"{URL_BASE}/{devise_source}"

    try:
        reponse = requests.get(url, timeout=5)
        reponse.raise_for_status()
        data = reponse.json()

        if data.get("result") != "success":
            raise ValueError("L'API a renvoyé une erreur")

        if devise_cible not in data["rates"]:
            raise ValueError(f"Devise inconnue : {devise_cible}")

        return data["rates"][devise_cible]

    except (requests.RequestException, ValueError) as e:
        print(f"API indisponible ({e}) : taux de secours utilisé")
        secours = charger_taux_secours()

        if devise_source in secours and devise_cible in secours[devise_source]:
            return secours[devise_source][devise_cible]

        raise ValueError(f"Pas de taux de secours pour {devise_source} → {devise_cible}")


def convertir(montant, devise_source, devise_cible):
    #Convertit un montant d'une devise vers une autre.
    if devise_source == devise_cible:
        return montant
    taux = obtenir_taux(devise_source, devise_cible)
    return montant * taux