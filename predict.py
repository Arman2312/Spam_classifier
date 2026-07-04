import joblib

# Load saved model
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Take input from user
text = input("Enter a sentence: ")

# Convert text
text = vectorizer.transform([text])

# Predict
result = model.predict(text)

print("Result:", result[0])