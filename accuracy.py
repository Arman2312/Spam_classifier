import pandas as pd
import joblib
from sklearn.metrics import accuracy_score

# Load model and vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Load test dataset
test_data = pd.read_csv("test.csv", sep=";")

# Features and labels
X_test = test_data["text"]
y_test = test_data["label"]

# Convert text to vectors
X_test = vectorizer.transform(X_test)

# Make predictions
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", round(accuracy * 100, 2), "%")