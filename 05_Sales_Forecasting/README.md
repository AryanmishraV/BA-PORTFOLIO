# 📈 Sales Forecasting & Trend Analysis

**Domain:** Planning & Forecasting &nbsp;|&nbsp; **Stack:** Python · Pandas · NumPy · SQL · Matplotlib

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Moving%20Averages-4479A1)

---

## 🎯 Business Problem

The sales planning team needed a data-driven method to understand 3-year revenue trends, quantify seasonal patterns, and generate a 6-month forward forecast with confidence bounds — supporting annual planning and quarterly business reviews.

---

## 📊 Dashboard Preview

**Revenue in 3D**

![3D revenue view](./visuals/revenue_skyline_3d.gif)

**Revenue Trend + 6-Month Forecast**

![Forecast Chart](./visuals/forecast_chart.gif)

**Monthly Seasonality Index**

![Seasonality Index](./visuals/seasonality_index.gif)

---

## 📈 Key Insights

- **Growth:** revenue grew about 6% a year (2022–2024)
- **Peak:** June (Seasonality Index: 1.18)
- **Trough:** January (0.85), followed by November (0.87)
- **6-Month Forecast:** ₹86.7L for Jan–Jun 2025 (seasonally adjusted); trend slope ₹5,459/month
- **Fit:** the linear trend alone explains little of the variation (R² = 0.13)

## 💡 Recommendations

- Build inventory and staffing before the April–August high season
- Plan promotions for November–February
- Treat the forecast as a planning baseline, not a precise target

---

## 📁 Structure

```
05_Sales_Forecasting/
├── data/monthly_revenue.csv       # 36 months (2022–2024)
├── sql/queries.sql                # 10 queries: YoY, seasonality, moving avg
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
python analysis/skyline_3d.py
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

*Dataset generated for educational and portfolio purposes.*
