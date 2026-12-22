# TP MLOps : détection de fraude bancaire

Travaux pratiques du module MLOps (EMSI Rabat, 2026), du TP 1 au TP 11.

Tous les TP suivent le même projet : un modèle qui estime la probabilité qu'une transaction bancaire soit frauduleuse, à partir de quatre variables (montant, anciennete, freq_24h, nuit). On part d'un premier entraînement suivi dans MLflow, puis on va jusqu'à une API sécurisée, déployée dans Docker et Kubernetes et utilisée par un site web et une application mobile.

Les réponses aux questions de tous les TP sont dans [`comptes-rendus/reponses-TP1-a-TP11-MLOps.pdf`](comptes-rendus/reponses-TP1-a-TP11-MLOps.pdf).

## Contenu des TP

| TP | Sujet | Outils |
|----|-------|--------|
| 1 | Découverte de la boîte à outils MLOps | MLflow, DVC, Git |
| 2 | Un pipeline MLOps simple (préparation, entraînement, évaluation) | Python, MLflow |
| 3 | Enregistrer modèles et artefacts, registre et alias `production` | MLflow |
| 4 | Versionner les données, pipeline `dvc repro` | DVC (étiquettes v1, v2, v3) |
| 5 | AutoML et low-code | Orange, KNIME, FLAML |
| 6 | Créer et déployer un modèle via une plateforme AutoML | H2O, FLAML |
| 7 | Automatiser les workflows | Prefect, Node-RED |
| 8 | Explicabilité du modèle | SHAP, LIME, EBM, Fairlearn |
| 9 | Conteneuriser et déployer | Docker, Kubernetes (kind) |
| 10 | Construire et sécuriser l'API REST | FastAPI, Flask, HTTPS |
| 11 | Applications web et mobile | Flask, Django, React Native (Expo) |

## Organisation du dépôt

- `src/` : scripts du pipeline (préparation, entraînement, évaluation)
- `params.yaml`, `dvc.yaml`, `dvc.lock` : paramètres et pipeline DVC
- `data/*.dvc` : description des données versionnées avec DVC
- `workflows/` : workflow Orange du TP 5
- `tp11-projet/` : sites Flask et Django, application mobile `app_fraude`
- `comptes-rendus/` : réponses aux questions des TP

## Remarques

- Les données et le modèle entraîné (`model.pkl`) sont suivis par DVC et ne sont pas dans Git. Seuls les fichiers `.dvc` sont visibles ici.
- Les secrets (`.env`, certificats, base Django) sont exclus du dépôt par le `.gitignore`. Les clés présentes dans le code sont des clés d'exemple du TP.
- Exemple de référence utilisé dans tous les TP : Mme Benali (1 800 MAD, 30 mois d'ancienneté, 4 opérations en 24 h, de nuit). Le modèle final lui attribue une probabilité de fraude de 0,7633, identique en local, dans Docker, dans Kubernetes, via l'API et dans les applications.
