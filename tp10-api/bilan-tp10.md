# TP 10 - Bilan

Point de controle : probabilite de Mme Benali = 0.7633 partout (Flask, FastAPI, API v1,
version securisee en HTTPS, conteneur Docker securise).

## Mesures (etapes 6 et 7)
| Mesure                          | req/s | mediane    | p95        |
|---------------------------------|-------|------------|------------|
| Modele charge une seule fois    | 19    | 46.8 ms    | 103.1 ms   |
| Modele recharge a chaque appel  | 4     | 213.8 ms   | 434.5 ms   |
| 1 processus, 20 clients         | 19    | 1000.0 ms  | 1256.4 ms  |
| 2 processus, 20 clients         | 22    | 795.8 ms   | 1560.0 ms  |

## Securite (etapes 9 a 16)
| Pratique             | Attaque            | Brouillon                                  | Version securisee                          |
|----------------------|--------------------|--------------------------------------------|--------------------------------------------|
| 1 HTTPS              | espion             | cle admin et dossier lus en clair          | octets chiffres (TLS), illisibles          |
| 2 Cle d'API          | dictionnaire       | cle trouvee en 11 essais ('admin')         | 14 essais, 14 x 401, echec                 |
| 3 Secrets            | docker history     | ENV API_KEY=k3y-ex3mple-2026 visible       | aucune cle dans l'image                    |
| 4 Validation         | entrees piegees    | 3 x 200 absurdes, 3 x 500                  | 6 x 422 avant le modele                    |
| 5 Limite de debit    | 100 requetes       | 100 x 200                                  | 60 x 200, 40 x 429                         |
| 6 Erreurs discretes  | montant = abc      | 500, 4570 caracteres (chemin, code, libs)  | 422, 151 caracteres                        |
| 7 Sans privileges    | touch dans models/ | root, fichier pirate cree                  | app, Permission denied                     |
| 8 Journal            | lecture des logs   | cle et donnees du client ecrites           | id, version, proba, duree ; 401/422/429    |