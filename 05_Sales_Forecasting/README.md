# 📈 Sales Forecasting & Trend Analysis

**Domain:** Planning & Forecasting &nbsp;|&nbsp; **Stack:** Python · Pandas · NumPy · SQL · Matplotlib

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Moving%20Averages-4479A1)

---

## 🎯 Business Problem

The sales planning team needed a data-driven method to understand 3-year revenue trends, quantify seasonal patterns, and generate a 6-month forward forecast with confidence bounds — supporting annual planning and quarterly business reviews.

---

## 📊 Dashboard Preview

**Revenue Trend + 6-Month Forecast**

![Forecast Chart](./visuals/forecast_chart.gif)

**Monthly Seasonality Index**

![Seasonality Index](./visuals/seasonality_index.gif)

---

## 📈 Key Insights

- Revenue grew **6.2%** in 2023 and **5.9%** in 2024, a **6.0%** annual rate. Yearly totals: ₹1.48Cr, ₹1.57Cr, ₹1.66Cr.
- **Peak:** Jun (seasonality index 1.176). **Trough:** Jan (0.850).
- **6-month forecast (Jan–Jun 2025):** ₹86.7L, from a linear trend of +₹5,459 per month, multiplied by each month's seasonal index.
- **Fit:** the linear trend alone explains little of the variation (R² = 0.13), so seasonality carries the forecast.
- The ±7% forecast band is a fixed rule of thumb, not a statistical prediction interval.

## 💡 Recommendations

- Build inventory and staffing ahead of the April–August high season (May–July is the peak).
- Plan promotions for the low season (November to February).
- Treat the forecast as a planning baseline, not a precise target, and back-test it before using it in budgets.

---

## 📁 Structure

```
05_Sales_Forecasting/
├── data/monthly_revenue.csv       # 36 months (2022–2024)
├── sql/queries.sql                # SQL queries: YoY, seasonality, moving avg
├── analysis/analysis.py           # Trend + seasonal forecast (Python)
├── visuals/                       # Forecast chart + seasonality index
└── report/
    ├── 6month_forecast.csv
    └── trend_analysis.csv
```

## 🚀 Run

```bash
pip install -r ../../requirements.txt
python analysis/analysis.py
```

---

## ⚠️ Limitations & Assumptions

- Linear regression with seasonal adjustment — suitable for planning discussions, not production deployment
- Confidence intervals (±7%) are heuristic bounds, not statistically derived prediction intervals
- 36-month dataset is sufficient for trend detection but limited for robust seasonality modeling
- For production forecasting, SARIMA or Facebook Prophet would be more appropriate

## 🔄 If This Were Production

- `statsmodels` SARIMAX or `prophet` for statistically sound intervals
- External variables: promotions calendar, macroeconomic indicators
- Forecast accuracy tracking (MAPE, RMSE) against actuals month-over-month

---

*Dataset is synthetic, generated for practice. Numbers in this README come from `tools/metrics.py`.*
