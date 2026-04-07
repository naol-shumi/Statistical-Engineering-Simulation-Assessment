import json
from src.stat_engine import StatEngine
from src.monte_carlo import run_simulation

def analyze_salaries():
    print("\n--- Salary Analysis ---")
    with open("data/sample_salaries.json", "r") as f:
        salaries = json.load(f)

    engine = StatEngine(salaries)
    print("Mean salary:", engine.get_mean())
    print("Median salary:", engine.get_median())
    print("Mode salary:", engine.get_mode())
    print("Sample Variance:", engine.get_variance(is_sample=True))
    print("Population Variance:", engine.get_variance(is_sample=False))
    print("Standard Deviation:", engine.get_standard_deviation())
    print("Outliers (threshold=1):", engine.get_outliers(threshold=1))

def main():
    # Part 1: Salary dataset analysis
    analyze_salaries()

    # Part 2: Monte Carlo simulation
    print("\n--- Monte Carlo Simulation (Server Crashes) ---")
    run_simulation()

if __name__ == "__main__":
    main()
