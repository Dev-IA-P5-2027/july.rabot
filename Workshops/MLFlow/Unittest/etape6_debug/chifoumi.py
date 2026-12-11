"""Pierre-feuille-ciseaux, écrit en TDD : les tests de test_chifoumi.py d'abord, le code ensuite."""

GAGNE_CONTRE = {
    "pierre": "feuille",   # la feuille enveloppe la pierre
    "feuille": "ciseaux",  # les ciseaux coupent la feuille
    "ciseaux": "pierre",   # la pierre casse les ciseaux
}


def coup_gagnant(choix: str) -> str:
    """Renvoie le coup qui bat `choix`."""
    choix = choix.strip().lower()
    if choix not in GAGNE_CONTRE:
        raise ValueError(f"coup inconnu : {choix!r} (pierre, feuille ou ciseaux)")
    return GAGNE_CONTRE[choix]
