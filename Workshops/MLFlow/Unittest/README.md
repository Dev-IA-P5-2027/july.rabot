# Unittest

Ce dossier reprend les notions du tutoriel
[Python's unittest](https://realpython.com/python-unittest/) de Real Python,
avec des exemples écrits ici. Il n'utilise que la bibliothèque standard :
pas d'installation.

Toutes les commandes se lancent **depuis ce dossier `Unittest/`**.

| Étape | Notions |
|---|---|
| `etape1_testcase` | `TestCase`, méthodes `test_*`, tests aux bornes |
| `etape2_skip_subtest` | `skip`, `skipIf`, `skipUnless`, `skipTest`, `expectedFailure`, `subTest` |
| `etape3_assertions` | égalité, identité, collections, appartenance, types, exceptions, assertions personnalisées |
| `etape4_suites` | `TestSuite`, `addTest`, `addTests`, `TestLoader`, `TextTestRunner`, `load_tests` |
| `etape5_fixtures` | `setUp`/`tearDown`, `setUpClass`/`tearDownClass`, `setUpModule`/`tearDownModule` |
| `etape6_debug` | lire un échec (FizzBuzz), TDD (pierre-feuille-ciseaux) |
| `etape7_mock` | `patch`, `patch.object`, `MagicMock`, `side_effect` |

## Commandes

```bash
python -m unittest discover -v                       # tous les tests
python -m unittest -v etape1_testcase.test_age       # un module
python -m unittest -v etape1_testcase.test_age.TestCategorieAge.test_enfant   # un test
python -m etape4_suites.test_calculs                 # une suite construite à la main
python -m etape6_debug.demo_echec                    # voir un rapport d'échec
```

Options utiles :

| Option | Effet |
|---|---|
| `-v` | affiche chaque test |
| `-f` | s'arrête au premier échec |
| `-k motif` | ne lance que les tests dont le nom contient le motif |
| `-b` | masque les `print` des tests qui passent |
| `-c` | Ctrl+C termine le test en cours puis affiche le bilan |
| `--locals` | affiche les variables locales en cas d'échec |
| `discover -s dossier -p "motif*.py"` | dossier de départ et motif des fichiers |
