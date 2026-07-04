# News Text Classifier

A Machine Learning based News Text Classification project built using Python and Scikit-Learn.

The model classifies news articles into different categories such as:

- World
- Sports
- Business
- Sci/Tech

## Features

- Text preprocessing using CountVectorizer
- Classification using Logistic Regression
- Predict category for custom user input
- Calculate model accuracy using a separate script
- Uses a virtual environment for dependency management

## Project Structure

news-classifier/
│
├── train.py
├── predict.py
├── accuracy.py
├── train.csv
├── test.csv
├── model.pkl
├── vectorizer.pkl
├── requirements.txt
└── README.md

## Dataset

Dataset used: AG News Classification Dataset

Download Dataset:
https://www.kaggle.com/datasets/amananandrai/ag-news-classification-dataset

Place the following files in the project folder:

- train.csv
- test.csv

## Installation

Create virtual environment:

python -m venv .venv

Activate virtual environment:

Windows:
.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## Train the model

python train.py

## Check accuracy

python accuracy.py

## Make predictions

python predict.py

Example:

Enter a sentence:
India wins cricket world cup final

Output:
Sports

## Model Used

- CountVectorizer
- Logistic Regression

## Accuracy

Current model accuracy:

98.07%

## Author

Arman Kaur
