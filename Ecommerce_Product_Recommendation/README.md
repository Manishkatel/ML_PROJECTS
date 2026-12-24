# E-commerce Product Recommendation from Reviews

Predicts whether a customer rates a women's clothing product highly (4 or 5 stars) from the text of their review, and
shows how much each kind of text feature helps.

## Dataset

The [Women's E-Commerce Clothing Reviews](https://www.kaggle.com/nicapotato/womens-ecommerce-clothing-reviews)
dataset from Kaggle, loaded from a public URL. The review title and text are joined into one review, ratings above 3
become 1 (good) and the rest 0 (bad). After removing empty reviews, 22,642 remain: 17,449 good and 5,193 bad. They are
split 75 / 25 into 16,981 training and 5,661 test reviews.

## Approach

A logistic regression model is trained three times, each time with more features:

1. **Count features:** character count, word count, word density, punctuation, title-case words and upper-case words.
2. **Sentiment features:** TextBlob polarity and subjectivity added to the counts.
3. **Bag of words:** the reviews are cleaned (contractions expanded, Porter stemming, stop words removed but "no",
   "not" and "but" kept) and turned into unigram counts, added to the features above.

## Results

On the 5,661 test reviews:

| Features | Accuracy | F1 bad reviews | F1 good reviews |
|---|---|---|---|
| Counts only | 0.78 | 0.00 | 0.87 |
| + Sentiment | 0.81 | 0.38 | 0.89 |
| + Bag of words | **0.88** | **0.73** | **0.93** |

With the count features alone the model predicts every review as good. Sentiment helps a little, and the bag of words
features lift the precision on bad reviews to 0.76.

The second notebook, `Sentiment_Analysis.ipynb`, is a small three-class sentiment test (negative, neutral, positive)
on 26 hotel reviews with TF-IDF, a decision tree and naive Bayes. Its test set has only 5 reviews, so its scores
(decision tree 0.60, naive Bayes 0.00) are not meaningful.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Product_Rating_from_Reviews.ipynb
```

The main notebook downloads its data. `Sentiment_Analysis.ipynb` asks for a `reviews.csv` file through Google Colab's
upload; locally, read the file from a path instead.

## Folder structure

```
Ecommerce_Product_Recommendation/
├── README.md
├── requirements.txt
└── notebooks/
    ├── Product_Rating_from_Reviews.ipynb
    └── Sentiment_Analysis.ipynb
```

Originally developed in [Ecommerce_Product_Recommendation_Using_Reviews](https://github.com/Manishkatel/Ecommerce_Product_Recommendation_Using_Reviews).
