# Pollution Analysis

An exploratory time-series analysis of air quality: how PM2.5 and the other pollutants change over hours, months and
years, and how they relate to the weather.

## Dataset

The Beijing Multi-Site Air Quality dataset from the UCI Machine Learning Repository (PRSA, March 2013 to February
2017). The notebook downloads the zip file and uses the Dingling station: 35,064 hourly rows with PM2.5, PM10, SO2,
NO2, CO, O3, temperature, pressure, dew point, rain, wind direction and wind speed.

## Approach

1. Parse year, month, day and hour into one datetime index.
2. Slice and plot the series by date range, with interactive Plotly line charts that have a range slider.
3. Group by month to compare PM2.5 and temperature across the year.
4. Look at lag plots (1 hour to 1 year) and autocorrelation plots of temperature and PM2.5, raw and resampled monthly.
5. Compare pollutants with a pairplot and a Pearson correlation heatmap, and PM2.5 by wind direction.

## Findings

- PM2.5 is most strongly correlated with CO (0.80) and NO2 (0.72), and slightly negatively with O3 (-0.10).
- The highest hourly PM2.5 in 2014-2016 was 881, in February.
- Missing values per column range from 43 (wind speed) to 2,012 (CO) out of 35,064 rows.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Pollution_Analysis.ipynb
```

The notebook downloads the data to `/tmp/aq`. On Windows, change that path to a local folder.

## Folder structure

```
Pollution_Analysis/
├── README.md
├── requirements.txt
└── notebooks/
    └── Pollution_Analysis.ipynb
```

Originally developed in [Pollution_Analysis_Project](https://github.com/Manishkatel/Pollution_Analysis_Project).
