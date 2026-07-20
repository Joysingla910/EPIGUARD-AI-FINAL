"""
Hits the backend's /readings/simulate endpoint N times to quickly populate
the dashboard with demo data (useful right after a fresh clone/setup).

Usage:
    python scripts/seed_demo_data.py --count 30
"""
import argparse
import time
import requests

parser = argparse.ArgumentParser()
parser.add_argument("--count", type=int, default=30)
parser.add_argument("--api", default="http://localhost:8000")
parser.add_argument("--delay", type=float, default=0.2)
args = parser.parse_args()

for i in range(args.count):
    r = requests.post(f"{args.api}/readings/simulate")
    r.raise_for_status()
    d = r.json()
    print(f"[{i+1}/{args.count}] hr={d['heart_rate']} spo2={d['spo2']} risk={d['risk_score']}")
    time.sleep(args.delay)

print("Done. Open the frontend to see the seeded data.")
