from flask import Flask, request, jsonify
import joblib
import pandas as pd
from features.explain import explain_features
from flask import render_template
from features.url_features import extract_url_features

MODEL_PATH = "model/phishing_model.pkl"

app = Flask(__name__)

# Load model once at startup
model = joblib.load(MODEL_PATH)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL not provided"}), 400

    url = data["url"]

    try:
        features = extract_url_features(url)
        X = pd.DataFrame([features])
        reasons = explain_features(features)

        prediction = model.predict(X)[0]
        probability = model.predict_proba(X)[0][prediction]

        return jsonify({
    "url": url,
    "prediction": "Phishing" if prediction == 1 else "Legitimate",
    "confidence": round(float(probability), 3),
    "reasons": reasons
})

    except Exception as e:
        return jsonify({"error": str(e)}), 500



if __name__ == "__main__":
    app.run(debug=True)