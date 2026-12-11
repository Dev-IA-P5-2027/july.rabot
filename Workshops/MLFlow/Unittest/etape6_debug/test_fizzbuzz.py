"""Étape 6a : un test qui échoue aide à trouver le bug.

La fonction testée est un attribut de classe : demo_echec.py réutilise les
mêmes tests sur une version boguée pour montrer à quoi ressemble un échec.

    python -m unittest -v etape6_debug.test_fizzbuzz   # la version correcte : tout passe
    python -m etape6_debug.demo_echec                  # la version boguée : échecs détaillés
"""

import unittest

from etape6_debug.fizzbuzz import fizzbuzz


class TestFizzBuzz(unittest.TestCase):
    fonction = staticmethod(fizzbuzz)

    def test_multiples_de_3(self):
        for n in [3, 6, 9, 99]:
            with self.subTest(n=n):
                self.assertEqual(self.fonction(n), "fizz")

    def test_multiples_de_5(self):
        for n in [5, 10, 20, 100]:
            with self.subTest(n=n):
                self.assertEqual(self.fonction(n), "buzz")

    def test_multiples_de_15(self):
        for n in [15, 30, 45, 90]:
            with self.subTest(n=n):
                self.assertEqual(self.fonction(n), "fizz buzz")

    def test_autres_nombres(self):
        for n in [1, 2, 4, 7, 98]:
            with self.subTest(n=n):
                self.assertEqual(self.fonction(n), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
