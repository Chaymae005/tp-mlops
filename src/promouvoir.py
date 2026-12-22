import sys

import mlflow
from mlflow import MlflowClient

nom = sys.argv[1]  # nom du modèle enregistré, ex. fraude-h2o
mlflow.set_tracking_uri("http://127.0.0.1:5000")
c = MlflowClient()
v = max(int(m.version) for m in c.search_model_versions(f"name='{nom}'"))
c.set_registered_model_alias(nom, "production", v)  # dernière version
print(nom, "version", v, "promue")
