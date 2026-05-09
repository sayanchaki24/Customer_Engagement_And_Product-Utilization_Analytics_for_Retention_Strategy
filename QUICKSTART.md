# Quickstart

## Step 1: Process Data
```powershell
.\.venv\Scripts\python.exe analysis_simple.py
```
**Outputs:**
- `European_Bank_Processed.csv` with RSI scores and engagement profiles
- Console output with 50+ metrics
- Runtime: ~2-3 seconds

## Step 2: Launch Dashboard
```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

## Access Dashboard
- **Local:** http://localhost:8501
- **Network:** http://192.168.1.x:8501

## 6 Modules in Dashboard
1. **Overview** - Total customers, churn rate, KPIs
2. **Engagement Analysis** - 4 profiles, churn by activity
3. **Product Utilization** - Product count impact on retention
4. **Financial Analysis** - Balance, salary, financial impact
5. **At-Risk Customers** - Inactive high-balance detection
6. **Retention Scoring** - RSI tiers, sticky customer profiles

## Real-Time Filters
Adjust to explore:
- Engagement Profile (Active Engaged, Inactive Disengaged, etc.)
- Product Count (1-4)
- Balance Range ($0-$250K)
- Salary Range ($0-$200K)
- Geography (France, Germany, Spain)
- Activity Status (Active, Inactive)

## Key Metrics You'll See
- **Engagement Retention Ratio:** 1.17x
- **Product Depth Index:** 1.53
- **High-Balance Churn:** 23.7%
- **RSI Mean:** 0.423 (scale 0-1)
- **AUM at Risk:** $88.7M
