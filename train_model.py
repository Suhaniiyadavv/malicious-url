import pandas as pd
import re
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# Load the dataset
df = pd.read_csv('malicious_urls.csv')

# Drop missing rows
df = df.dropna()

# Encode labels
label_mapping = {
    'benign': 0,
    'defacement': 1,
    'phishing': 2,
    'malware': 3
}
df['label'] = df['type'].map(label_mapping)

# Feature extraction
def extract_features(url):
    return [
        len(url),
        url.count('@'),
        url.count('-'),
        url.count('https'),
        url.count('http'),
        url.count('.'),
        len(re.findall(r'\d', url)),
        len(re.findall(r'[^\w]', url))
    ]

# Apply feature extraction
X = df['url'].apply(extract_features).tolist()
y = df['label']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred, target_names=label_mapping.keys()))

# Save model
joblib.dump(model, 'phishing_model.pkl')
print("✅ Model saved as phishing_model.pkl")
