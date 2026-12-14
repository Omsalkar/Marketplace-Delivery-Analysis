# Marketplace Delivery Performance Analysis

## Project Overview
This project analyzes marketplace delivery performance for May 2026 using Python.

The objective is to calculate the on-time delivery rate for each courier and identify delivery delays.

## Tools & Technologies
- Python
- Pandas
- Matplotlib
- Seaborn

## Analysis Performed
- Loaded and inspected the raw dataset.
- Handled duplicate order records.
- Standardized courier names.
- Excluded test orders and invalid records.
- Filtered deliveries completed in May 2026.
- Calculated actual transit days.
- Classified deliveries as On Time or Late.
- Calculated courier-wise on-time delivery rates.

## Results

| Courier | Eligible Orders | On-Time Orders | On-Time Rate |
|---|---:|---:|---:|
| Blue Dart | 1 | 1 | 100% |
| FastBee | 1 | 1 | 100% |
| ShipQuick | 2 | 1 | 50% |

Overall on-time delivery rate: **75%**

## Visualizations
1. On-Time Delivery Rate by Courier
2. On-Time vs Late Deliveries by Courier

## Project Files
- `analysis.py` – Python analysis script
- `courier_delivery_performance.csv` – Courier performance results
- `chart1_on_time_rate.png` – First visualization
- `chart2_delivery_comparison.png` – Second visualization

## How to Run

Install the required libraries:

```bash
pip install pandas matplotlib seaborn
```

Run the analysis:

```bash
python analysis.py
```

## Key Finding
Blue Dart and FastBee achieved 100% on-time delivery, while ShipQuick achieved 50%. The overall on-time delivery rate was 75%.

**Note:** The original assessment dataset is required to run the script.
