from flask import Flask, request, jsonify
import pickle
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

# Load model, or train it if model.pkl is missing
if os.path.exists("model.pkl"):
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    print("[+] Model loaded")
else:
    print("[!] model.pkl not found. Training AI now...")
    data = pd.read_csv("dataset.csv")
    X = data[["failed_attempts", "login_hour", "new_ip", "fast_attempts", "data_download_mb"]]
    y = data["label"]
    model = RandomForestClassifier()
    model.fit(X, y)
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("[+] Model trained and saved")

@app.route("/")
def home():
    return "HACKWATCH AI is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    features = [[
        data["failed_attempts"],
        data["login_hour"],
        data["new_ip"],
        data["fast_attempts"],
        data["data_download_mb"]
    ]]
    result = int(model.predict(features)[0])

    if result == 1:
        return jsonify({
            "status": "HACKER DETECTED",
            "alert_owner": True,
            "action": "Block login and protect data"
        })
    else:
        return jsonify({
            "status": "NORMAL OWNER",
            "alert_owner": False,
            "action": "Allow login"
        })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
