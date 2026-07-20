import os
import joblib
import pandas as pd
from fastapi import APIRouter, UploadFile, File


router = APIRouter(prefix="/predict", tags=["predict"])


# -------------------------
# Demo Risk Score (Dashboard)
# -------------------------

def _rule_based_fallback(
    heart_rate,
    spo2,
    accel_x,
    accel_y,
    accel_z
):

    motion = (
        accel_x**2 +
        accel_y**2 +
        accel_z**2
    ) ** 0.5

    score = 0.1

    if heart_rate > 130 or heart_rate < 45:
        score += 0.4

    if spo2 < 90:
        score += 0.4

    if motion > 6:
        score += 0.3

    return round(min(score, 1.0), 3)



def predict_risk(
    heart_rate,
    spo2,
    accel_x,
    accel_y,
    accel_z
):

    return _rule_based_fallback(
        heart_rate,
        spo2,
        accel_x,
        accel_y,
        accel_z
    )



# -------------------------
# ECG AI MODEL
# -------------------------

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "ai-engine",
    "models",
    "best_model.pkl",
)


ecg_model = joblib.load(MODEL_PATH)



# -------------------------
# ECG Prediction API
# -------------------------

@router.post("/ecg")
async def predict_ecg(
    file: UploadFile = File(...)
):

    df = pd.read_csv(
        file.file,
        header=None
    )


    # MIT-BIH dataset has 188 columns
    # last column is label

    if df.shape[1] == 188:
        X = df.iloc[:, :-1]

    else:
        X = df



    prediction = ecg_model.predict(X)

    probability = ecg_model.predict_proba(X)



    results = []


    for i in range(len(prediction)):

        results.append({

            "sample": i + 1,

            "prediction": int(
                prediction[i]
            ),

            "confidence": round(
                float(max(probability[i])) * 100,
                2
            )

        })



    # -------------------------
    # ECG SUMMARY
    # -------------------------


    normal = sum(
        1
        for r in results
        if r["prediction"] == 0
    )


    abnormal = len(results) - normal



    if abnormal == 0:

        status = "Normal ECG"
        risk = "Low"


    elif abnormal < len(results) * 0.10:

        status = "Minor Arrhythmia Detected"
        risk = "Medium"


    else:

        status = "Abnormal ECG"
        risk = "High"



    return {

        "total_samples": len(results),

        "normal_beats": normal,

        "abnormal_beats": abnormal,

        "overall_status": status,

        "risk_level": risk,

        "results": results

    }



# -------------------------
# Model Status
# -------------------------

@router.get("/status")
def model_status():

    return {

        "model_loaded": True,

        "mode": "XGBoost ECG + Rule Based Dashboard"

    }