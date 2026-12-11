"""Outils partagés par les tests unittest (l'équivalent du conftest.py de pytest)."""

import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from commun.suivi import Suivi


class AvecSuiviTemporaire(unittest.TestCase):
    """Donne à chaque test une base MLflow neuve dans un dossier temporaire.

    Équivalent de la fixture `suivi` de pytest : setUp() crée le dossier,
    addCleanup() le supprime après le test, même en cas d'échec.
    """

    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.dossier = Path(dossier.name)

        # On retire MLFLOW_TRACKING_URI le temps du test, sans toucher au reste.
        env = mock.patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop("MLFLOW_TRACKING_URI", None)

        self.suivi = Suivi(f"sqlite:///{self.dossier / 'mlflow.db'}", self.dossier / "artefacts")
