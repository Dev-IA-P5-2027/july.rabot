import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

import mlflow

from avec_ngrok import test_connexion
from commun.suivi import Suivi, est_distant
from tests_unittest.outils import AvecSuiviTemporaire


class TestAdresse(unittest.TestCase):
    def test_distant_ou_local(self):
        cas = {
            "https://exemple.ngrok-free.dev": True,
            "http://127.0.0.1:5000": True,
            "sqlite:///mlflow.db": False,
        }
        for uri, attendu in cas.items():
            with self.subTest(uri=uri):
                self.assertEqual(est_distant(uri), attendu)

    @mock.patch.dict(os.environ, {"MLFLOW_TRACKING_URI": "https://exemple.ngrok-free.dev"})
    def test_variable_d_environnement_prise_en_compte(self):
        self.assertEqual(Suivi.par_defaut().tracking_uri, "https://exemple.ngrok-free.dev")

    @mock.patch.dict(os.environ, {}, clear=True)
    def test_sans_variable_base_locale(self):
        self.assertTrue(Suivi.par_defaut().tracking_uri.startswith("sqlite:///"))


class TestServeurDistant(unittest.TestCase):
    def test_le_serveur_choisit_l_emplacement_des_fichiers(self):
        """Sur un serveur distant, on ne lui impose pas un dossier de notre machine."""
        crees = {}
        with (
            mock.patch.object(mlflow, "set_tracking_uri"),
            mock.patch.object(mlflow, "set_experiment"),
            mock.patch.object(mlflow, "get_experiment_by_name",
                              side_effect=lambda nom: mock.Mock(experiment_id="7") if nom in crees else None),
            mock.patch.object(mlflow, "create_experiment",
                              side_effect=lambda nom, artifact_location=None: crees.setdefault(nom, artifact_location)),
            tempfile.TemporaryDirectory() as dossier,
        ):
            Suivi("https://exemple.ngrok-free.dev", dossier).experience("partage")
        self.assertIsNone(crees["partage"])

    def test_refuse_une_experience_rangee_sur_le_disque_du_serveur(self):
        suivi = Suivi("https://exemple.ngrok-free.dev", "/tmp")
        with (
            mock.patch.object(suivi, "experience", return_value="1"),
            mock.patch.object(mlflow, "get_experiment",
                              return_value=mock.Mock(artifact_location="file:c:/Users/x/mlruns/1")),
            redirect_stdout(io.StringIO()),
        ):
            with self.assertRaisesRegex(SystemExit, "autre expérience"):
                test_connexion.main(["--experience", "my-experiment"], suivi)


class TestConnexion(AvecSuiviTemporaire):
    def test_enregistre_et_relit_un_run(self):
        sortie = io.StringIO()
        with redirect_stdout(sortie):
            run_id = test_connexion.main([], self.suivi)
        self.assertEqual(mlflow.get_run(run_id).data.metrics["test"], 1.0)
        self.assertIn("Connexion OK", sortie.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
