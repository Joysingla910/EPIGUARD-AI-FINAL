from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ReadingIn(BaseModel):
    heart_rate: float
    spo2: float
    accel_x: float = 0.0
    accel_y: float = 0.0
    accel_z: float = 0.0


class ReadingOut(BaseModel):
    id: int
    timestamp: datetime
    heart_rate: float
    spo2: float
    accel_x: float
    accel_y: float
    accel_z: float
    risk_score: Optional[float] = None

    class Config:
        from_attributes = True


class AlertOut(BaseModel):
    id: int
    timestamp: datetime
    reading_id: int
    severity: str
    message: str

    class Config:
        from_attributes = True
