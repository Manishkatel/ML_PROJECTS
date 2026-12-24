# Time Series Forecasting with Auto ARIMA

Forecasts New York City's monthly energy demand with a seasonal ARIMA model whose orders are found automatically.

## Dataset

Hourly NYC energy consumption from 2012 to 2017 (49,205 rows: timestamp, demand, precipitation, temperature), loaded
from a public URL. Missing demand and temperature values are forward-filled, and the series is resampled to monthly
means.

## Approach

1. Plot the hourly series with an interactive Plotly range slider.
2. Resample to monthly averages.
3. Search seasonal ARIMA orders with `pmdarima.auto_arima` (seasonal period 12, ADF test, stepwise search on AIC).
4. Train on January 2012 to April 2017 and forecast the next 4 months, then 8 months with confidence intervals.
5. Check the residuals with the model's diagnostic plots.

## Results

The selected model is ARIMA(1,0,1)(1,0,0)[12]. Forecast against actual demand:

| Month | Actual | Forecast |
|---|---|---|
| May 2017 | 5,421.8 | 6,526.3 |
| June 2017 | 6,598.0 | 7,514.4 |
| July 2017 | 7,306.9 | 8,694.6 |
| August 2017 | 6,711.7 | 8,938.7 |

The forecast follows the summer peak but runs above the actual demand.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Time_Series_Auto_ARIMA.ipynb
```

## Folder structure

```
Time_Series_Auto_ARIMA/
├── README.md
├── requirements.txt
└── notebooks/
    └── Time_Series_Auto_ARIMA.ipynb
```

Originally developed in [Time_Series_Auto_Arima](https://github.com/Manishkatel/Time_Series_Auto_Arima).
