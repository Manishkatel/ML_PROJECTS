# Plotly Visualizations

A walk through the options of Plotly Express bar charts, using prison population data.

## Dataset

`Caste.csv` from the dphi-official datasets: prisoners in Indian states by year, gender and caste, with counts of
convicts, under-trial prisoners, detenues and others. The notebook uses the rows for Maharashtra and also sums them by
year and gender.

## What the notebook shows

- Vertical and horizontal bar charts of convicts by year, coloured by gender
- The `relative`, `overlay` and `group` bar modes
- Opacity, custom colour maps (`color_discrete_map`) and continuous colour scales
- Hover data, text labels and facets on the same data

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Plotly_Visualizations.ipynb
```

The charts are interactive, so they show when the notebook is run; GitHub's notebook preview does not display them.

## Folder structure

```
Plotly_Visualizations/
├── README.md
├── requirements.txt
└── notebooks/
    └── Plotly_Visualizations.ipynb
```

Originally developed in [plotly_project](https://github.com/Manishkatel/plotly_project).
