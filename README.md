# ML Projects

My machine learning projects in one place: recommendation systems, time-series forecasting, hidden Markov models, computer vision,
classification and regression, data visualization, and deploying a model as a web app. Each project has its own
folder with a README (what it does, the data, the approach, the results and how to run it), a `requirements.txt`
and its notebooks.

## Projects

| # | Project | What it does | Main techniques |
|---|---|---|---|
| 1 | [Movie Recommendation System](Movie_Recommendation_System) | Content-based movie recommender using TF-IDF and cosine similarity on movie descriptions | NLTK, TF-IDF, cosine similarity |
| 2 | [Pollution Analysis](Pollution_Analysis) | Exploratory time-series analysis of hourly air pollution data from the Dingling station in Beijing | pandas time series, Plotly, autocorrelation |
| 3 | [Face Mask Detection](Face_Mask_Detection) | Detects faces with an OpenCV Haar cascade and classifies them as with or without a mask | OpenCV, Haar cascade, logistic regression |
| 4 | [Time Series Forecasting with Auto ARIMA](Time_Series_Auto_ARIMA) | Forecasts monthly New York City energy demand with a seasonal ARIMA chosen by auto_arima | pmdarima auto_arima, SARIMA |
| 5 | [Moving Average Forecasting](Moving_Average) | Compares simple, weighted and exponential moving averages for forecasting a monthly electricity bill | SMA, WMA, EWM, exponential smoothing |
| 6 | [Plotly Visualizations](Plotly_Visualizations) | Interactive Plotly bar charts of Indian prison population data by year, gender and caste | Plotly Express |
| 7 | [Digital Image Processing](Digital_Image_Processing) | Basic image processing with OpenCV: grayscale, gradients, negatives, thresholding, colour masks and blurring | OpenCV, NumPy |
| 8 | [Drinking Water Potability Prediction](Drinking_Water_Potability_Prediction) | Predicts whether water is safe to drink from 9 quality measures, with scikit-learn models and H2O AutoML | Logistic regression, SVM, random forest, H2O AutoML |
| 9 | [Car Selling Price Prediction](Car_Selling_Price_Prediction) | Predicts used car selling prices with a random forest and compares it with linear regression | Feature extraction, random forest, linear regression |
| 10 | [ML Model Deployment](ML_Model_Deployment) | A Flask BMI calculator packaged with Docker and Kubernetes files, as a template for deploying models | Flask, Docker, gunicorn, Kubernetes |
| 11 | [E-commerce Product Recommendation from Reviews](Ecommerce_Product_Recommendation) | Predicts whether a customer recommends a clothing product from the text of their review | Text features, TextBlob sentiment, bag of words, logistic regression |
| 12 | [Hidden Markov Model](Hidden_Markov_Model) | Trains a 2-state hidden Markov model with Baum-Welch and scores new sequences | hmmlearn, Baum-Welch, forward algorithm |

## Repository layout

```
ML_PROJECTS/
├── README.md
├── .gitignore
├── Movie_Recommendation_System/
├── Pollution_Analysis/
├── Face_Mask_Detection/
├── Time_Series_Auto_ARIMA/
├── Moving_Average/
├── Plotly_Visualizations/
├── Digital_Image_Processing/
├── Drinking_Water_Potability_Prediction/
├── Car_Selling_Price_Prediction/
├── ML_Model_Deployment/
├── Ecommerce_Product_Recommendation/
├── Hidden_Markov_Model/
```

Inside each project, notebooks are in `notebooks/` and datasets that are small enough to keep are in `data/`. Most
notebooks download their data themselves.

## Running a project

Set up a virtual environment first, so each project's packages stay separate:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

Then install and open the project you want:

```bash
git clone https://github.com/Manishkatel/ML_PROJECTS.git
cd ML_PROJECTS/<project folder>
pip install -r requirements.txt
jupyter notebook
```

Several notebooks were written in Google Colab and read data from Google Drive or upload files with
`files.upload()`. The README of each project says which paths to change to run it locally.
