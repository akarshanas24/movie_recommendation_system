# 🎬 Movie Recommendation System

## 📌 Project Overview

This project builds a **Movie Recommendation System** using **Machine Learning techniques**.
The system suggests movies to users based on similarity between movie rating patterns.

The recommendation engine is built using **collaborative filtering** and **cosine similarity** on the **MovieLens dataset**.

An interactive web interface is developed using **Streamlit**, allowing users to select a movie and receive similar movie recommendations.

---

## 🧠 How the System Works

1. Load movie and rating datasets.
2. Merge datasets using the movie ID.
3. Create a **movie-user rating matrix**.
4. Compute similarity between movies using **cosine similarity**.
5. When a user selects a movie, the system finds the **most similar movies** and recommends them.

---

## 🗂 Dataset

The project uses the **MovieLens dataset**, which contains:

* `movies.csv` → movie titles and genres
* `ratings.csv` → user ratings for movies

Dataset source:
https://grouplens.org/datasets/movielens/

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

---

## ⚙️ Project Structure

```
movie_recommendation_system
│
├── dataset
│   ├── movies.csv
│   └── ratings.csv
│
├── model.py
├── app.py
├── movies.pkl
├── similarity.pkl
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

### 1. Clone the repository

```
git clone https://github.com/yourusername/movie-recommendation-system.git
```

### 2. Navigate to project folder

```
cd movie-recommendation-system
```

### 3. Create virtual environment

```
python -m venv .venv
```

### 4. Activate environment

```
.\.venv\Scripts\Activate
```

### 5. Install dependencies

```
pip install -r requirements.txt
```

### 6. Train the model

```
python model.py
```

### 7. Run the Streamlit application

```
streamlit run app.py
```

---

## 🎯 Features

* Movie recommendation based on user rating similarity
* Collaborative filtering approach
* Cosine similarity algorithm
* Interactive web interface using Streamlit

---

## 📷 Example Output

Select a movie and the system recommends **5 similar movies** based on rating patterns.

Example:

```
Input Movie: Toy Story

Recommended Movies:
• Monsters Inc
• Finding Nemo
• Shrek
• Ice Age
• Cars
```

---

## 📚 Learning Outcomes

Through this project, I learned:

* Data preprocessing using Pandas
* Building recommendation systems
* Using cosine similarity for ML models
* Model serialization using pickle
* Building interactive applications using Streamlit

---

## 👨‍💻 Author

Developed as a Machine Learning project for portfolio and learning purposes.
