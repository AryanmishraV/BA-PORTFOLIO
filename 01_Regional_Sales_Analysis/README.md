# 🗺️ Regional Sales Performance Analysis

**Domain:** Sales Reporting &nbsp;|&nbsp; **Stack:** Python · Pandas · SQL · Matplotlib

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Window%20Functions-4479A1)

---

## 🎯 Business Problem

Regional sales leadership needed visibility into which territories were hitting targets, where discount dependency was eroding margin, and which reps drove the most revenue variance.

---

## 📊 Dashboard Preview

![Regional Performance](./visuals/regional_performance.gif)

---

## 📈 Key Insights

- All five regions beat target (114% to 123%); overall attainment is 118%
- North (114%) and East (115%) have the lowest attainment; West has the highest (123%)
- East gives the deepest average discount (8.2% vs 7.5% overall), an estimated ₹61L in discount value
- Bulk Pack and Premium Pack bring in 71% of revenue

## 💡 Recommendations

- Review discount approvals in East first
- Review how targets are set, since every region is well above them
- Track dependence on Bulk and Premium Packs each month

---

## 📁 Structure

```
01_Regional_Sales_Analysis/
├── data/sales_data.csv        # 2,000 transactions
├── sql/queries.sql            # 10 queries: ranking, window, target attainment
├── analysis/analysis.py       # Python KPI analysis
├── visuals/                   # Regional performance chart
└── report/
    ├── regional_summary.csv
    └── monthly_trend.csv
```

## 🚀 Run

```bash
pip install -r ../../requirements.txt
python analysis/analysis.py
```

---

*Dataset generated for educational and portfolio purposes.*
