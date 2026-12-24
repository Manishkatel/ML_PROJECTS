# Movie Recommendation System

A content-based recommender that suggests five similar movies for any movie title. It compares movies by the text of
their tagline and overview, so two movies are "similar" when their descriptions use similar words.

## Dataset

The TMDB 5000 movies dataset (4,803 movies, 20 columns), loaded directly from a public URL in the notebook. Only the
title, tagline, overview and popularity columns are used. After dropping movies with no overview, 4,800 movies remain.
