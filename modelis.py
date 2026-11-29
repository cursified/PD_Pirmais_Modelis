"""modelis.py - trains a model on the cleaned data (tirs.csv) and compares it with a baseline.

Run tirisana.py first so that tirs.csv exists.
"""
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split

BASE = Path(__file__).parent

# The model uses the cleaned dataset (tirs.csv), not the original CSV.
df = pd.read_csv(BASE / "tirs.csv")

# Target: what the model tries to predict (1 = machine failed, 0 = machine worked normally).
y = df["machine_failure"]

# Features: only the measurements and machine type. The id columns carry no information, and the
# failure-mode columns (twf, hdf, pwf, osf, rnf) are NOT used because they reveal the answer directly.
X = df[["type", "air_temp_k", "process_temp_k", "rot_speed_rpm", "torque_nm", "tool_wear_min"]]
X = pd.get_dummies(X, columns=["type"], dtype=int)   # turn the letters L/M/H into 0/1 columns

# 80% of the rows are used for training and 20% for testing; stratify keeps the failure share equal in both parts.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# One scikit-learn model is trained, and only on the training part.
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Accuracy is measured on the test part, which the model has never seen.
predictions = model.predict(X_test)
model_accuracy = accuracy_score(y_test, predictions)

# The baseline always predicts the most common class of the training set; the same test set is used to score it.
majority_class = y_train.mode()[0]
baseline_predictions = [majority_class] * len(y_test)
baseline_accuracy = accuracy_score(y_test, baseline_predictions)

print(f"Training rows: {len(X_train)}, test rows: {len(X_test)}")
print(f"Model accuracy:    {model_accuracy * 100:.2f}%")
print(f"Baseline accuracy: {baseline_accuracy * 100:.2f}%")
if model_accuracy > baseline_accuracy:
    print("The model outperforms the baseline.")
else:
    print("The model does NOT outperform the baseline.")

# Extra detail for the report: the two kinds of mistake (false alarms and missed failures).
tn, fp, fn, tp = confusion_matrix(y_test, predictions).ravel()
print()
print("Confusion matrix on the test set:")
print(f"  Correct 'normal':          {tn}")
print(f"  False alarms (FP):         {fp}")
print(f"  Missed failures (FN):      {fn}")
print(f"  Correctly found failures:  {tp}")
print(f"Precision (alarms that were real failures): {precision_score(y_test, predictions):.2f}")
print(f"Recall (real failures that were found):     {recall_score(y_test, predictions):.2f}")
