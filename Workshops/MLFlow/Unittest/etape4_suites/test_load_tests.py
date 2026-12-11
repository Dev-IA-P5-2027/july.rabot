"""Étape 4b : choisir les tests d'un module avec load_tests().

Si un module définit load_tests(loader, standard_tests, pattern), unittest
l'appelle au lieu de prendre tous les tests du module. Ici, seuls les tests
de statistiques sont gardés : TestArithmetique est importée mais ignorée.

    python -m unittest -v etape4_suites.test_load_tests
"""

import unittest

from etape4_suites.test_calculs import TestArithmetique, TestStatistiques  # noqa: F401


def load_tests(loader, standard_tests, pattern):
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(TestStatistiques))
    return suite
