# Statistical-Engineering-Simulation-Assessment
# 📊 Statistical Engineering & Simulation Project

##  Project Overview

This project implements a **pure Python statistical engine** built from scratch using only standard libraries.

The system is centered around a `StatEngine` class that processes raw 1D numerical data and provides:

* Central tendency measures (mean, median, mode)
* Dispersion measures (variance and standard deviation)
* Outlier detection using statistical methods

The goal is to demonstrate strong programming, mathematical accuracy, and understanding of statistical behavior.

---

##  Mathematical Logic

### Mean

The mean is computed as:

mean = (sum of all values) / n

---

### Median

The dataset is sorted before computation:

* If **n is odd** → median is the middle value
* If **n is even** → median is the average of the two middle values

---

### Mode

* Frequencies of values are counted
* One or more values with highest frequency are returned
* If all values are unique →
  `"No mode (all values are unique)"`

---

### Variance

Two types are implemented:

**Population Variance:**
σ² = Σ(x - μ)² / n

**Sample Variance (Bessel’s Correction):**
s² = Σ(x - x̄)² / (n - 1)

The method allows switching:

```python
get_variance(is_sample=True)
```

---

### Standard Deviation

Standard deviation is the square root of variance:

σ = √variance

---

### Outlier Detection

Outliers are detected using the **Z-score method**:

| (x - mean) / standard deviation | > threshold

(Default threshold = 2)

---

## ⚙️ Setup Instructions

### Clone the Repository

bash
git clone https://github.com/naol-shumi/Statistical-Engineering-Simulation-Assessment.git
cd Statistical-Engineering-Simulation-Assessment
### Run the Program
bash
python main.py

##  Testing

To run unit tests:

python -m unittest test_statengine.py


Ensure all tests pass before submission.


## ✅ Acceptance Criteria

The implementation satisfies the following requirements:

✔ Handles empty input data by raising appropriate errors
✔ Validates and rejects mixed or non-numeric data types
✔ Correctly computes mean
✔ Correctly computes median for both even and odd datasets
✔ Handles multimodal distributions correctly
✔ Returns a clear message when no mode exists
✔ Implements sample variance using Bessel’s correction
✔ Implements population variance correctly
✔ Computes standard deviation accurately
✔ Detects outliers using the Z-score method
✔ Code is clean, modular, and well-structured

---

## 👨‍💻 Author

Naol shumi
