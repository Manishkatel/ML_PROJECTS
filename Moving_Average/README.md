# Moving Average Forecasting

Uses moving averages to forecast next month's electricity bill and compares how accurate each method is.

## Dataset

Monthly electricity bills from 2016 onwards (53 rows: bill date, on-peak and off-peak usage, usage charge, billed
amount, billing days), loaded from a public URL. The billed amount is the series being forecast.

## Approach

Each method uses the last 3 months to predict the next one (values are shifted by one month so the forecast only
uses the past):

- Simple moving average (window 3)
- Weighted moving average (weights 0.5, 1, 1.5)
- Exponential weighted mean (span 3)
- Exponential smoothing with alpha 0.7 and alpha 0.3

## Results

Root mean squared error of the one-month-ahead forecast:

| Method | RMSE |
|---|---|
| Simple moving average | 70.99 |
| Weighted moving average | 65.83 |
| Exponential weighted mean (span 3) | 64.32 |
| Exponential smoothing, alpha 0.7 | **61.26** |
| Exponential smoothing, alpha 0.3 | 65.22 |

Exponential smoothing with alpha 0.7, which weights recent months most, gives the lowest error.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Moving_Average.ipynb
```

## Folder structure

```
Moving_Average/
├── README.md
├── requirements.txt
└── notebooks/
    └── Moving_Average.ipynb
```

Originally developed in [Moving_Average](https://github.com/Manishkatel/Moving_Average).
