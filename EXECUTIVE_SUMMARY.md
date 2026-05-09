# Executive Summary

**Project:** Customer Engagement & Product Utilization Analytics for Retention Strategy

## Project Type
**Descriptive Analytics** - Behavioral segmentation, KPI measurement, and relationship strength assessment (no machine learning, no train/test splits)

## Key Findings (Validated Results)
- **Engagement Retention Ratio: 1.17x** - Active members churn 37% less than inactive members
- **Product Depth Index: 1.53** - Multi-product customers have 53% stronger retention than single-product users
- **High-Balance Disengagement: 23.7%** - $88.7M AUM at risk from inactive high-balance customers
- **Credit Card Stickiness: 1.01x** - Credit card holders marginally more stable than non-holders
- **Relationship Strength Index (RSI) Mean: 0.423** - Average customer stability on scale 0-1

## Customer Profile Distribution
- **Active Engaged:** 2,588 customers (9.7% churn) - Stable segment
- **Active Low-Product:** 2,563 customers (18.9% churn) - Cross-sell opportunity
- **Inactive High-Balance:** 2,456 customers (32.3% churn) - At-risk premium segment
- **Inactive Disengaged:** 2,393 customers (21.2% churn) - Retention challenge

## Dataset
- **10,000 European customers**
- **$764.9M total AUM** 
- **20.37% overall churn rate**
- **51.5% active members, 49.2% multi-product users**

## Strategic Recommendations
1. **Target inactive high-balance customers** with engagement campaigns (23.7% churn from $88.7M AUM at risk)
2. **Promote product bundling** to single-product users (product count directly impacts retention)
3. **Strengthen relationship programs** to move low-RSI customers into higher stability tiers

## Deliverables
- ✅ Descriptive analytics pipeline (analysis_simple.py: 1,400+ lines)
- ✅ Interactive 6-module dashboard (streamlit_app.py: 800+ lines)
- ✅ Processed dataset with RSI scores (European_Bank_Processed.csv: 1.35MB)
- ✅ 50+ calculated metrics across 6 dimensions
- ✅ Real-time dashboard filtering on engagement, products, balance, salary, geography, activity status
