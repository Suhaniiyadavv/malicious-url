from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import re

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Load the trained model
model = joblib.load("phishing_model.pkl")

# Feature extraction function
def extract_features(url):
    return [
        len(url),                      # Feature 1: URL length
        url.count('@'),               # Feature 2: Count of '@'
        url.count('-'),               # Feature 3: Count of '-'
        url.count('https'),           # Feature 4: Count of 'https'
        url.count('http'),            # Feature 5: Count of 'http'
        url.count('.'),               # Feature 6: Count of '.'
        len(re.findall(r'\d', url)),  # Feature 7: Digit count
        len(re.findall(r'[^\w]', url))  # Feature 8: Special character count
    ]

# Label mapping
label_map = {
    0: 'benign',
    1: 'defacement',
    2: 'phishing',
    3: 'malware'
}

# Prediction endpoint
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    url = data.get('url')

    if not url:
        return jsonify({'error': 'No URL provided'}), 400

    features = [extract_features(url)]
    prediction = model.predict(features)[0]

    result = label_map.get(int(prediction), "unknown")
    return jsonify({'prediction': result})

# Run the Flask app
if __name__ == '__main__':
    app.run(debug=True)
