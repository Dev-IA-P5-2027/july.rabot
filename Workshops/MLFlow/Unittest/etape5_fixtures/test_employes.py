"""Étape 5b : fixtures par classe et par module.

- setUpModule / tearDownModule : une seule fois pour tout le fichier
  (ici : créer puis supprimer un dossier temporaire).
- setUpClass / tearDownClass : une seule fois pour la classe (ici : écrire
  le fichier CSV, puis le lire une seule fois pour tous les tests).
  Ce sont des méthodes de classe (@classmethod).

    python -m unittest -v etape5_fixtures.test_employes
"""

import shutil
import tempfile
import unittest
from pathlib import Path

from etape5_fixtures.employes import lire_employes, masse_salariale, par_poste

DOSSIER = None
CONTENU_CSV = """nom,age,poste,salaire
Alice,34,développeuse,42000
Bruno,45,chef de projet,51000
Chloé,29,développeuse,38000
"""


def setUpModule():
    global DOSSIER
    DOSSIER = Path(tempfile.mkdtemp(prefix="unittest_employes_"))


def tearDownModule():
    shutil.rmtree(DOSSIER)


class TestEmployes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fichier = DOSSIER / "employes.csv"
        cls.fichier.write_text(CONTENU_CSV, encoding="utf-8")
        cls.employes = lire_employes(cls.fichier)

    @classmethod
    def tearDownClass(cls):
        cls.fichier.unlink()

    def test_nombre(self):
        self.assertEqual(len(self.employes), 3)

    def test_types_convertis(self):
        alice = self.employes[0]
        self.assertEqual(alice.age, 34)
        self.assertIsInstance(alice.salaire, float)

    def test_masse_salariale(self):
        self.assertEqual(masse_salariale(self.employes), 131000)

    def test_par_poste(self):
        noms = [e.nom for e in par_poste(self.employes, "développeuse")]
        self.assertCountEqual(noms, ["Alice", "Chloé"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
