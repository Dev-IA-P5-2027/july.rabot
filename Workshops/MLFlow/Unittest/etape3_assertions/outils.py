"""Petites fonctions et classes testées à l'étape 3."""

import math


def est_premier(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))


def premiers_jusqua(limite: int) -> list[int]:
    return [n for n in range(limite + 1) if est_premier(n)]


def moyenne(valeurs: list[float]) -> float:
    if not valeurs:
        raise ValueError("impossible de calculer la moyenne d'une liste vide")
    return sum(valeurs) / len(valeurs)


def racine_carree(x: float) -> float:
    if x < 0:
        raise ValueError(f"pas de racine carrée réelle pour {x}")
    return math.sqrt(x)


def compter_mots(texte: str) -> dict[str, int]:
    compte: dict[str, int] = {}
    for mot in texte.lower().split():
        compte[mot] = compte.get(mot, 0) + 1
    return compte


class Vehicule:
    def __init__(self, marque: str):
        self.marque = marque


class Voiture(Vehicule):
    roues = 4


class Camion(Vehicule):
    roues = 6


def fabriquer_vehicule(genre: str, marque: str) -> Vehicule:
    genres = {"voiture": Voiture, "camion": Camion}
    if genre not in genres:
        raise KeyError(f"genre de véhicule inconnu : {genre}")
    return genres[genre](marque)
