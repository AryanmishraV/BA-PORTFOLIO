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

- Champions are 7% of customers and 15% of revenue
- At Risk - High Value: 142 customers and 23% of revenue, with no purchase for 238 days on average
- Needs Attention is large too: 199 customers and 23% of revenue

## 💡 Recommendations

- Reactivate At Risk - High Value customers first, within 30 days
- Retain Champions with a dedicated programme
- Test low-cost email reactivation on Needs Attention and Hibernating customers

---

## 📁 Structure

```
04_RFM_Segmentation/
├── data/customer_data.csv         # 1,000 customers
├── sql/queries.sql                # 10 queries: NTILE scoring, segment ranking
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

*Dataset generated for educational and portfolio purposes.*
