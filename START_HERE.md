# Start Here

## What This Project Does
Analyzes 10,000 customer records to identify engagement and product utilization patterns that drive churn, using descriptive analytics (no machine learning).

**Analysis Type:** Descriptive analytics with rule-based segmentation  
**No train/test split:** Full dataset analysis  
**Key Output:** Relationship Strength Index (RSI) for each customer  

## Quick Execution (2 Steps)

### Step 1: Run Analysis
```powershell
.\.venv\Scripts\python.exe analysis_simple.py
```
**What it does:**
- Processes European_Bank.csv (10,000 records)
- Creates 4 engagement profiles
- Calculates RSI (Relationship Strength Index)
- Generates 5 strategic KPIs
- Outputs: European_Bank_Processed.csv

**Runtime:** ~2-3 seconds

### Step 2: Launch Dashboard
```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```
**What it does:**
- Loads processed data
- Launches 6-module interactive dashboard
- Opens browser at http://localhost:8501

## Project Files

**Core Execution:**
- `analysis_simple.py` - Data processing + KPI calculation
- `streamlit_app.py` - Interactive dashboard

**Data:**
- `European_Bank.csv` - Raw input (10,000 customers, 14 attributes)
- `European_Bank_Processed.csv` - Output with RSI & engagement profiles

**Documentation:**
- `README.md` - Full project overview
- `QUICKSTART.md` - 2-step execution guide
- `EXECUTIVE_SUMMARY.md` - Key findings & ROI
- `RESEARCH_PAPER.md` - Full methodology

## Key Metrics to Understand

| Metric | What It Means | Value |
|--------|---------------|-------|
| **Churn Rate** | Customers who left | 20.37% |
| **Engagement Retention Ratio** | Active vs inactive loyalty | 1.17x |
| **Product Depth Index** | Avg products per customer | 1.53 |
| **RSI (Relationship Strength Index)** | Combined loyalty score (0-1) | Mean 0.423 |
| **High-Balance Disengagement** | Premium customers churning | 23.7% |

## What You'll See in the Dashboard

1. **Overview** - Total customers, churn rate, engagement distribution
2. **Engagement Analysis** - 4 customer profiles & their churn rates
3. **Product Utilization** - How many products customers use (churn by count)
4. **Financial Analysis** - Balance & salary impact on retention
5. **At-Risk Customers** - Inactive high-balance customers (premium risk)
6. **Retention Scoring** - RSI tiers & sticky customer profiles

## Troubleshooting

**"ValueError: Empty array"** → Filters resulted in no data; adjust filter sliders  
**"Port 8501 already in use"** → Run with `--server.port 8502`  
**Module not found** → Activate venv first: `.\.venv\Scripts\Activate.ps1`  

**More help:** See README.md or QUICKSTART.md
