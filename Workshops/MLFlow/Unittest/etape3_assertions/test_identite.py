"""Étape 3b : comparer des objets par leur identité.

assertEqual compare les valeurs (==) ; assertIs vérifie qu'il s'agit du même
objet en mémoire (is). assertIsNone / assertIsNotNone pour None.

    python -m unittest -v etape3_assertions.test_identite
"""

import unittest


class TestIdentite(unittest.TestCase):
    def test_meme_objet(self):
        a = [1, 2, 3]
        b = a
        self.assertIs(a, b)

    def test_valeurs_egales_objets_differents(self):
        a = [1, 2, 3]
        b = [1, 2, 3]
        self.assertEqual(a, b)
        self.assertIsNot(a, b)

    def test_none(self):
        resultat = {"cle": "valeur"}.get("absente")
        self.assertIsNone(resultat)
        self.assertIsNotNone({"cle": "valeur"}.get("cle"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
