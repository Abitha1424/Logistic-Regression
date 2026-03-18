import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. THE DATA
# 1 = Placed, 0 = Not Placed
data = {
    'CGPA': [8.5, 7.2, 6.5, 9.0, 5.5, 8.1, 7.8, 6.9, 9.2, 5.1, 8.8, 6.1, 7.4, 7.9, 5.9],
    'IQ': [110, 100, 90, 120, 85, 105, 115, 95, 125, 80, 118, 92, 108, 110, 88],
    'Placed': [1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0]
}
df = pd.DataFrame(data)

# 2. FEATURES AND TARGET
X = df[['CGPA', 'IQ']] # Independent
y = df['Placed']       # Dependent (Category)

# 3. SPLIT DATA
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. INITIALIZE & TRAIN LOGISTIC REGRESSION
model = LogisticRegression()
model.fit(X_train, y_train)

# 5. PREDICTION
y_pred = model.predict(X_test)

# 6. EVALUATION (The Interview Part)
print("--- Model Evaluation ---")
print(f"Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nDetailed Report:")
print(classification_report(y_test, y_pred))

# 7. TEST WITH NEW DATA
def will_i_get_placed(cgpa, iq):
    prediction = model.predict([[cgpa, iq]])
    probability = model.predict_proba([[cgpa, iq]]) # Shows % chance
    result = "Placed! 🎉" if prediction[0] == 1 else "Not Placed ❌"
    print(f"\nResult for CGPA {cgpa}, IQ {iq}: {result}")
    print(f"Probability of Placement: {probability[0][1]*100:.2f}%")

will_i_get_placed(7.5, 105)