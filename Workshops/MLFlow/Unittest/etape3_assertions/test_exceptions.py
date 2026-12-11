"""Étape 3e : vérifier qu'une exception est levée.

- assertRaises en gestionnaire de contexte (with), le plus lisible ;
- assertRaises en appel direct (fonction + arguments) ;
- assertRaisesRegex pour vérifier aussi le message.

    python -m unittest -v etape3_assertions.test_exceptions
"""

import unittest

from etape1_testcase.age import categorie_age
from etape3_assertions.outils import fabriquer_vehicule, moyenne, racine_carree


class TestExceptions(unittest.TestCase):
    def test_racine_d_un_negatif(self):
        with self.assertRaises(ValueError):
            racine_carree(-1)

    def test_moyenne_vide_appel_direct(self):
        self.assertRaises(ValueError, moyenne, [])

    def test_message_de_l_exception(self):
        with self.assertRaisesRegex(ValueError, "liste vide"):
            moyenne([])

    def test_inspecter_l_exception(self):
        with self.assertRaises(KeyError) as contexte:
            fabriquer_vehicule("avion", "Airbus")
        self.assertIn("avion", str(contexte.exception))

    def test_age_invalide(self):
        for age in [-1, 151]:
            with self.subTest(age=age), self.assertRaises(ValueError):
                categorie_age(age)


if __name__ == "__main__":
    unittest.main(verbosity=2)
