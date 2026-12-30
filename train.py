import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

# Load dataset
data = pd.read_csv("dataset.csv")

# Features and label
X = data[["failed_attempts", "login_hour", "new_ip", "fast_attempts", "data_download_mb"]]
y = data["label"]

# Split: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train AI model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Test accuracy
prediction = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, prediction))

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved as model.pkl")

# Test with hacker example
hacker = [[5, 2, 1, 1, 80]]
print("Hacker test:", model.predict(hacker))

# Test with normal owner
owner = [[0, 10, 0, 0, 2]]
print("Owner test:", model.predict(owner))
