"""Étape 3d : vérifier le type d'un objet.

assertIsInstance accepte aussi les classes parentes ; assertNotIsInstance.

    python -m unittest -v etape3_assertions.test_types
"""

import unittest

from etape3_assertions.outils import Camion, Vehicule, Voiture, fabriquer_vehicule


class TestFabriqueVehicule(unittest.TestCase):
    def test_voiture(self):
        v = fabriquer_vehicule("voiture", "Renault")
        self.assertIsInstance(v, Voiture)
        self.assertIsInstance(v, Vehicule)  # Voiture hérite de Vehicule
        self.assertNotIsInstance(v, Camion)

    def test_camion(self):
        v = fabriquer_vehicule("camion", "Volvo")
        self.assertIsInstance(v, Camion)
        self.assertEqual(v.roues, 6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
