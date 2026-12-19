# 👥 Customer RFM Segmentation

**Domain:** Customer Analytics &nbsp;|&nbsp; **Stack:** Python · Pandas · SQL · Matplotlib

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-NTILE%20%7C%20RANK-4479A1)

---

## 🎯 Business Problem

The CRM team needed a data-driven customer segmentation to prioritise retention spend, identify churn-risk accounts, and guide personalised outreach by segment.

---

## 📊 Dashboard Preview

![RFM Segmentation](./visuals/rfm_segmentation.gif)

---

## 📈 Key Insights

- Champions are **7.2%** of customers but **14.8%** of revenue, about twice their share.
- **149 high-value customers are at risk** (At Risk - High Value and Cannot Lose Them). They hold **₹45.6L**, or **22.7%** of revenue. The high-value at-risk group has gone **238 days** without a purchase on average.
- 199 more customers sit in Needs Attention, with 23.2% of revenue.
- Only 8 customers qualify as New Customers, so the new-customer segment is too small to act on.

## 💡 Recommendations

- Reactivate the 149 at-risk customers first, ranked by monetary value (`report/at_risk_customers.csv`).
- Keep Champions on a retention programme.
- Use low-cost email for Hibernating customers to test responsiveness before writing them off.

---

## 📁 Structure

```
04_RFM_Segmentation/
├── data/customer_data.csv         # 1,000 customers
├── sql/queries.sql                # SQL queries: NTILE scoring, segment ranking
├── analysis/analysis.py           # RFM scoring + segmentation (Pandas)
├── visuals/                       # Segment distribution + scatter
└── report/
    ├── segment_summary.csv
    ├── rfm_scored_customers.csv
    └── at_risk_customers.csv
```

## 🚀 Run

```bash
pip install -r ../../requirements.txt
python analysis/analysis.py
```

---

*Dataset is synthetic, generated for practice. Numbers in this README come from `tools/metrics.py`.*
