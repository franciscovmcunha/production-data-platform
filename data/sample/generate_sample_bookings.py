"""Deterministic synthetic sample bookings generator for
production-data-platform. Fixed random seed — reproducible output, no real
data of any kind. Run with `python3 data/sample/generate_sample_bookings.py`
from the repo root."""
import os
import random
import csv
from datetime import date, timedelta

random.seed(7)

GUEST_NAMES = [
    "Alice Ferreira", "Bruno Costa", "Carla Mendes", "Diogo Alves",
    "Elena Santos", "Filipe Rocha", "Gabriela Nunes", "Hugo Pinto",
    "Ines Carvalho", "Joao Ramos", "Karin Fischer", "Luis Antunes",
    "Marta Duarte", "Nuno Teixeira", "Olga Petrov", "Paulo Reis",
]

START = date(2026, 1, 1)
N_DAYS = 20
N_BOOKINGS = 40

rows = []
for i in range(1, N_BOOKINGS + 1):
    booking_offset = random.randint(0, N_DAYS - 1)
    booking_date = START + timedelta(days=booking_offset)
    lead_days = random.randint(1, 10)
    checkin = booking_date + timedelta(days=lead_days)
    nights = random.randint(1, 5)
    checkout = checkin + timedelta(days=nights)
    rate = round(random.uniform(60, 220), 2)
    amount = round(rate * nights, 2)
    rows.append({
        "booking_id": f"BK-{1000 + i}",
        "guest_name": random.choice(GUEST_NAMES),
        "booking_date": booking_date.isoformat(),
        "checkin_date": checkin.isoformat(),
        "checkout_date": checkout.isoformat(),
        "nights": nights,
        "amount": f"{amount:.2f}",
        "currency": "EUR",
    })

rows.sort(key=lambda r: (r["booking_date"], r["booking_id"]))

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_bookings.csv")
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"wrote {len(rows)} rows to {OUT}")
