# Workshop MLflow

Ce workshop reprend la [vidéo MLflow](https://www.youtube.com/watch?v=VuS2kaqMrf4) :
expériences, runs, comparaison, puis rechargement d'un modèle pour prédire.
Les données sont `load_breast_cancer` de scikit-learn ; la classe 1 est la
tumeur maligne.

## Installation

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Sans ngrok

```bash
python -m sans_ngrok.premier_modele      # 2 expériences × 2 runs
python -m sans_ngrok.pipeline            # 4 pipelines, métriques train/val
mlflow ui --backend-store-uri sqlite:///mlflow.db
python -m sans_ngrok.predire --model-uri models:/m-<id>
```

L'interface est sur <http://127.0.0.1:5000>, en mode **Model training**.

## Avec ngrok

Mettre `NGROK_AUTHTOKEN=` dans `.env`, puis :

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db \
  --allowed-hosts "localhost:*,127.0.0.1:*,*.ngrok-free.dev,*.ngrok-free.app" \
  --cors-allowed-origins "https://*.ngrok-free.dev,https://*.ngrok-free.app"
python -m avec_ngrok.tunnel
```

Pour envoyer ses runs sur le serveur d'un collègue :

```bash
MLFLOW_TRACKING_URI=https://<adresse>.ngrok-free.dev python -m avec_ngrok.test_connexion
```

## Captures

![](captures/05_baseline_scatter_val_recall.png)
![](captures/06_baseline_coordonnees_paralleles.png)
![](captures/07_reg_logistic_6_runs.png)
![](captures/08_reg_logistic_6_runs_bis.png)
![](captures/09_decision_tree_max_depth.png)
![](captures/10_reg_logistic_2_runs.png)

## Tests

Les mêmes tests existent en deux versions :

```bash
pytest                                                   # tests_pytest/
python -m unittest discover -s tests_unittest -t . -b -v # tests_unittest/
```

Le dossier `Unittest/` contient le tutoriel Real Python sur unittest.
