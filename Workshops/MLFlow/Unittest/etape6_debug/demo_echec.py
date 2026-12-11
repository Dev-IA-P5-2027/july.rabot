"""Lance les tests de FizzBuzz sur une version boguée, pour lire un rapport d'échec.

    python -m etape6_debug.demo_echec

Le bug : le cas « multiple de 3 » est testé avant « multiple de 15 », donc
15, 30… renvoient « fizz ». Le rapport indique le test, la valeur (grâce à
subTest) et l'écart entre attendu et obtenu. Ce fichier ne commence pas par
« test » : la découverte automatique l'ignore.
"""

import unittest

from etape6_debug.test_fizzbuzz import TestFizzBuzz


def fizzbuzz_bogue(n):
    if n % 3 == 0:
        return "fizz"
    if n % 5 == 0:
        return "buzz"
    if n % 15 == 0:
        return "fizz buzz"
    return n


class TestFizzBuzzBogue(TestFizzBuzz):
    fonction = staticmethod(fizzbuzz_bogue)


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestFizzBuzzBogue)
    unittest.TextTestRunner(verbosity=2).run(suite)
