# Module de sauvegarde et chargement des comptes en JSON

import json
import os

CHEMIN_COMPTES = "data/comptes.json"

#  Sauvegarde les comptes du client dans un fichier JSON.
def sauvegarder(client, chemin=CHEMIN_COMPTES):

    # Crée le dossier data/ s'il n'existe pas
    os.makedirs(os.path.dirname(chemin), exist_ok=True)

    data = {
        "nom": client.nom,
        "comptes": [
            {
                "type": type(c).__name__,      # "Compte", "CompteCourant", "CompteEpargne"
                "titulaire": c.titulaire,
                "solde": c.solde,
                "devise": c.devise,
            }
            for c in client.comptes
        ]
    }

    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f" Comptes sauvegardés dans {chemin}")


def charger(chemin=CHEMIN_COMPTES):
    # Charge les comptes depuis un fichier JSON.
    # return: dictionnaire des données, ou None si le fichier n'existe pas
    if not os.path.exists(chemin):
        return None

    with open(chemin, "r", encoding="utf-8") as f:
        return json.load(f)