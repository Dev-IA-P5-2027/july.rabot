"""Code qui dépend de l'extérieur (la date du jour, le réseau) : difficile à tester tel quel."""

import json
from datetime import date
from urllib.request import urlopen


def est_week_end() -> bool:
    return date.today().weekday() >= 5  # 5 = samedi, 6 = dimanche


def message_du_jour() -> str:
    return "Bon week-end !" if est_week_end() else "Bonne journée de travail !"


def jours_feries(annee: int) -> list[str]:
    """Interroge l'API publique des jours fériés français et renvoie leurs noms."""
    with urlopen(f"https://calendrier.api.gouv.fr/jours-feries/metropole/{annee}.json", timeout=10) as reponse:
        return list(json.load(reponse).values())
