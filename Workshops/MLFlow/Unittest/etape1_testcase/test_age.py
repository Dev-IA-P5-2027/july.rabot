"""Étape 1 : créer des cas de test avec unittest.TestCase.

- Une classe qui hérite de TestCase regroupe des tests.
- Chaque méthode dont le nom commence par « test » est un test.
- Les méthodes assert* vérifient le résultat.

    python -m unittest -v etape1_testcase.test_age
"""

import unittest

from etape1_testcase.age import categorie_age


class TestCategorieAge(unittest.TestCase):
    def test_enfant(self):
        self.assertEqual(categorie_age(5), "enfant")

    def test_adolescent(self):
        self.assertEqual(categorie_age(15), "adolescent")

    def test_adulte(self):
        self.assertEqual(categorie_age(40), "adulte")

    def test_senior(self):
        self.assertEqual(categorie_age(80), "senior")

    # Les bornes sont l'endroit où se cachent la plupart des erreurs.
    def test_bornes_enfant_adolescent(self):
        self.assertEqual(categorie_age(11), "enfant")
        self.assertEqual(categorie_age(12), "adolescent")

    def test_bornes_adolescent_adulte(self):
        self.assertEqual(categorie_age(17), "adolescent")
        self.assertEqual(categorie_age(18), "adulte")

    def test_bornes_adulte_senior(self):
        self.assertEqual(categorie_age(64), "adulte")
        self.assertEqual(categorie_age(65), "senior")

    def test_bornes_extremes(self):
        self.assertEqual(categorie_age(0), "enfant")
        self.assertEqual(categorie_age(150), "senior")


if __name__ == "__main__":
    unittest.main(verbosity=2)
