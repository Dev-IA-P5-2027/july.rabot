"""Étape 2a : ignorer des tests.

- @skip : toujours ignoré.
- @skipIf / @skipUnless : ignoré selon une condition (système, version…).
- self.skipTest() : décider de l'ignorer pendant le test.
- @expectedFailure : on sait que le test échoue ; il ne compte pas comme une erreur.

    python -m unittest -v etape2_skip_subtest.test_skip
"""

import sys
import unittest


class TestSkip(unittest.TestCase):
    @unittest.skip("démonstration : ce test est toujours ignoré")
    def test_toujours_ignore(self):
        self.fail("ne devrait jamais s'exécuter")

    @unittest.skipIf(sys.version_info < (3, 12), "nécessite Python 3.12 ou plus")
    def test_python_recent(self):
        self.assertGreaterEqual(sys.version_info[:2], (3, 12))

    @unittest.skipUnless(sys.platform.startswith("win"), "uniquement sous Windows")
    def test_windows(self):
        self.assertTrue(sys.platform.startswith("win"))

    @unittest.skipUnless(sys.platform.startswith("linux"), "uniquement sous Linux")
    def test_linux(self):
        self.assertTrue(sys.platform.startswith("linux"))

    def test_ignore_en_cours_de_route(self):
        try:
            import numpy  # noqa: F401
        except ImportError:
            self.skipTest("numpy n'est pas installé")
        self.assertTrue(True)

    @unittest.expectedFailure
    def test_echec_attendu(self):
        # Les nombres à virgule ne sont pas exacts en binaire : 0.1 + 0.2 vaut 0.30000000000000004.
        self.assertEqual(0.1 + 0.2, 0.3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
