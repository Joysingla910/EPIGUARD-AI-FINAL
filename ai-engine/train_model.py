"""
Trains a Random Forest classifier to output a seizure/cardiac-anomaly risk score
from three engineered features: heart_rate, spo2, motion_magnitude.

This uses synthetically generated data with clinically-plausible ranges (not a
real patient dataset). The value here is the full pipeline (sensor -> features -> model ->
API -> alert -> dashboard) working end-to-end, a clinically-validated
model. dataset:-  synthetic data generated with domain-informed ranges (normal vitals vs. seizure/hypoxia/tachycardia patterns),
and name PhysioNet's CHB-MIT Scalp EEG or MIT-BIH Arrhythmia datasets integrate next for a real trained model.

Run: python train_model.py
Produces: risk_model.pkl
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)

N_NORMAL = 2000
N_ANOMALY = 500


def generate_normal_samples(n):
    heart_rate = np.random.normal(75, 8, n).clip(55, 100)
    spo2 = np.random.normal(97, 1.2, n).clip(94, 100)
    # resting accelerometer magnitude ~ gravity (9.8) with small jitter
    motion_magnitude = np.random.normal(9.8, 0.3, n).clip(9.0, 10.6)
    return heart_rate, spo2, motion_magnitude


def generate_anomaly_samples(n):
    # Mix of three anomaly patterns: tachycardia, hypoxia, seizure-like motion
    kinds = np.random.choice(["tachycardia", "hypoxia", "seizure"], size=n)
    heart_rate = np.empty(n)
    spo2 = np.empty(n)
    motion_magnitude = np.empty(n)

    for i, k in enumerate(kinds):
        if k == "tachycardia":
            heart_rate[i] = np.random.normal(155, 15)
            spo2[i] = np.random.normal(94, 2)
            motion_magnitude[i] = np.random.normal(9.8, 0.5)
        elif k == "hypoxia":
            heart_rate[i] = np.random.normal(110, 15)
            spo2[i] = np.random.normal(84, 4)
            motion_magnitude[i] = np.random.normal(9.8, 0.5)
        else:  # seizure - convulsive motion signature
            heart_rate[i] = np.random.normal(140, 20)
            spo2[i] = np.random.normal(90, 3)
            motion_magnitude[i] = np.random.normal(14, 3)

    return heart_rate.clip(40, 200), spo2.clip(70, 100), motion_magnitude.clip(0, 25)


def build_dataset():
    hr_n, spo2_n, mm_n = generate_normal_samples(N_NORMAL)
    hr_a, spo2_a, mm_a = generate_anomaly_samples(N_ANOMALY)

    df = pd.DataFrame({
        "heart_rate": np.concatenate([hr_n, hr_a]),
        "spo2": np.concatenate([spo2_n, spo2_a]),
        "motion_magnitude": np.concatenate([mm_n, mm_a]),
        "label": np.concatenate([np.zeros(N_NORMAL), np.ones(N_ANOMALY)]),
    })
    return df.sample(frac=1, random_state=RANDOM_SEED).reset_index(drop=True)


def main():
    print("Generating synthetic training data...")
    df = build_dataset()

    X = df[["heart_rate", "spo2", "motion_magnitude"]]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_SEED, stratify=y
    )

    print("Training RandomForestClassifier...")
    model = RandomForestClassifier(
        n_estimators=200, max_depth=6, random_state=RANDOM_SEED, class_weight="balanced"
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print("\nEvaluation on held-out test set:")
    print(classification_report(y_test, y_pred, target_names=["normal", "anomaly"]))

    joblib.dump(model, "risk_model.pkl")
    print("\nSaved model to risk_model.pkl")
    print("Feature importances:", dict(zip(X.columns, model.feature_importances_.round(3))))


if __name__ == "__main__":
    main()
