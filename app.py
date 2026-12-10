
from flask import Flask, render_template, request
import joblib
import re
from nltk.corpus import stopwords
import nltk

app = Flask(__name__)

# Load everything from one file
data = joblib.load("text_classification.joblib")

model = data['model']
cv = data['vectorizer']
encoder = data['encoder']

# Load stopwords
nltk.download('stopwords', quiet=True)
sw_list = stopwords.words('english')

@app.route('/', methods=['GET', 'POST'])
def home():

    sentiment = None
    review = ""

    if request.method == 'POST':

        review = request.form['text']

        if review.strip():

            # Text cleaning
            text = re.sub('<.*?>', '', review)
            text = text.lower()

            words = text.split()
            words = [word for word in words if word not in sw_list]

            text = " ".join(words)

            # Convert text into numerical features
            text_vector = cv.transform([text])

            # Predict
            prediction = model.predict(text_vector)

            result = encoder.inverse_transform(prediction)[0]
            sentiment = "Positive 😊" if int(result) == 1 else "Negative 😞"

        else:
            sentiment = "Please enter a review!"

    return render_template(
        'index.html',
        sentiment=sentiment,
        review=review
    )

if __name__ == '__main__':
    app.run(debug=True)