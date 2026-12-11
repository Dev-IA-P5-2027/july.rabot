import io
import os
import socket
import unittest
from contextlib import redirect_stdout
from unittest import mock

from avec_ngrok import tunnel


class FauxTunnel:
    def __init__(self):
        self.ouvert_sur = None
        self.ferme = False

    def ouvrir(self, port):
        self.ouvert_sur = port
        return "https://exemple.ngrok-free.app"

    def fermer(self):
        self.ferme = True


class TestTunnel(unittest.TestCase):
    def setUp(self):
        # Un vrai port local qui écoute, à la place de mlflow ui.
        self.serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.serveur.bind(("127.0.0.1", 0))
        self.serveur.listen()
        self.port = self.serveur.getsockname()[1]
        self.faux = FauxTunnel()

    def tearDown(self):
        self.serveur.close()

    def lancer(self, attendre=lambda: None, port=None):
        sortie = io.StringIO()
        with redirect_stdout(sortie):
            url = tunnel.main(["--port", str(port or self.port)], service=self.faux, attendre=attendre)
        return url, sortie.getvalue()

    def test_ouvre_affiche_et_referme(self):
        url, sortie = self.lancer()
        self.assertEqual(url, "https://exemple.ngrok-free.app")
        self.assertEqual(self.faux.ouvert_sur, self.port)
        self.assertTrue(self.faux.ferme)
        self.assertIn("sans mot de passe", sortie)

    def test_ctrl_c_referme_le_tunnel(self):
        def ctrl_c():
            raise KeyboardInterrupt

        self.lancer(attendre=ctrl_c)
        self.assertTrue(self.faux.ferme)

    def test_refuse_si_mlflow_ui_n_est_pas_lance(self):
        libre = socket.socket()
        libre.bind(("127.0.0.1", 0))
        port_libre = libre.getsockname()[1]
        libre.close()
        with self.assertRaisesRegex(SystemExit, "mlflow ui"):
            self.lancer(port=port_libre)
        self.assertIsNone(self.faux.ouvert_sur)


@mock.patch.object(tunnel, "charger_env", lambda: None)
class TestAuthtoken(unittest.TestCase):
    @mock.patch.dict(os.environ, {}, clear=True)
    def test_manquant_explique_ou_le_trouver(self):
        with self.assertRaisesRegex(SystemExit, "dashboard.ngrok.com"):
            tunnel.lire_authtoken()

    @mock.patch.dict(os.environ, {"NGROK_AUTHTOKEN": "jeton-de-test"})
    def test_lu_dans_l_environnement(self):
        self.assertEqual(tunnel.lire_authtoken(), "jeton-de-test")


if __name__ == "__main__":
    unittest.main(verbosity=2)
