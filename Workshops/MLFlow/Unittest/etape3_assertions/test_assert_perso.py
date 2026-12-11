"""Étape 3f : écrire ses propres méthodes d'assertion.

Quand la même vérification revient souvent, on la range dans une classe
(un « mixin ») que les classes de test héritent avec TestCase. En cas
d'échec, self.fail() donne un message clair.

    python -m unittest -v etape3_assertions.test_assert_perso
"""

import unittest

from etape3_assertions.outils import est_premier, premiers_jusqua


class AssertionsNombres:
    def assertPremier(self, n):
        if not est_premier(n):
            self.fail(f"{n} n'est pas premier")

    def assertListeCroissante(self, valeurs):
        for avant, apres in zip(valeurs, valeurs[1:]):
            if avant >= apres:
                self.fail(f"liste non strictement croissante : {avant} puis {apres}")


class TestPremiers(AssertionsNombres, unittest.TestCase):
    def test_tous_premiers(self):
        for n in premiers_jusqua(50):
            with self.subTest(n=n):
                self.assertPremier(n)

    def test_ordre_croissant(self):
        self.assertListeCroissante(premiers_jusqua(100))


if __name__ == "__main__":
    unittest.main(verbosity=2)
