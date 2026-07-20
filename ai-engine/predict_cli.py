"""
Quick manual test of the trained model without running the whole backend.
Usage:
    python predict_cli.py --hr 150 --spo2 88 --motion 12
"""
import argparse
import joblib
import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument("--hr", type=float, required=True, help="Heart rate (bpm)")
parser.add_argument("--spo2", type=float, required=True, help="SpO2 (%)")
parser.add_argument("--motion", type=float, default=9.8, help="Accelerometer magnitude")
args = parser.parse_args()

model = joblib.load("risk_model.pkl")
features = np.array([[args.hr, args.spo2, args.motion]])
proba = model.predict_proba(features)[0][1]

print(f"Heart rate: {args.hr} bpm | SpO2: {args.spo2}% | Motion: {args.motion}")
print(f"Risk score: {proba:.3f}")
print("Risk level:", "HIGH" if proba >= 0.8 else "MEDIUM" if proba >= 0.5 else "LOW")
