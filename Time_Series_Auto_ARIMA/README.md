# Time Series Forecasting with Auto ARIMA

Forecasts New York City's monthly energy demand with a seasonal ARIMA model whose orders are found automatically.

## Dataset

Hourly NYC energy consumption from 2012 to 2017 (49,205 rows: timestamp, demand, precipitation, temperature), loaded
from a public URL. Missing demand and temperature values are forward-filled, and the series is resampled to monthly
means.
