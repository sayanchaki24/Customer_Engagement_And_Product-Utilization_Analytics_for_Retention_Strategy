# Project Map

## Core Files
- **analysis_simple.py** (1,400+ lines) - Descriptive analytics pipeline with 6-step processing
  - Loads 10,000 customer records
  - Classifies 4 engagement profiles
  - Calculates 50+ metrics and KPIs
  - Exports: European_Bank_Processed.csv with RSI scores
  - Runtime: ~2-3 seconds

- **streamlit_app.py** (800+ lines) - Interactive 6-module dashboard
  - Module 1: Overview (total customers, churn, KPIs)
  - Module 2: Engagement Analysis (profiles, activity impact)
  - Module 3: Product Utilization (depth analysis)
  - Module 4: Financial Analysis (balance, salary impact)
  - Module 5: At-Risk Customers (inactive high-balance detection)
  - Module 6: Retention Scoring (RSI tiers, sticky profiles)
  - Real-time filtering on 6 dimensions
  - Access: http://localhost:8501

## Data Files
- **European_Bank.csv** - Raw dataset (10,000 customers, 14 attributes)
- **European_Bank_Processed.csv** - Processed dataset (1.35MB) with:
  - Engagement Profile classification
  - RSI score (0-1 scale)
  - All calculated metrics

## Documentation
- **README.md** - Project overview, technology stack, deliverables
- **START_HERE.md** - 2-step execution guide with metrics table
- **QUICKSTART.md** - Step-by-step commands and dashboard access
- **EXECUTIVE_SUMMARY.md** - Key findings with validated metrics
- **RESEARCH_PAPER.md** - Full methodology and results
- **PROJECT_MAP.md** - This file
- **PROJECT_COMPLETION.md** - Project status and notes
- **INDEX.md** - Documentation index and navigation

## Technology Stack
- **Python:** 3.13+ (.venv virtual environment)
- **Analytics:** pandas 2.3.3, numpy 2.4.2, scipy 1.17.0
- **Dashboard:** streamlit 1.53.1, plotly 5.17.0
- **Total Dependencies:** 40+ packages (see requirements.txt)
