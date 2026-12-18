
from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)


def analyze_sentiment(text):
    analysis = TextBlob(text)

    polarity = analysis.sentiment.polarity
    subjectivity = analysis.sentiment.subjectivity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, polarity, subjectivity


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    user_text = ""

    if request.method == "POST":
        user_text = request.form.get("text", "").strip()

        if not user_text:
            error = "Please enter some text to analyze."
        else:
            sentiment, polarity, subjectivity = analyze_sentiment(user_text)

            result = {
                "sentiment": sentiment,
                "polarity": round(polarity, 3),
                "subjectivity": round(subjectivity, 3)
            }

    return render_template(
        "index.html",
        result=result,
        error=error,
        user_text=user_text
    )


if __name__ == "__main__":
    app.run(debug=True)
