# 🎬 Movie Recommendation System

A content-based Movie Recommendation System built using **Python, Machine Learning, and Streamlit**. This application recommends movies similar to the movie selected by the user using cosine similarity.

## 🚀 Overview

Finding movies to watch can be difficult when there are thousands of options available. This project solves that problem by recommending movies based on their content and similarities.

Simply select a movie, and the application suggests 5 similar movies.

## ✨ Features

- 🎥 Search and select movies by title.
- 🤖 Content-based movie recommendations.
- 🎯 Get 5 similar movie suggestions.
- 🖼️ Display movie posters.
- ⚡ Interactive Streamlit web interface.
- 📊 Precomputed cosine similarity for faster recommendations.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| NLTK | Text preprocessing |
| CountVectorizer | Text feature extraction |
| Cosine Similarity | Movie similarity calculation |
| Joblib | Model and data serialization |
| Streamlit | Web application |

## 🧠 How It Works

This project uses a **Content-Based Filtering** approach.

1. **Data Collection:** Movie information is collected and prepared.
2. **Text Preprocessing:** Movie tags are processed to create meaningful text features.
3. **Feature Extraction:** CountVectorizer converts movie tags into numerical vectors.
4. **Similarity Calculation:** Cosine similarity measures the similarity between movie vectors.
5. **Recommendation:** The system finds the 5 most similar movies and displays their posters.

### Recommendation Workflow

```text
Movie Dataset
     ↓
Data Preprocessing
     ↓
Feature Extraction
     ↓
CountVectorizer
     ↓
Cosine Similarity
     ↓
Find Similar Movies
     ↓
Top 5 Recommendations
```

## 📁 Project Structure

```text
recommendation-system/
│
├── movie recommendation system/
│   ├── app.py
│   ├── movies_list.pkl
│   ├── similarity.pkl
│   ├── requirements.txt
│   │
│   └── screenshots/
│       ├── home.png
│       └── recommendations.png
│
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yash-sharma2004/recommendation-system.git
```

### 2. Navigate to the Project

```bash
cd recommendation-system
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r "movie recommendation system/requirements.txt"
```

### 5. Add the Similarity File

The `similarity.pkl` file is not included in this repository because of its large size.

Obtain the file separately and place it inside:

```text
movie recommendation system/
```

### 6. Run the Application

```bash
streamlit run "movie recommendation system/app.py"
```

## 📸 Screenshots

### Home Page

![Home Page](movie%20recommendation%20system/screenshots/home.png)

### Movie Recommendations

![Recommendations](movie%20recommendation%20system/screenshots/recommendations.png)

*Add your actual application screenshots to the screenshots folder.*

## 🔮 Future Improvements

- Add movie genre and rating filters.
- Improve recommendation quality.
- Add user-based personalized recommendations.
- Optimize similarity matrix storage.
- Deploy the application online.

## 👨‍💻 Author

**Yash Sharma**

Final-Year B.Tech Student | Data Science

**GitHub:** [yash-sharma2004](https://github.com/yash-sharma2004)

---

⭐ If you find this project interesting, consider giving it a star!