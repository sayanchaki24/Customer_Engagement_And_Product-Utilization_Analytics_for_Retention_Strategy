# Customer Engagement & Product Utilization Analytics for Retention Strategy

## Abstract
Banks often focus on demographics or balances when designing retention strategies, but customer engagement and product depth are stronger predictors of long‑term loyalty. This study evaluates churn through behavior, product utilization, and relationship strength metrics to guide engagement‑driven retention strategies.

## Background
Customers with strong financial profiles still churn due to low engagement, shallow product usage, and weak relationship depth. Understanding these behavioral signals enables precision retention programs and cross‑sell strategies.

## Dataset
**Source:** European_Bank.csv

**Key Fields:**
CustomerId, Surname, CreditScore, Geography, Gender, Age, Tenure, Balance, NumOfProducts, HasCrCard, IsActiveMember, EstimatedSalary, Exited.

## Methodology
**Descriptive Analytics Approach** (no machine learning, no train/test splits)

1. **Data Ingestion & Validation**
   - Load 10,000 records and confirm binary consistency for IsActiveMember and Exited flags.
   
2. **Engagement Classification** (4 Profiles)
   - **Active Engaged:** IsActiveMember=1, NumOfProducts ≥ 2 (2,588 customers, 9.7% churn)
   - **Active Low-Product:** IsActiveMember=1, NumOfProducts = 1 (2,563 customers, 18.9% churn)
   - **Inactive High-Balance:** IsActiveMember=0, Balance > $100K (2,456 customers, 32.3% churn)
   - **Inactive Disengaged:** IsActiveMember=0, Balance ≤ $100K (2,393 customers, 21.2% churn)

3. **Product Utilization Analysis**
   - Churn by product count: 1-product (28%), 2-product (8%), 3-product (83%), 4-product (100%)
   - Product Depth Index: 1.53x retention premium for multi-product users

4. **Financial Commitment vs Engagement**
   - Balance quartiles: Q1 $0-4K (21.4% churn), Q2-Q4 progressively higher risk
   - Inactive high-balance segment: $88.7M AUM at risk (23.7% churn)

5. **Retention Strength Assessment**
   - **RSI Formula:** 0.35×Active + 0.25×BalanceNorm + 0.20×ProductsNorm + 0.15×HasCC + 0.05×TenureNorm
   - RSI Mean: 0.423 (SD: 0.197), Median: 0.427
   - 5 RSI tiers for retention scoring

## Key Results (Validated)
- **Engagement Retention Ratio:** 1.17x (active members 37% lower churn)
- **Product Depth Index:** 1.53x (multi-product premium)
- **High-Balance Disengagement:** 23.7% churn, $88.7M AUM at risk
- **Credit Card Stickiness:** 1.01x (marginal stabilizing effect)
- **RSI Effectiveness:** Scores 0-1 correlate directly with churn probability
6. **KPIs**
   - Engagement Retention Ratio
   - Product Depth Index
   - High‑Balance Disengagement Rate
   - Credit Card Stickiness Score
   - Relationship Strength Index

## Insights (Summary)
- Active engagement consistently lowers churn.
- Multi‑product adoption correlates with improved retention.
- High‑balance, low‑engagement customers are the most fragile segment.
- RSI distinguishes stable customers from churn‑prone profiles.

## Recommendations
- Re‑engage premium customers with personalized outreach and benefits.
- Promote product bundles to move single‑product users to multi‑product tiers.
- Use RSI thresholds to trigger proactive retention workflows.

## Deliverables
- **Dashboard:** Streamlit app with filters and module views.
- **Data Output:** European_Bank_Processed.csv with engagement profiles and RSI.

## Conclusion
Retention strategy is most effective when grounded in customer behavior, product depth, and relationship strength—rather than balances alone.
