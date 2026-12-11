import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Employe:
    nom: str
    age: int
    poste: str
    salaire: float


def lire_employes(chemin: Path) -> list[Employe]:
    with open(chemin, newline="", encoding="utf-8") as f:
        return [
            Employe(ligne["nom"], int(ligne["age"]), ligne["poste"], float(ligne["salaire"]))
            for ligne in csv.DictReader(f)
        ]


def masse_salariale(employes: list[Employe]) -> float:
    return sum(e.salaire for e in employes)


def par_poste(employes: list[Employe], poste: str) -> list[Employe]:
    return [e for e in employes if e.poste == poste]
