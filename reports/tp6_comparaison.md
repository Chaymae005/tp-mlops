| Critere              | Manuel (TP 3) | H2O AutoML       | FLAML         |
|----------------------|---------------|------------------|---------------|
| F1 sur le jeu test   | A VERIFIER    | 0.8613           | 0.8359        |
| Modele retenu        | A VERIFIER    | Stacked Ensemble | LightGBM      |
| Latence mediane      | non mesuree   | 596 a 618 ms     | 39 a 41 ms    |
| Taille du modele     | A VERIFIER    | 5.2 Mo           | 43 Ko         |
| Dependances en prod  | Python        | Python + Java    | Python        |
|                      |               | + serveur H2O    |               |
| Explicabilite        | moyenne       | faible           | moyenne       |