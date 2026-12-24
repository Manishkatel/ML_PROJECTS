# Car Selling Price Prediction

Predicts the selling price of a used car from its age, mileage, engine, power and other details.

## Dataset

[`data/car_details.csv`](data/car_details.csv): 8,128 used car listings with name, year, selling price, kilometres
driven, fuel, seller type, transmission, owner, mileage, engine, max power, torque and seats. Rows with missing values
are dropped, leaving 7,906.

## Approach

1. Extract numbers from text columns: torque RPM from `torque`, km per litre from `mileage`, CC from `engine` and bhp
   from `max_power`.
2. Encode transmission, seller type and fuel as integers and the owner type as dummy columns.
3. Check correlations with a heatmap: selling price is most correlated with max power.
4. Train on the first 3,000 rows with an 80 / 20 split.
5. Fit a random forest (300 trees) and a linear regression, and save the random forest with `pickle`.

## Results

| Model | R² train | R² test |
|---|---|---|
| Random forest | 0.9918 | **0.9706** |
| Linear regression | 0.69 | 0.67 |

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Car_Selling_Price_Prediction.ipynb
```

The notebook was written for Google Colab and reads the CSV from Google Drive. Locally, change the path in
`pd.read_csv` to `../data/car_details.csv` and the pickle path to a local folder.

The original repository also linked a Django site (`mysite`) that served the model. It was stored as a git submodule
pointer without its files, so it is not included here.

## Folder structure

```
Car_Selling_Price_Prediction/
├── README.md
├── requirements.txt
├── data/
│   └── car_details.csv
└── notebooks/
    └── Car_Selling_Price_Prediction.ipynb
```

Originally developed in [Car_SellingPrice_Pred](https://github.com/Manishkatel/Car_SellingPrice_Pred).
