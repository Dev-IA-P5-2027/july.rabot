"""Étape 5a : fixtures par test avec setUp() et tearDown().

setUp() s'exécute avant CHAQUE test, tearDown() après : chaque test part
d'une pile neuve et ne dépend pas des autres.

    python -m unittest -v etape5_fixtures.test_pile
"""

import unittest

from etape5_fixtures.pile import Pile


class TestPile(unittest.TestCase):
    def setUp(self):
        self.pile = Pile()
        self.pile.empiler(1)
        self.pile.empiler(2)

    def tearDown(self):
        # Rien à libérer pour une pile ; on vide quand même pour l'exemple.
        self.pile = None

    def test_longueur(self):
        self.assertEqual(len(self.pile), 2)

    def test_depiler_rend_le_dernier(self):
        self.assertEqual(self.pile.depiler(), 2)
        self.assertEqual(len(self.pile), 1)

    def test_sommet_ne_retire_pas(self):
        self.assertEqual(self.pile.sommet(), 2)
        self.assertEqual(len(self.pile), 2)

    def test_empiler(self):
        self.pile.empiler(3)
        self.assertEqual(self.pile.sommet(), 3)

    def test_pile_videe(self):
        self.pile.depiler()
        self.pile.depiler()
        self.assertTrue(self.pile.est_vide())
        with self.assertRaises(IndexError):
            self.pile.depiler()


if __name__ == "__main__":
    unittest.main(verbosity=2)
