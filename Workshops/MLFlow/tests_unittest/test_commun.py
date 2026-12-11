import unittest

from commun.donnees import charger, decouper
from commun.metriques import evaluer


class TestDonnees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Chargé une seule fois pour toute la classe.
        cls.x, cls.y = charger()
        cls.d = decouper(cls.x, cls.y)

    def test_breast_cancer_classe_positive_maligne(self):
        self.assertEqual(self.x.shape, (569, 30))
        self.assertEqual(int(self.y.sum()), 212)  # 212 tumeurs malignes

    def test_decoupage_sans_perte(self):
        total = len(self.d.y_train) + len(self.d.y_val) + len(self.d.y_test)
        self.assertEqual(total, 569)
        self.assertLessEqual(abs(len(self.d.y_val) - len(self.d.y_test)), 1)

    def test_decoupage_stratifie(self):
        for nom, part in [("train", self.d.y_train), ("val", self.d.y_val), ("test", self.d.y_test)]:
            with self.subTest(jeu=nom):
                self.assertLess(abs(part.mean() - self.y.mean()), 0.03)

    def test_pas_de_fuite_entre_train_et_test(self):
        self.assertTrue(set(self.d.x_train.index).isdisjoint(self.d.x_test.index))


class TestMetriques(unittest.TestCase):
    def test_valeurs_connues(self):
        m = evaluer([1, 1, 1, 1, 0, 0], [1, 1, 0, 0, 0, 1])
        self.assertEqual(m["recall"], 0.5)
        self.assertAlmostEqual(m["precision"], 2 / 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
