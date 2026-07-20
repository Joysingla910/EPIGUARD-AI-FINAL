import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

from xgboost import XGBClassifier

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
BASE_DIR = os.path.dirname(__file__)

TRAIN_PATH = os.path.join(
    BASE_DIR,
    "datasets",
    "mitbih",
    "mitbih_train.csv",
)

TEST_PATH = os.path.join(
    BASE_DIR,
    "datasets",
    "mitbih",
    "mitbih_test.csv",
)

MODEL_DIR = os.path.join(BASE_DIR, "models")
PLOT_DIR = os.path.join(BASE_DIR, "plots")
RESULT_DIR = os.path.join(BASE_DIR, "results")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(PLOT_DIR, exist_ok=True)
os.makedirs(RESULT_DIR, exist_ok=True)

print("Loading MIT-BIH dataset...")

train_df = pd.read_csv(TRAIN_PATH, header=None)
test_df = pd.read_csv(TEST_PATH, header=None)

print("Train Shape:", train_df.shape)
print("Test Shape :", test_df.shape)

X_train = train_df.iloc[:, :-1]
y_train = train_df.iloc[:, -1]

X_test = test_df.iloc[:, :-1]
y_test = test_df.iloc[:, -1]

print("\nTraining Random Forest...")

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    n_jobs=-1,
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("\nAccuracy:")
print(accuracy_score(y_test, pred))

print("\nClassification Report:")
print(classification_report(y_test, pred))

model_path = os.path.join(
    MODEL_DIR,
    "risk_model_v2.pkl",
)

joblib.dump(model, model_path)

print("\nModel Saved:", model_path)

print("\nTraining XGBoost...")

xgb = XGBClassifier(
    n_estimators=300,
    max_depth=6,
    learning_rate=0.1,
    random_state=42,
)

xgb.fit(X_train, y_train)

pred_xgb = xgb.predict(X_test)

print("\nXGBoost Accuracy:")
print(accuracy_score(y_test, pred_xgb))

print(classification_report(y_test, pred_xgb))

joblib.dump(xgb, os.path.join(MODEL_DIR, "xgboost_model.pkl"))

joblib.dump(xgb, os.path.join(MODEL_DIR, "best_model.pkl"))

ConfusionMatrixDisplay.from_predictions(y_test, pred_xgb)
plt.savefig(os.path.join(PLOT_DIR, "confusion_matrix.png"))
plt.close()

importance = xgb.feature_importances_

plt.figure(figsize=(12,4))
plt.plot(importance)
plt.title("Feature Importance")
plt.savefig(os.path.join(PLOT_DIR, "feature_importance.png"))
plt.close()