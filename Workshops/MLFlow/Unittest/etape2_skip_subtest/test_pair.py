"""Étape 2b : sous-tests avec self.subTest().

Une boucle d'assertions s'arrête au premier échec. Avec subTest, chaque valeur
est vérifiée séparément et chaque échec est signalé avec sa valeur.

    python -m unittest -v etape2_skip_subtest.test_pair
"""

import unittest

from etape2_skip_subtest.pair import est_pair


class TestEstPair(unittest.TestCase):
    def test_nombres_pairs(self):
        for nombre in [-4, -2, 0, 2, 10, 1_000_000]:
            with self.subTest(nombre=nombre):
                self.assertTrue(est_pair(nombre))

    def test_nombres_impairs(self):
        for nombre in [-3, -1, 1, 7, 999_999]:
            with self.subTest(nombre=nombre):
                self.assertFalse(est_pair(nombre))


if __name__ == "__main__":
    unittest.main(verbosity=2)
