# Fiche modele - detection-fraude (foret du TP 3)
## Usage prevu
Signaler une transaction pour verification humaine. Le client recoit une raison et un contrefactuel.
## Usages exclus
Blocage definitif sans revue humaine (loi 09-08, art. 11). Octroi de credit.
## Donnees
transactions.csv, 5 000 lignes, version DVC v2 (tag v2, commit 22147c8) : montants = 1,3 x version 1.
## Performances (test, 1 250 transactions)
F1 0.8626 - precision 0.8828 - rappel 0.8433 (300 arbres, profondeur 16).
## Explicabilite
SHAP (TreeExplainer) par decision ; graphiques globaux journalises dans MLflow.
Variables les plus influentes : montant, puis anciennete, nuit, freq_24h (quasi a egalite).
## Equite (groupe A/B fictif du TP)
Fausses alertes : A 0,95 % ; B 2,13 % (ecart 0,0118). Variable proxy identifiee : anciennete.
## Alternatives interpretables mesurees
Logistique + log(montant) : F1 0.8593. EBM : F1 0.8538.
## Limites connues
- Donnees synthetiques ; les seuils en MAD dependent de la version des donnees (v1 / v2).
- Les contributions faibles (freq_24h, anciennete) ne sont pas stables : signe variable selon la
  graine LIME et selon la version du modele. Seules montant et nuit sont communicables au client.
- Cas limites : Mme Benali (1 800 MAD) est bloquee par la foret (P 0,76) mais acceptee par
  l'arbre de profondeur 3 (P 0,15) : la decision depend du modele pour les montants proches du seuil.
- Equite : les clients honnetes du groupe B ont 2,2 fois plus de fausses alertes, via l'anciennete.
- La foret ne garantit pas la monotonie (risque vs anciennete) ; seuil 0,5 non calibre.
- Aucune surveillance de derive en production a ce stade.
## Revue
Auteurs : Chemaou El Fihri Bassma - revue prevue dans 6 mois.
