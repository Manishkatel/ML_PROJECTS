# Drinking Water Potability Prediction

Predicts whether a water sample is safe to drink from its chemical and physical measurements.

## Dataset

[`data/drinking_water_potability.csv`](data/drinking_water_potability.csv): water quality metrics for 3,276 water
bodies: pH, hardness, solids, chloramines, sulfate, conductivity, organic carbon, trihalomethanes, turbidity, and the
label `Potability` (1 = safe to drink).

## Approach

1. Fill the missing values of pH, sulfate and trihalomethanes with the column mean.
2. Explore the data with count plots, pairplots, box plots and a correlation heatmap.
3. Rank the features with an extra-trees classifier.
4. Split 70 / 30 and train logistic regression, a support vector machine and a random forest, reporting the
   classification report, ROC AUC and confusion matrix for each.
5. Run H2O AutoML (up to 10 models, 300 seconds, 2-fold cross-validation) on an 80 / 20 split, look at the
   leaderboard and the stacked ensemble, and predict on the test split.

The saved notebook has no cell outputs, so run it to see the scores.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Drinking_Water_Potability_Prediction.ipynb
```

The notebook was written for Google Colab and reads the CSV from Google Drive. Locally, change the two
`read_csv` / `import_file` paths to `../data/drinking_water_potability.csv`. H2O needs Java.

## Folder structure

```
Drinking_Water_Potability_Prediction/
├── README.md
├── requirements.txt
├── data/
│   └── drinking_water_potability.csv
└── notebooks/
    └── Drinking_Water_Potability_Prediction.ipynb
```

Originally developed in [Drinkingwater_Potabiltiy_Prediction](https://github.com/Manishkatel/Drinkingwater_Potabiltiy_Prediction).
