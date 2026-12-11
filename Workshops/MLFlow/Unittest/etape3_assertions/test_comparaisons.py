"""Étape 3a : comparer des valeurs.

assertEqual / assertNotEqual, assertTrue / assertFalse,
assertAlmostEqual (nombres à virgule), assertGreater, assertLess…

    python -m unittest -v etape3_assertions.test_comparaisons
"""

import unittest

from etape3_assertions.outils import est_premier, moyenne


class TestComparaisons(unittest.TestCase):
    def test_egalite(self):
        self.assertEqual(moyenne([2, 4, 6]), 4)
        self.assertNotEqual(moyenne([2, 4, 6]), 5)

    def test_vrai_faux(self):
        self.assertTrue(est_premier(13))
        self.assertFalse(est_premier(15))

    def test_nombres_a_virgule(self):
        # assertEqual échouerait : 0.1 + 0.2 n'est pas exactement 0.3.
        self.assertAlmostEqual(moyenne([0.1, 0.2]), 0.15)
        self.assertAlmostEqual(moyenne([1, 2]), 1.5, places=7)

    def test_ordre(self):
        self.assertGreater(moyenne([10, 20]), 10)
        self.assertGreaterEqual(moyenne([10, 10]), 10)
        self.assertLess(moyenne([1, 2]), 2)
        self.assertLessEqual(moyenne([2, 2]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
