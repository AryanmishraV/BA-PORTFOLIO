# 🗺️ Regional Sales Performance Analysis

**Domain:** Sales Reporting &nbsp;|&nbsp; **Stack:** Python · Pandas · SQL · Matplotlib

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Window%20Functions-4479A1)

---

## 🎯 Business Problem

Regional sales leadership needed visibility into which territories were hitting targets, where discount dependency was eroding margin, and which reps drove the most revenue variance.

---

## 📊 Dashboard Preview

![Regional Performance](./visuals/regional_performance.png)

---

## 📈 Key Insights

- All five regions beat target: overall attainment is **118.4%**. North is lowest at 114.4% and West highest at 123.0%.
- Discounting is fairly even: the national average is **7.49%**, and the highest region (East, 8.16%) is under 1pp above it.
- The top 2 products (Bulk Pack and Premium Pack) bring **71.2%** of revenue.
- Orders in the high-discount half have a **4.26%** return rate against **3.91%** in the low-discount half. This is a small gap, and there is no cost column, so margin is not analysed.

## 💡 Recommendations

- Track attainment monthly at rep level. The best rep (REP013) contributes only 5.8% of revenue, so performance is broad rather than concentrated.
- Review whether the East discount level (highest) buys extra volume.
- Test the return-rate gap on a longer history before changing discount rules.

---

## 📁 Structure

```
01_Regional_Sales_Analysis/
├── data/sales_data.csv        # 2,000 transactions
├── sql/queries.sql            # SQL queries: ranking, window, target attainment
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

*Dataset is synthetic, generated for practice. Numbers in this README come from `tools/metrics.py`.*
