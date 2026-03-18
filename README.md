# 🚀 Placement Prediction using Logistic Regression

## 📌 Overview
This project is part of my Machine Learning learning journey.
In this project, I implemented **Logistic Regression**, which is used for **classification problems**.

Unlike Linear Regression (which predicts numbers), Logistic Regression predicts **categories**, such as:

- Will a student get placed? (Yes / No)
- Is an email spam? (Spam / Not Spam)
- Is a transaction fraud? (True / False)

Here, I built a model to predict whether a student will get placed based on:

- CGPA
- IQ Score

---

## 🧠 Concepts Learned

- Classification vs Regression
- Logistic Regression
- Sigmoid Function
- Decision Boundary
- Train-Test Split
- Accuracy Score
- Confusion Matrix
- Precision & Recall
- Prediction Probability

---

## 📊 Theory

### Problem with Linear Regression
Linear Regression gives output like:

```
y = mx + c
```

But for classification, output must be only:

```
0 or 1
```

Linear regression can give values like 2, -5, etc., which is not valid.

### Solution → Sigmoid Function

Logistic Regression uses **Sigmoid Function**

It converts any number into value between 0 and 1.

```
1 / (1 + e^-x)
```

This creates an **S-shaped curve**.

### Decision Boundary

If probability > 0.5 → Class = 1  
If probability < 0.5 → Class = 0

---

## ⚙️ Project Steps

1. Created dataset using Pandas
2. Selected features (CGPA, IQ)
3. Selected target (Placed / Not Placed)
4. Split data into train & test
5. Trained Logistic Regression model
6. Predicted results
7. Evaluated using accuracy & confusion matrix
8. Tested with new input

---

## 💻 Requirements

Install required libraries

```bash
pip install pandas numpy scikit-learn
```

Run the file

```bash
python placement_predictor.py
```

---

## 📈 Model Evaluation

The model is evaluated using:

- Accuracy Score
- Confusion Matrix
- Classification Report

### Confusion Matrix

|                | Predicted Yes | Predicted No |
|--------------|--------------|-------------|
| Actual Yes   | True Positive |
| Actual No    | True Negative |

Types of results:

- True Positive (TP)
- True Negative (TN)
- False Positive (FP)
- False Negative (FN)

---

## 🎯 Important Interview Topics

### What is Logistic Regression?
A classification algorithm used to predict categories using probability.

### What is Sigmoid Function?
Function that converts values into range 0–1.

### What is Decision Boundary?
Threshold used to decide class (default 0.5).

### What is Confusion Matrix?
Table used to check classification performance.

### Is Accuracy always best?
No.

Example:
If 99 people are healthy and 1 is sick,
Model says all healthy → 99% accuracy
But model failed to detect sick person.

So we use:

- Precision
- Recall
- F1 Score

---

## 🔍 Example Prediction

Input:
```
CGPA = 7.5
IQ = 105
```

Output:
```
Placed / Not Placed
Probability of placement
```

---

## 🎓 Learning Purpose

This project helped me understand:

- How classification works
- How models make decisions
- What happens inside `.fit()`
- How to evaluate ML models

This is part of my **Machine Learning practice for placements**.

---

## 📁 Project Files

```
placement_predictor.py
README.md
```

---

## 👩‍💻 Author

Abitha Pushpalatha  
B.Tech – Artificial Intelligence and Data Science  
Learning Machine Learning step by step