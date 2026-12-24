# E-commerce Product Recommendation from Reviews

Predicts whether a customer rates a women's clothing product highly (4 or 5 stars) from the text of their review, and
shows how much each kind of text feature helps.

## Dataset

The [Women's E-Commerce Clothing Reviews](https://www.kaggle.com/nicapotato/womens-ecommerce-clothing-reviews)
dataset from Kaggle, loaded from a public URL. The review title and text are joined into one review, ratings above 3
become 1 (good) and the rest 0 (bad). After removing empty reviews, 22,642 remain: 17,449 good and 5,193 bad. They are
split 75 / 25 into 16,981 training and 5,661 test reviews.
