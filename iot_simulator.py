import os, time, random, requests, datetime as dt

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

def simulate(site="Plant-A", interval_sec=5):
    while True:
        payload = {
            "timestamp": dt.datetime.utcnow().isoformat(),
            "site": site,
            "energy_kwh": round(random.uniform(800, 2500), 2),
            "fuel_liters": round(random.uniform(0, 120), 2),
            "travel_km": round(random.uniform(0, 200), 2),
            "production_units": round(random.uniform(500, 4000), 2),
        }
        try:
            r = requests.post(f"{BACKEND_URL}/ingest", json=payload, timeout=10)
            print("Ingested", r.json())
        except Exception as e:
            print("Error:", e)
        time.sleep(interval_sec)

if __name__ == "__main__":
    simulate()
