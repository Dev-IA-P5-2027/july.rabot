"""Étape 3c : comparer des collections et tester l'appartenance.

assertListEqual, assertTupleEqual, assertSetEqual, assertDictEqual,
assertCountEqual (mêmes éléments, ordre indifférent), assertIn / assertNotIn.

    python -m unittest -v etape3_assertions.test_collections
"""

import unittest

from etape3_assertions.outils import compter_mots, premiers_jusqua


class TestCollections(unittest.TestCase):
    def test_liste(self):
        self.assertListEqual(premiers_jusqua(20), [2, 3, 5, 7, 11, 13, 17, 19])

    def test_tuple(self):
        self.assertTupleEqual(tuple(premiers_jusqua(5)), (2, 3, 5))

    def test_ensemble(self):
        self.assertSetEqual(set(premiers_jusqua(10)), {7, 5, 3, 2})

    def test_dictionnaire(self):
        self.assertDictEqual(compter_mots("le chat et le chien"), {"le": 2, "chat": 1, "et": 1, "chien": 1})

    def test_memes_elements_dans_n_importe_quel_ordre(self):
        self.assertCountEqual(premiers_jusqua(10), [7, 2, 5, 3])


class TestAppartenance(unittest.TestCase):
    def test_dans(self):
        self.assertIn(97, premiers_jusqua(100))
        self.assertIn("chat", compter_mots("Le Chat"))

    def test_pas_dans(self):
        self.assertNotIn(91, premiers_jusqua(100))  # 91 = 7 × 13


if __name__ == "__main__":
    unittest.main(verbosity=2)
