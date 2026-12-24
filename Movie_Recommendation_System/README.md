# Movie Recommendation System

A content-based recommender that suggests five similar movies for any movie title. It compares movies by the text of
their tagline and overview, so two movies are "similar" when their descriptions use similar words.

## Dataset

The TMDB 5000 movies dataset (4,803 movies, 20 columns), loaded directly from a public URL in the notebook. Only the
title, tagline, overview and popularity columns are used. After dropping movies with no overview, 4,800 movies remain.

## Approach

1. Join each movie's tagline and overview into one description.
2. Normalize the text: lower case, remove special characters, expand contractions, tokenize with NLTK and remove
   English stop words.
3. Turn the descriptions into TF-IDF vectors with unigrams and bigrams (`min_df=2`), giving a 4,800 x 20,471 matrix.
4. Compute the cosine similarity between every pair of movies.
5. `movie_recommender(title)` returns the five movies with the highest similarity to the given title.

## Results

For *Minions*, the most popular movie in the data, the recommender returns *Despicable Me 2*, *Despicable Me*,
*Teenage Mutant Ninja Turtles: Out of the Shadows*, *Superman* and *Rise of the Guardians*. The notebook prints the
top five recommendations for 15 popular movies, including *Interstellar*, *The Dark Knight* and *Pulp Fiction*.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Movie_Recommendation_System.ipynb
```

The notebook downloads the dataset and the NLTK data it needs, so no files have to be added. It also runs on Google
Colab.

## Folder structure

```
Movie_Recommendation_System/
├── README.md
├── requirements.txt
└── notebooks/
    └── Movie_Recommendation_System.ipynb
```

Originally developed in [Movie_Recommendation_Model](https://github.com/Manishkatel/Movie_Recommendation_Model).
