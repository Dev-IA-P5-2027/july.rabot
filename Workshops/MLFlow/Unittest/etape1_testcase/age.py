def categorie_age(age: int) -> str:
    """Range une personne dans une catégorie selon son âge."""
    if age < 0 or age > 150:
        raise ValueError(f"âge invalide : {age}")
    if age < 12:
        return "enfant"
    if age < 18:
        return "adolescent"
    if age < 65:
        return "adulte"
    return "senior"
