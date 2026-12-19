"""Generate a deterministic synthetic delivery dataset for education only."""
import numpy as np
import pandas as pd
from pathlib import Path

def generate_dataset(n=2500, seed=20261219, output="data/synthetic_delivery_data.csv"):
    rng = np.random.default_rng(seed)
    distance = np.clip(rng.gamma(2.2, 18, n), 2, 180)
    traffic = rng.choice(["low", "medium", "high"], n, p=[.35, .45, .20])
    weather = rng.choice(["clear", "rain", "snow"], n, p=[.72, .23, .05])
    packages = rng.integers(15, 100, n)
    hour = rng.integers(7, 20, n)
    zone = rng.choice(["urban", "suburban", "rural"], n, p=[.48, .34, .18])
    weekday = rng.integers(0, 7, n)
    te = pd.Series(traffic).map({"low": 0, "medium": 13, "high": 32}).to_numpy()
    we = pd.Series(weather).map({"clear": 0, "rain": 11, "snow": 25}).to_numpy()
    ze = pd.Series(zone).map({"urban": 8, "suburban": 3, "rural": 14}).to_numpy()
    rush = np.where(((hour >= 7) & (hour <= 9)) | ((hour >= 16) & (hour <= 18)), 12, 0)
    actual = np.clip(22 + distance*1.35 + te + we + packages*.42 + ze + rush + rng.normal(0, 8, n), 20, None)
    promised = 22 + distance*1.35 + 18 + ze + packages*.35
    delay = np.maximum(actual-promised, 0)
    frame = pd.DataFrame({
        "distance_km": distance.round(2), "traffic_level": traffic, "weather": weather,
        "packages_on_route": packages, "dispatch_hour": hour, "delivery_zone": zone,
        "weekday": weekday, "promised_minutes": promised.round(1),
        "actual_delivery_minutes": actual.round(1), "delay_minutes": delay.round(1),
        "late_over_15min": (delay > 15).astype(int)
    })
    path = Path(output); path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)
    return frame

if __name__ == "__main__":
    data = generate_dataset()
    print(f"Generated {len(data)} synthetic rows.")
