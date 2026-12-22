# Analyse automatique des avis de formulaire par IA générative

**Auteure :** Chaymae YASSINE · 4IASDR · EMSI
**Outils :** Google Forms · Google Sheets · n8n · Google Gemini · Gmail

## 1. À quoi sert cette automatisation ?

Les réponses en texte libre d'un formulaire (par exemple les avis d'étudiants sur un cours) sont longues à lire et impossibles à compter. Cette automatisation transforme **chaque nouvelle réponse** en **ligne structurée** dans Google Sheets, en quelques secondes et sans intervention manuelle :

| Entrée (texte libre) | Sortie (données structurées) |
|---|---|
| « Le cours était intéressant mais le prof va trop vite et la salle est toujours trop chaude. » | `sentiment` : mitigé · `themes` : rythme, salle · `probleme_principal` : rythme trop rapide · `suggestion` : null |

Si l'avis est **négatif**, un **e-mail d'alerte** est envoyé automatiquement au responsable.

## 2. Fonctionnement (vue d'ensemble)

```
Google Forms → Google Sheets (Réponses) → n8n : déclencheur → nettoyage / anonymisation / prompt
→ Gemini (extraction JSON) → validation (2 essais max.) → Google Sheets (Résultats) → alerte Gmail si négatif
```

Le schéma détaillé est dans `schema_architecture.png`.

## 3. Contenu du dossier

| Fichier | Rôle |
|---|---|
| `README.md` | Ce guide d'installation et d'utilisation |
| `workflow_analyse_avis.json` | Le workflow n8n à importer |
| `schema_architecture.png` / `.svg` | Le schéma de l'architecture |
| `ENVIRONNEMENT.md` | L'environnement technique utilisé et testé |
| `DEPENDANCES.md` | Les logiciels, comptes et services nécessaires |
| `REGISTRE_CREDENTIALS.md` | Les identifiants et variables, et comment les créer |
| `TEST_TRANSFERABILITE.md` | Le protocole et le compte rendu du test avec un tiers |

## 4. Prérequis (environ 10 min)

- Un PC Windows, macOS ou Linux avec **8 Go de RAM** conseillés
- **Docker Desktop** installé et lancé
- Un **compte Google** :
  - avec de l'espace de stockage libre ;
  - avec la **validation en deux étapes activée**, sinon Google Cloud Console reste bloqué ;
  - de préférence un compte **dédié** au projet.
- Un téléphone pour recevoir le code SMS de la validation en deux étapes

Détails : `DEPENDANCES.md`.

## 5. Installation pas à pas

### Étape 1 : lancer n8n avec Docker

Dans PowerShell (Windows) ou un terminal (macOS/Linux) :

```bash
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 -e GENERIC_TIMEZONE="Africa/Casablanca" -e TZ="Africa/Casablanca" -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

1. Attendre le message `Editor is now accessible via: http://localhost:5678`.
2. Ouvrir http://localhost:5678 et créer le compte propriétaire.

> Le terminal doit **rester ouvert** : fermer le terminal arrête n8n. Les données sont conservées dans le volume `n8n_data`.

### Étape 2 : créer le formulaire et la feuille

1. Sur https://forms.google.com, créer un formulaire `Évaluation des cours`, **sans collecte des adresses e-mail**.
2. Ajouter 4 questions. Les **titres doivent être exactement** ceux-ci (la phrase explicative va dans la *Description* de la question) :

   | Titre | Type |
   |---|---|
   | `Cours` | Liste déroulante |
   | `Note` | Échelle linéaire 1 à 5 |
   | `Recommande` | Choix multiples Oui / Non |
   | `Avis` | Paragraphe, obligatoire |

3. Cliquer sur **Publier**.
4. Onglet **Réponses** → **Associer à Sheets** → créer la feuille. L'onglet `Réponses au formulaire 1` est créé.
5. Dans cette feuille, ajouter un onglet **`Résultats`** avec, en ligne 1 (A1 à J1) :

   ```
   horodatage | cours | note | recommande | avis | sentiment | themes | probleme_principal | suggestion | statut
   ```

### Étape 3 : créer les identifiants

Suivre **`REGISTRE_CREDENTIALS.md`** pour :
1. créer une clé API Gemini ;
2. activer les API Google et créer un client OAuth ;
3. créer les **4 credentials** dans n8n.

### Étape 4 : importer le workflow

1. Dans n8n : **Create workflow** → menu **⋯** → **Import from File…** → `workflow_analyse_avis.json`.
2. Configurer les blocs (double-clic sur chaque bloc) :

   | Bloc | Réglage |
   |---|---|
   | Nouvelle réponse au formulaire | Credential *Sheets Trigger* · Document = votre feuille · Sheet = `Réponses au formulaire 1` |
   | Configuration | `email_alerte` = l'adresse qui reçoit les alertes · `gemini_model` = modèle Gemini (par défaut `gemini-3.5-flash-lite`) |
   | Gemini – extraction et Gemini – 2e essai | Credential *Google Gemini(PaLM) Api* |
   | Écrire dans Résultats | Credential *Google Sheets* · Document = votre feuille · Sheet = `Résultats` · **Mapping Column Mode = Map Automatically** |
   | Alerte Gmail | Credential *Gmail* |

