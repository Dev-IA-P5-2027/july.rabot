"""Étape 6b : développement piloté par les tests (TDD).

Démarche : écrire un test, le voir échouer, écrire le minimum de code pour
le faire passer, recommencer. Les tests ci-dessous ont été écrits dans cet
ordre, avant le code de chifoumi.py.

    python -m unittest -v etape6_debug.test_chifoumi
"""

import unittest

from etape6_debug.chifoumi import coup_gagnant


class TestCoupGagnant(unittest.TestCase):
    # 1. Les trois règles du jeu.
    def test_feuille_bat_pierre(self):
        self.assertEqual(coup_gagnant("pierre"), "feuille")

    def test_ciseaux_battent_feuille(self):
        self.assertEqual(coup_gagnant("feuille"), "ciseaux")

    def test_pierre_bat_ciseaux(self):
        self.assertEqual(coup_gagnant("ciseaux"), "pierre")

    # 2. Une saisie humaine peut avoir des majuscules ou des espaces.
    def test_majuscules_et_espaces(self):
        self.assertEqual(coup_gagnant("  Pierre "), "feuille")

    # 3. Un coup inconnu doit être refusé clairement.
    def test_coup_inconnu(self):
        with self.assertRaisesRegex(ValueError, "coup inconnu"):
            coup_gagnant("lézard")


if __name__ == "__main__":
    unittest.main(verbosity=2)
