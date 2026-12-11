import unittest

import mlflow
from sklearn.linear_model import LogisticRegression

from commun.donnees import charger, decouper
from sans_ngrok import pipeline, predire, premier_modele
from tests_unittest.outils import AvecSuiviTemporaire


class TestBuildPipeline(unittest.TestCase):
    def test_le_pipeline_apprend(self):
        d = decouper(*charger())
        model = pipeline.build_pipeline(LogisticRegression(max_iter=1000))
        model.fit(d.x_train, d.y_train)
        self.assertGreater(model.score(d.x_val, d.y_val), 0.9)


class TestPremierModele(AvecSuiviTemporaire):
    def test_deux_experiences_et_quatre_modeles(self):
        uris = premier_modele.main(self.suivi)
        self.assertEqual(len(uris), 4)
        noms = {e.name for e in mlflow.search_experiments()}
        self.assertLessEqual({"Reg_Logistic_Models", "Decision_Tree_Models"}, noms)

    def test_arbre_rechargeable(self):
        """Un arbre enregistré au format skops doit se recharger."""
        uris = premier_modele.main(self.suivi)
        metriques = predire.main(["--model-uri", uris[-1]], self.suivi)
        self.assertGreater(metriques["accuracy"], 0.85)


class TestPipeline(AvecSuiviTemporaire):
    def test_metriques_enregistrees_et_modele_rechargeable(self):
        uris = pipeline.main(self.suivi, runs=pipeline.RUNS[:1])
        run = mlflow.search_runs(experiment_names=[pipeline.EXPERIENCE], output_format="list")[0]
        for metrique in ["train_recall", "val_recall", "val_f1"]:
            with self.subTest(metrique=metrique):
                self.assertIn(metrique, run.data.metrics)

        metriques = predire.main(["--model-uri", uris[0]], self.suivi)
        self.assertGreater(metriques["accuracy"], 0.9)


if __name__ == "__main__":
    unittest.main(verbosity=2)
