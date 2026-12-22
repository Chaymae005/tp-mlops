# TP 11 - Bilan

Parcours mobile : React Native (Expo SDK 58)    Appareil : navigateur du poste (port 8081)
Point de controle : Mme Benali (1800, 30, 4, nuit) -> probabilite 0.7633 (modele de profondeur 16, donnees v2)

## Contrat (etape 3)
| Champ envoye | Type   | Bornes             |   | Champ renvoye  | Type    |
|--------------|--------|--------------------|---|----------------|---------|
| montant      | nombre | > 0 et <= 1000000  |   | fraude         | booleen |
| anciennete   | entier | 0 a 600            |   | probabilite    | nombre  |
| freq_24h     | entier | 0 a 500            |   | version_modele | texte   |
| nuit         | entier | 0 ou 1             |   | id_requete     | texte   |
En-tete X-API-Key. Codes : 200 succes, 401 cle invalide, 422 donnees invalides, 429 trop de requetes.
Adresse du poste sur le wifi : 192.168.1.7 (http://192.168.1.7:8000/health -> 200 OK).

## Flask et Django (etapes 4 a 9)
| Test          | Flask v1                         | Flask v2                     | Django                                              |
|---------------|----------------------------------|------------------------------|-----------------------------------------------------|
| Mme Benali    | Fraude probable, 0.7633          | Fraude probable, 0.7633      | Fraude probable, 0,7633, modele 1.0.0, ref ed3a9b0b |
| montant = -5  | Transaction normale, 0.0033 (!)  | Valeur hors bornes : montant | refuse (navigateur puis Django), API non appelee    |
| API arretee   | (sans objet)                     | (sans objet)                 | Service de prediction indisponible, reessayez plus tard. |

## Couche service sans ecran (etape 12, node essai.mjs)
| Cas | Situation      | Message                                  | Duree   |
|-----|----------------|------------------------------------------|---------|
| 1   | Mme Benali     | fraude=true 0.7633 v1.0.0 ref 514625e0   | 394 ms  |
| 2   | montant = -5   | Donnees saisies invalides.               | 11 ms   |
| 3   | mauvaise cle   | Application non autorisee.               | 9 ms    |
| 4   | API arretee    | Pas de connexion au service.             | 7 ms    |
| 5   | API muette     | Le service ne repond pas, reessayez.     | 3011 ms |

## Plan de tests (etape 17)
| # | Test                | Message attendu                          | Obtenu                                              | Capture |
|---|---------------------|------------------------------------------|-----------------------------------------------------|---------|
| 1 | Mme Benali          | verdict, 0.7633, version, reference      | Fraude probable, 0.7633, modele 1.0.0, ref c1110f64 | oui     |
| 2 | montant = -5        | Donnees saisies invalides.               | Donnees saisies invalides.                          | oui     |
| 3 | mauvaise cle        | Application non autorisee.               | non concluant : config.js modifie mais non relu par Expo (cache) ; prediction obtenue avec l'ancienne cle. A rejouer avec npx expo start --web --clear. Comportement verifie sans ecran a l'etape 12 (cas 3). | oui |
| 4 | conteneur arrete    | Pas de connexion / Service indisponible  | application : Pas de connexion au service. (Django : non capture) | oui (application) |
| 5 | API muette          | Le service ne repond pas, reessayez.     | non joue dans l'application (verifie sans ecran, etape 12, cas 5) | non |
| 6 | sans CORS (web)     | Pas de connexion au service.             | non joue                                            | non     |
| 7 | Django, montant -5  | refuse, aucune ligne dans le journal     | refuse par le formulaire, aucune ligne prediction   | oui     |
| 8 | mode avion (tel.)   | Pas de connexion au service.             | non joue (pas de test sur telephone)                | non     |

## Trace (etape 16, API dans le conteneur fraude-tp11)
Reference application : 3df47b69    Reference Django : 3ddf4848
Lignes du journal (docker logs fraude-tp11) :
    INFO origines web autorisees (CORS) : ['http://localhost:8081', 'http://localhost:8082']
    INFO prediction id=10b4d7f3 version=1.0.0 proba=0.7633 duree_ms=27.5   (appel.py)
    INFO prediction id=3df47b69 version=1.0.0 proba=0.7633 duree_ms=19.9   (application)
    INFO prediction id=3ddf4848 version=1.0.0 proba=0.7633 duree_ms=16.0   (Django)
Pas de ligne OPTIONS avant la prediction de l'application : pre-verification CORS en cache
dans le navigateur (Access-Control-Max-Age 600 s). Aucune donnee personnelle dans le journal.
