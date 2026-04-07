import math
from typing import List, Union

class StatEngine:
    def __init__(self, data: Union[List, tuple]):
        # Validate and clean input data
        if not data:
            raise ValueError("Data cannot be empty.")
        
        cleaned = []
        for item in data:
            if isinstance(item, (int, float)):
                cleaned.append(item)
            elif item is None:
                continue
            else:
                raise TypeError(f"Invalid data type detected: {type(item)}")
        
        if not cleaned:
            raise ValueError("No valid numerical data provided.")
        
        self.data = cleaned
        self.n = len(cleaned)

    # ---------------- Central Tendency ----------------
    def get_mean(self) -> float:
        return sum(self.data) / self.n

    def get_median(self) -> float:
        sorted_data = sorted(self.data)
        mid = self.n // 2
        if self.n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        else:
            return sorted_data[mid]

    def get_mode(self):
        freq = {}
        for val in self.data:
            freq[val] = freq.get(val, 0) + 1
        
        max_count = max(freq.values())
        modes = [k for k, v in freq.items() if v == max_count]
        
        if len(modes) == len(freq):  # all unique
            return "All values are unique; no mode."
        return modes

    # ---------------- Dispersion ----------------
    def get_variance(self, is_sample: bool = True) -> float:
        mean = self.get_mean()
        squared_diffs = [(x - mean) ** 2 for x in self.data]
        if is_sample:
            if self.n < 2:
                raise ValueError("Sample variance requires at least 2 data points.")
            return sum(squared_diffs) / (self.n - 1)  # Bessel’s correction
        else:
            return sum(squared_diffs) / self.n

    def get_standard_deviation(self, is_sample: bool = True) -> float:
        return math.sqrt(self.get_variance(is_sample))

    # ---------------- Outlier Detection ----------------
    def get_outliers(self, threshold: float = 2) -> List[float]:
        mean = self.get_mean()
        std_dev = self.get_standard_deviation()
        return [x for x in self.data if abs(x - mean) > threshold * std_dev]