3. Enregistrer avec **Ctrl+S**.

### Étape 5 : tester

1. Remplir le formulaire une fois.
2. Dans n8n, cliquer sur **Execute** : tous les blocs doivent passer au vert.
3. Vérifier qu'une ligne apparaît dans l'onglet `Résultats`.
4. Envoyer un avis clairement négatif et vérifier la réception du mail « ⚠️ Avis négatif ».

### Étape 6 : mettre en service

1. Cliquer sur **Publish** (en haut à droite).
2. n8n vérifie la feuille **toutes les minutes** et traite automatiquement chaque **nouvelle** réponse.

## 6. Utilisation au quotidien

- **Collecter :** partager le lien du formulaire (bouton **Publier** → lien du répondant).
- **Consulter :** ouvrir l'onglet `Résultats`, puis filtrer par `cours` ou `sentiment`, ou créer un graphique de répartition des sentiments.
- **Contrôler (humain) :**
  - traiter les lignes `statut = à vérifier` ;
  - vérifier un échantillon des extractions ;
  - lire les alertes.
- **Suivre :** l'onglet **Executions** de n8n affiche l'historique de chaque exécution.

## 7. Choix de conception

- **Température 0.1** et **sortie JSON imposée** (`responseMimeType: application/json`) : pour des résultats stables et lisibles par un programme.
- **Anonymisation** : les e-mails et numéros de téléphone sont masqués **avant** l'envoi à l'API. Seul le texte de l'avis est envoyé à Gemini : ni l'identité, ni les champs fermés.
- **Validation déterministe** : le JSON doit être lisible, le sentiment doit être une valeur autorisée et tous les champs doivent être présents. En cas d'échec, Gemini reçoit une **2e requête**. Après 2 échecs, la ligne est marquée **« à vérifier »**.
- **IA uniquement là où elle est utile** : seule la compréhension du texte libre utilise le LLM. Le reste (déclencheur, nettoyage, validation, écriture, alerte) est déterministe.
- **Modèle léger** (Flash-Lite) : il suffit pour l'extraction de 4 champs, il est plus rapide, moins cher et moins souvent saturé.

## 8. Dépannage

| Problème | Cause | Solution |
|---|---|---|
| « L'espace de stockage est plein » à la création du formulaire | Quota Google de 15 Go atteint | Libérer de l'espace (Gmail, Drive, Photos) ou utiliser un autre compte |
| Le bouton « Envoyer » du formulaire reste grisé | Formulaire non publié | Cliquer sur **Publier** et utiliser le lien du répondant |
| « Accès à Google Cloud bloqué » | Validation en deux étapes non activée | L'activer sur https://myaccount.google.com/signinoptions/twosv, puis actualiser |
| `403 access_denied` lors du *Sign in with Google* | Compte non ajouté comme utilisateur test | Google Auth Platform → **Audience** → **Utilisateurs tests** → ajouter le compte |
| `redirect_uri_mismatch` | URI de redirection absente ou mal copiée | Ajouter `http://localhost:5678/rest/oauth2-credential/callback` dans le client OAuth |
| « Google n'a pas validé cette application » | Application OAuth en mode test | Normal : cliquer sur **Continuer** |
| `Service unavailable` (503) sur Gemini | Serveurs Gemini surchargés | Réessayer, augmenter *Max Tries* dans **Settings**, ou passer à un modèle Flash-Lite |
| « The connection was aborted » sur Gemini | Délai dépassé | Dans *Options* → **Timeout** = `120000` |
| `model not found` (404) | Nom de modèle obsolète | Mettre à jour `gemini_model` dans **Configuration** (voir la liste sur ai.google.dev/gemini-api/docs/models) |
| `avis` ou `recommande` vides dans `Résultats` | Titres des questions différents de ceux attendus | Renommer les questions en `Avis` et `Recommande` (ou corriger la ligne 1 de la feuille) |
| « At least one value has to be added under 'Values to Send' » | Mode de mapping repassé en manuel | Bloc *Écrire dans Résultats* → **Mapping Column Mode = Map Automatically** |
| Une colonne reste vide | Titre de colonne de `Résultats` incorrect | Respecter exactement les titres (minuscules, sans accents, avec `_`) |
| Rien ne se passe après une réponse | Workflow non publié, ou n8n arrêté | Cliquer sur **Publish** et garder le terminal Docker ouvert |

## 9. Limites connues

- **Disponibilité :** le workflow ne tourne que si le PC et n8n sont allumés (installation locale). Pour un fonctionnement 24 h/24, il faudrait n8n Cloud ou un serveur.
- **Délai :** jusqu'à 1 minute entre la réponse et l'analyse (vérification périodique).
- **Hallucinations :** limitées par le prompt (null si absent), la validation et le contrôle humain par échantillon, mais pas impossibles.
- **Quotas :** l'offre gratuite de Gemini est limitée en nombre de requêtes et peut être saturée aux heures de pointe.
- **Confidentialité :** les avis transitent par l'API de Google. Le masquage automatique ne couvre que les e-mails et les numéros de téléphone : les noms propres ne sont pas masqués.
