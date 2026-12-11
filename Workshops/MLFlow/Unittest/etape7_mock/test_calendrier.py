"""Étape 7 : remplacer ce qui dépend de l'extérieur par de faux objets (unittest.mock).

- patch() remplace un nom le temps d'un test, puis le remet en place.
  On patche le nom là où il est UTILISÉ : « etape7_mock.calendrier.date »,
  pas « datetime.date ».
- Mock / MagicMock : faux objet dont on choisit les valeurs de retour et dont
  on vérifie les appels (assert_called_once_with…).

Ces tests passent quel que soit le jour, et sans connexion Internet.

    python -m unittest -v etape7_mock.test_calendrier
"""

import io
import json
import unittest
from datetime import date
from unittest.mock import MagicMock, patch

from etape7_mock import calendrier

SAMEDI = date(2026, 12, 12)
MERCREDI = date(2026, 12, 9)


class TestWeekEnd(unittest.TestCase):
    @patch("etape7_mock.calendrier.date")
    def test_samedi(self, fausse_date):
        fausse_date.today.return_value = SAMEDI
        self.assertTrue(calendrier.est_week_end())

    @patch("etape7_mock.calendrier.date")
    def test_mercredi(self, fausse_date):
        fausse_date.today.return_value = MERCREDI
        self.assertFalse(calendrier.est_week_end())

    def test_message_avec_patch_en_contexte(self):
        # patch s'utilise aussi avec « with » ; ici on remplace directement est_week_end.
        with patch.object(calendrier, "est_week_end", return_value=True):
            self.assertEqual(calendrier.message_du_jour(), "Bon week-end !")
        with patch.object(calendrier, "est_week_end", return_value=False):
            self.assertEqual(calendrier.message_du_jour(), "Bonne journée de travail !")


class TestJoursFeries(unittest.TestCase):
    @patch("etape7_mock.calendrier.urlopen")
    def test_sans_reseau(self, faux_urlopen):
        reponse = io.BytesIO(json.dumps({"2026-01-01": "1er janvier", "2026-12-25": "Jour de Noël"}).encode())
        # urlopen s'utilise avec « with » : il faut simuler __enter__.
        faux_urlopen.return_value.__enter__.return_value = reponse

        self.assertEqual(calendrier.jours_feries(2026), ["1er janvier", "Jour de Noël"])
        faux_urlopen.assert_called_once()
        self.assertIn("/2026.json", faux_urlopen.call_args.args[0])

    @patch("etape7_mock.calendrier.urlopen", side_effect=OSError("pas de réseau"))
    def test_erreur_reseau_remonte(self, faux_urlopen):
        # side_effect fait lever une exception au lieu de renvoyer une valeur.
        with self.assertRaises(OSError):
            calendrier.jours_feries(2026)


class TestMockSeul(unittest.TestCase):
    def test_un_mock_enregistre_ses_appels(self):
        envoyer = MagicMock(return_value="ok")
        self.assertEqual(envoyer("bonjour", urgent=True), "ok")
        envoyer.assert_called_once_with("bonjour", urgent=True)
        self.assertEqual(envoyer.call_count, 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
