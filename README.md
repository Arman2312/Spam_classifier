# 📩 Spam Message Classifier

A simple Machine Learning project that detects whether a message is **Spam** or **Safe (Ham)** using **Python** and **Scikit-learn**.

This project uses **Natural Language Processing (NLP)** techniques to convert text into numerical data and classify messages with high accuracy.

---

## 🚀 Features

* Detects Spam and Safe messages
* Text preprocessing using `CountVectorizer`
* Machine Learning model using `LogisticRegression`
* User input prediction system
* Model saving using `Joblib`
* Accuracy testing support
* Beginner-friendly project

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Joblib

---

## 📂 Project Structure

```bash
Spam-Classifier/
│
├── train.py            # Train the machine learning model
├── predict.py          # Predict whether message is spam or safe
├── accuracy.py         # Check model accuracy
├── model.pkl           # Saved trained model
├── vectorizer.pkl      # Saved CountVectorizer
├── requirements.txt    # Required libraries
└── README.md
```

---

## 📊 Dataset Used

This project uses the dataset from Kaggle:

🔗 https://www.kaggle.com/datasets/amananandrai/ag-news-classification-dataset

> Dataset files are not included in this repository.

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/spam-classifier.git
cd spam-classifier
```

Install required libraries:

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

```bash
python train.py
```

---

## 🔍 Predict a Message

Run:

```bash
python predict.py
```

Example:

Enter a sentence: Congratulations! You won a free iPhone

Output:

Result: Spam


---

## 📈 Model Accuracy

The Logistic Regression model achieved an accuracy of **98.07%** on the test dataset.

Model Accuracy: 98.07%

---

## 🧠 Machine Learning Workflow

1. Load dataset
2. Convert text into numerical vectors
3. Train Logistic Regression model
4. Save trained model and vectorizer
5. Predict whether a message is Spam or Safe

---

## 📌 Note

* `.venv` folder is excluded from the repository.
* Dataset files are excluded from the repository.
* The model only classifies messages as **Spam** or **Safe**.

---

## 👨‍💻 Author

Developed by Arman Kaur
