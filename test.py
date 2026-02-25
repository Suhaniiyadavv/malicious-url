import requests

url = "http://127.0.0.1:5000/predict"
data = {"url": "http://example.com"}

response = requests.post(url, json=data)

print("Raw Response Text:", response.text)
print("Status Code:", response.status_code)

try:
    print("Prediction:", response.json())
except Exception as e:
    print("❌ JSON Decode Error:", e)

