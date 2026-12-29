"""Generate synthetic CleanBite demo CSV data (no real people).

Usage:
  python scripts/generate_synthetic_cleanbite_data.py --rows 50 --out demo/synthetic_clients.csv
"""
from __future__ import annotations

import argparse
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

FIRST = ["Jordan", "Amina", "Sam", "Taylor", "Morgan", "Riley", "Casey", "Alex", "Jamie", "Noah"]
LAST = ["Mensah", "Okafor", "Singh", "Patel", "Brown", "Ali", "Khan", "Jones", "Williams", "Campbell"]
GOALS = [
    "Type 2 diabetes support",
    "Healthy weight plan",
    "High blood pressure support",
    "Meal planning for busy family",
    "More energy and better sleep",
    "Cholesterol support",
]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--rows", type=int, default=20)
    p.add_argument("--out", default="demo/synthetic_clients.csv")
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()
    random.seed(args.seed)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    start = datetime(2027, 3, 1, 9, 0)

    fieldnames = [
        "external_id",
        "client_name",
        "client_email",
        "client_phone",
        "primary_health_goal",
        "appointment_name",
        "appointment_start",
        "appointment_end",
        "dietitian_name",
        "meeting_status",
        "followup_note",
    ]
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for i in range(1, args.rows + 1):
            first = random.choice(FIRST)
            last = random.choice(LAST)
            name = f"{first} {last}"
            slug = f"{first}.{last}".lower()
            dt = start + timedelta(days=i // 4, hours=(i % 4) * 2)
            end = dt + timedelta(minutes=45)
            w.writerow(
                {
                    "external_id": f"CB-DEMO-{i:04d}",
                    "client_name": name,
                    "client_email": f"{slug}.{i}@example.test",
                    "client_phone": f"+44 7700 90{i:04d}",
                    "primary_health_goal": random.choice(GOALS),
                    "appointment_name": "Initial dietitian consultation (synthetic)",
                    "appointment_start": dt.strftime("%Y-%m-%d %H:%M"),
                    "appointment_end": end.strftime("%Y-%m-%d %H:%M"),
                    "dietitian_name": "Amina Okafor",
                    "meeting_status": "none",
                    "followup_note": "",
                }
            )
    print(f"wrote {args.rows} rows -> {out}")


if __name__ == "__main__":
    main()
