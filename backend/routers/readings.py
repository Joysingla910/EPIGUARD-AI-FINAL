import random
from datetime import datetime
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc

from backend.database import get_db, Reading, Alert
from backend.schemas import ReadingIn, ReadingOut, AlertOut
from backend.routers.predict import predict_risk

router = APIRouter(prefix="/readings", tags=["readings"])


def _evaluate_and_store(db: Session, payload: ReadingIn) -> Reading:
    risk_score = predict_risk(
        heart_rate=payload.heart_rate,
        spo2=payload.spo2,
        accel_x=payload.accel_x,
        accel_y=payload.accel_y,
        accel_z=payload.accel_z,
    )

    reading = Reading(
        timestamp=datetime.utcnow(),
        heart_rate=payload.heart_rate,
        spo2=payload.spo2,
        accel_x=payload.accel_x,
        accel_y=payload.accel_y,
        accel_z=payload.accel_z,
        risk_score=risk_score,
    )
    db.add(reading)
    db.commit()
    db.refresh(reading)

    # Simple thresholding on top of the model score to decide alert severity
    if risk_score >= 0.8:
        severity, message = "high", "High risk of seizure/cardiac event detected."
    elif risk_score >= 0.5:
        severity, message = "medium", "Elevated risk detected — monitor closely."
    else:
        severity, message = None, None

    if severity:
        alert = Alert(
            timestamp=datetime.utcnow(),
            reading_id=reading.id,
            severity=severity,
            message=message,
        )
        db.add(alert)
        db.commit()

    return reading


@router.post("/", response_model=ReadingOut)
def ingest_reading(payload: ReadingIn, db: Session = Depends(get_db)):
    """Real hardware (via serial_bridge.py) or any client posts sensor data here."""
    return _evaluate_and_store(db, payload)


@router.post("/simulate", response_model=ReadingOut)
def simulate_reading(db: Session = Depends(get_db)):
    """
    Generates one realistic (occasionally anomalous) reading.
    Lets the frontend demo the full pipeline with zero hardware attached.
    """
    anomaly = random.random() < 0.12  # ~12% chance of an anomalous sample

    if anomaly:
        payload = ReadingIn(
            heart_rate=round(random.uniform(140, 180), 1),
            spo2=round(random.uniform(80, 88), 1),
            accel_x=round(random.uniform(-8, 8), 2),
            accel_y=round(random.uniform(-8, 8), 2),
            accel_z=round(random.uniform(-8, 8), 2),
        )
    else:
        payload = ReadingIn(
            heart_rate=round(random.uniform(60, 100), 1),
            spo2=round(random.uniform(95, 99), 1),
            accel_x=round(random.uniform(-0.5, 0.5), 2),
            accel_y=round(random.uniform(-0.5, 0.5), 2),
            accel_z=round(random.uniform(9.5, 10.1), 2),
        )

    return _evaluate_and_store(db, payload)


@router.get("/", response_model=list[ReadingOut])
def list_readings(limit: int = 50, db: Session = Depends(get_db)):
    return (
        db.query(Reading)
        .order_by(desc(Reading.timestamp))
        .limit(limit)
        .all()[::-1]
    )


@router.get("/alerts", response_model=list[AlertOut])
def list_alerts(limit: int = 20, db: Session = Depends(get_db)):
    return (
        db.query(Alert)
        .order_by(desc(Alert.timestamp))
        .limit(limit)
        .all()
    )
