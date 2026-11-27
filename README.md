# nslite
[![PyPI version](https://img.shields.io/pypi/v/nslite)](https://pypi.org/project/nslite/)
![License](https://img.shields.io/github/license/Mr-Ahad-Khan/nslite)

A lightweight, beginner-friendly Python math library designed for secondary school students.

`nslite` wraps NumPy and SciPy under the hood to handle mathematical computation, while keeping the interface completely native to standard Python types (lists, integers, and floats).

## Installation

```bash
pip install nslite
```

## Quick Start

```python
import nslite

# Physics lab: Average period of 5 pendulum swings (in seconds)
swing_times = [2.02, 2.05, 1.98, 2.01, 2.04]
print("Mean period:", nslite.mean(swing_times))
print("Sample std dev:", nslite.std_dev(swing_times))

# Algebra: Solve x^2 - 5x + 6 = 0
roots = nslite.solve_quadratic(1, -5, 6)
print("Roots:", roots)

# Trigonometry: Direct degree calculations
print("sin(30 degrees):", nslite.sin_deg(30))
print("cos(60 degrees):", nslite.cos_deg(60))

# Geometry: Heron's formula for a triangle with sides 3, 4, 5
print("Triangle area:", nslite.triangle_area(3, 4, 5))
```

## API Summary

- **Statistics (`nslite.stats`)**: `mean`, `median`, `mode`, `std_dev`, `variance`, `num_range`
- **Algebra (`nslite.algebra`)**: `solve_quadratic`, `solve_linear`, `eval_polynomial`
- **Trigonometry (`nslite.trig`)**: `sin_deg`, `cos_deg`, `tan_deg` (all angles in degrees)
- **Geometry (`nslite.geometry`)**: `distance_2d`, `triangle_area`, `circle_area`, `circle_circumference`
