# 🎬 Content-Based Movie Recommendation System

## Project Overview

This project is a content-based movie recommendation system that recommends movies similar to a movie selected by the user.

The system uses movie metadata such as genres, keywords, overview, top actors, and director to determine movie similarity.

## Objective

The objective is to help users discover movies similar to movies they already like without requiring user rating or user behavior history.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle

## Methodology

The project follows this pipeline:

Dataset
→ Data Merging
→ Data Preprocessing
→ Feature Extraction
→ Tags Creation
→ CountVectorizer
→ Cosine Similarity
→ Similarity Matrix
→ Top-10 Recommendations

## Feature Engineering

The following movie information is used:

- Movie Overview
- Genres
- Keywords
- Top 3 Actors
- Director

These features are combined into a single `tags` column.

## Recommendation Approach

The project uses **Content-Based Filtering**.

`CountVectorizer` converts the movie tags into numerical feature vectors.

Then **Cosine Similarity** is used to calculate similarity between movies.

When a user selects a movie, the system finds the most similar movies and returns the **Top 10 recommendations**.

## Application

The recommendation system is implemented using **Streamlit**, providing an interactive interface where users can select a movie and receive recommendations.


├── README.md
└── requirements.txt
