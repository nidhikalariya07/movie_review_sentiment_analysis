# 🎬 Movie Review Sentiment Analysis

A machine learning web app that reads a movie review and predicts whether its sentiment is **positive 😊** or **negative 😞**.

The model is trained on IMDB movie reviews using a bag-of-words representation and a Random Forest classifier, and it's served through a simple Flask web interface.

## ✨ Features

- 📝 Paste any movie review into a web form
- ⚡ Get an instant positive or negative prediction
- 🧹 Automatic text cleaning (HTML removal, lowercasing, stopword removal)
- 🎨 Clean, responsive interface built with Bootstrap

## 🛠️ Tech Stack

- **Language:** Python
- **Machine Learning:** scikit-learn (CountVectorizer, RandomForestClassifier, LabelEncoder)
- **NLP:** NLTK (stopwords)
- **Web Framework:** Flask
- **Frontend:** HTML, Bootstrap 5
- **Model Persistence:** joblib

## 📂 Project Structure

```
.
├── app.py                       # Flask app: loads the model and serves predictions
├── templates/
│   └── index.html               # Web form and result page
├── text-classification.ipynb    # Data cleaning, training and evaluation
├── text_classification.joblib   # Saved model, vectorizer and label encoder
└── requirements.txt             # Python dependencies
```

## 🔍 How It Works

1. **Clean:** Remove HTML tags, convert text to lowercase, and drop English stopwords.
2. **Vectorize:** Convert the text into word-count features with `CountVectorizer`.
3. **Classify:** A Random Forest model predicts the sentiment.
4. **Display:** The Flask app shows the result on the page.

## 📊 Dataset and Results

- **Dataset:** IMDB movie reviews (first 10,000 rows used, 13 duplicates removed, leaving 9,987 reviews)
- **Split:** 80% training, 20% testing (`random_state=2`)
- **Model:** Random Forest with bag-of-words features
- **Test Accuracy:** ~84% 🎯

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/nidhikalariya07/movie_review_sentiment_analysis.git
cd movie_review_sentiment_analysis
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the app**

```bash
python app.py
```

**5. Open the app**

Go to `http://127.0.0.1:5000` in your browser.

> 💡 On the first run, NLTK downloads the stopwords corpus, so you need an internet connection.

## 🚀 Usage

1. Type or paste a movie review into the text box.
2. Click **Analyze Sentiment**.
3. See the prediction: positive 😊 or negative 😞.

## 🔮 Future Improvements

- [ ] Try TF-IDF vectorization
- [ ] Experiment with transformer models such as BERT
- [ ] Handle sarcasm and negation more effectively
- [ ] Deploy the app online

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

## 📄 License

Add your license here (for example, MIT).
