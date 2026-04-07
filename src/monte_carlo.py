import random
from src.stat_engine import StatEngine

def simulate_crashes(days: int):
    data = [1 if random.random() < 0.045 else 0 for _ in range(days)]
    return data

def run_simulation():
    for days in [100, 1000, 10000]:
        crashes = simulate_crashes(days)
        engine = StatEngine(crashes)
        simulated_prob = engine.get_mean()
        print(f"Days: {days}, Simulated Crash Probability: {simulated_prob:.4f}")
