import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    precision_score,
    recall_score,
    f1_score
)

data = {
    'MonthlyCharge': [50, 80, 70, 40, 90, 60, 100, 85, 45, 75],
    'ContractLength': [12, 6, 24, 12, 3, 18, 24, 6, 12, 18],
    'Age': [30, 25, 40, 35, 28, 50, 45, 32, 29, 55],
    'Churn': [0, 1, 0, 0, 1, 0, 0, 1, 0, 0]  # 0 = No Churn, 1 = Churn
}

df = pd.DataFrame(data)
print("::::: RAW DATA :::::")
print(df)
print("\n")

X = df[['MonthlyCharge', 'ContractLength', 'Age']]
y = df['Churn']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(" DATA SPLITTING")
print(f"Training samples: {len(X_train)}")
print(f"Test samples: {len(X_test)}")
print("\n")

model = LogisticRegression()
model.fit(X_train, y_train)


y_pred = model.predict(X_test)          
y_proba = model.predict_proba(X_test)   

print(":::::: PREDICTIONS ::::::")
print("Predicted classes:", y_pred)
print("Predicted probabilities:\n", y_proba)
print("\n")

accuracy = accuracy_score(y_test, y_pred)
print(f"1. Accuracy: {accuracy:.4f}")

cm = confusion_matrix(y_test, y_pred)
print(f"2. Confusion Matrix:\n{cm}")

precision = precision_score(y_test, y_pred)
print(f"3. Precision: {precision:.4f}")

recall = recall_score(y_test, y_pred)
print(f"4. Recall: {recall:.4f}")

f1 = f1_score(y_test, y_pred)
print(f"5. F1-Score: {f1:.4f}")

report = classification_report(y_test, y_pred, target_names=['No Churn', 'Churn'])
print(f"6. Classification Report:\n{report}")

coef_df = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': model.coef_[0],
    'Odds Ratio': np.exp(model.coef_[0])
})
print("::::::::: MODEL COEFFICIENTS ::::::")
print(coef_df)
print("\nInterpretation:")
print("::Positive coefficient → higher feature value increases churn risk::")
print("::Negative coefficient → higher feature value decreases churn risk::")
print("::Odds Ratio > 1 → increases odds of churn; < 1 → decreases odds::")
print("\n")


cv_scores = cross_val_score(model, X, y, cv=3, scoring='accuracy')
print("::::: CROSS-VALIDATION (3-Fold) :::::")
print(f"Cross-validation accuracy scores: {cv_scores}")
print(f"Mean accuracy: {cv_scores.mean():.4f}")
print(f"Standard deviation: {cv_scores.std():.4f}")