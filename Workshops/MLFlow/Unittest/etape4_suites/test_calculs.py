"""Étape 4a : regrouper des tests dans une TestSuite.

Lancé directement, ce fichier n'exécute pas tous les tests : il construit
sa propre suite et la confie à un TextTestRunner.

    python -m etape4_suites.test_calculs          # la suite choisie ci-dessous
    python -m unittest -v etape4_suites.test_calculs   # tous les tests du fichier
"""

import unittest

from etape4_suites.calculs import (
    addition,
    division,
    ecart_type,
    moyenne,
    multiplication,
    soustraction,
)


class TestArithmetique(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(addition(2, 3), 5)

    def test_soustraction(self):
        self.assertEqual(soustraction(2, 3), -1)

    def test_multiplication(self):
        self.assertEqual(multiplication(2, 3), 6)

    def test_division(self):
        self.assertEqual(division(6, 3), 2)

    def test_division_par_zero(self):
        with self.assertRaises(ZeroDivisionError):
            division(1, 0)


class TestStatistiques(unittest.TestCase):
    def test_moyenne(self):
        self.assertEqual(moyenne([1, 2, 3, 4]), 2.5)

    def test_ecart_type(self):
        self.assertAlmostEqual(ecart_type([2, 4, 4, 4, 5, 5, 7, 9]), 2.0)


def suite_construite_a_la_main():
    """TestSuite() puis addTest (un test) et addTests (plusieurs)."""
    suite = unittest.TestSuite()
    suite.addTest(TestArithmetique("test_addition"))
    suite.addTests([
        TestArithmetique("test_division"),
        TestArithmetique("test_division_par_zero"),
    ])
    return suite


def suite_complete():
    """Un TestLoader charge toutes les méthodes test* d'une classe."""
    chargeur = unittest.TestLoader()
    suite = unittest.TestSuite()
    suite.addTests(chargeur.loadTestsFromTestCase(TestArithmetique))
    suite.addTests(chargeur.loadTestsFromTestCase(TestStatistiques))
    return suite


if __name__ == "__main__":
    lanceur = unittest.TextTestRunner(verbosity=2)
    print("--- suite construite à la main (3 tests) ---")
    lanceur.run(suite_construite_a_la_main())
    print("--- suite complète (7 tests) ---")
    lanceur.run(suite_complete())
