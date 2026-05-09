"""
Customer Engagement & Product Utilization Analytics for Retention Strategy
Simplified analysis (no visualization)
"""

import pandas as pd
import numpy as np
from scipy import stats
import warnings

warnings.filterwarnings('ignore')

# ============================================================================
# 1. DATA INGESTION & VALIDATION
# ============================================================================

def load_and_validate_data(filepath):
    """Load and validate the dataset"""
    print("=" * 80)
    print("STEP 1: DATA INGESTION & VALIDATION")
    print("=" * 80)
    
    df = pd.read_csv(filepath)
    
    print(f"\nDataset Shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"\nData Types:\n{df.dtypes}")
    
    # Validation checks
    print("\n--- VALIDATION CHECKS ---")
    
    # Check for missing values
    print(f"\nMissing Values:\n{df.isnull().sum()}")
    
    # Binary variables consistency
    binary_vars = ['HasCrCard', 'IsActiveMember', 'Exited']
    for var in binary_vars:
        unique_vals = df[var].unique()
        print(f"{var} unique values: {sorted(unique_vals)}")
        assert set(unique_vals).issubset({0, 1}), f"{var} contains non-binary values"
    
    # Churn distribution
    print(f"\nChurn Distribution:\n{df['Exited'].value_counts()}")
    print(f"Churn Rate: {df['Exited'].mean():.2%}")
    
    # Numerical columns summary
    print(f"\nNumerical Summary:\n{df.describe()}")
    
    # Geography distribution
    print(f"\nGeography Distribution:\n{df['Geography'].value_counts()}")
    
    return df


# ============================================================================
# 2. ENGAGEMENT CLASSIFICATION
# ============================================================================

def classify_engagement(df):
    """Create engagement profiles"""
    print("\n" + "=" * 80)
    print("STEP 2: ENGAGEMENT CLASSIFICATION")
    print("=" * 80)
    
    df_analysis = df.copy()
    
    # Create engagement tiers
    median_balance = df_analysis['Balance'].median()
    
    def categorize_engagement(row):
        if row['IsActiveMember'] == 1 and row['NumOfProducts'] > 1:
            return 'Active Engaged'
        elif row['IsActiveMember'] == 0 and row['Balance'] > median_balance:
            return 'Inactive High-Balance'
        elif row['IsActiveMember'] == 1 and row['NumOfProducts'] <= 1:
            return 'Active Low-Product'
        else:
            return 'Inactive Disengaged'
    
    df_analysis['EngagementProfile'] = df_analysis.apply(categorize_engagement, axis=1)
    
    print(f"\nEngagement Profile Distribution:\n{df_analysis['EngagementProfile'].value_counts()}")
    
    # Churn by engagement profile
    engagement_churn = df_analysis.groupby('EngagementProfile').agg({
        'Exited': ['count', 'sum', 'mean']
    }).round(4)
    engagement_churn.columns = ['Total_Customers', 'Churned', 'Churn_Rate']
    engagement_churn['Retained'] = engagement_churn['Total_Customers'] - engagement_churn['Churned']
    
    print(f"\nChurn Analysis by Engagement Profile:\n{engagement_churn}")
    
    return df_analysis


# ============================================================================
# 3. PRODUCT UTILIZATION ANALYSIS
# ============================================================================

def analyze_product_utilization(df):
    """Analyze product depth and breadth"""
    print("\n" + "=" * 80)
    print("STEP 3: PRODUCT UTILIZATION ANALYSIS")
    print("=" * 80)
    
    print(f"\nProduct Count Distribution:\n{df['NumOfProducts'].value_counts().sort_index()}")
    
    product_analysis = df.groupby('NumOfProducts').agg({
        'CustomerId': 'count',
        'Balance': 'mean',
        'EstimatedSalary': 'mean',
        'Exited': ['sum', 'mean']
    }).round(2)
    product_analysis.columns = ['Count', 'Avg_Balance', 'Avg_Salary', 'Churned', 'Churn_Rate']
    
    print(f"\nProduct Utilization & Churn:\n{product_analysis}")
    
    # Product Depth Index
    product_depth_index = (df['NumOfProducts'] * df['IsActiveMember']).mean()
    print(f"\nProduct Depth Index (avg active products): {product_depth_index:.3f}")
    
    return df


# ============================================================================
# 4. FINANCIAL COMMITMENT ANALYSIS
# ============================================================================

def analyze_financial_commitment(df):
    """Analyze balance and salary patterns"""
    print("\n" + "=" * 80)
    print("STEP 4: FINANCIAL COMMITMENT ANALYSIS")
    print("=" * 80)
    
    # Balance tiers
    balance_quartiles = df['Balance'].quantile([0, 0.25, 0.5, 0.75, 1.0])
    print(f"\nBalance Quartiles:\n{balance_quartiles}")
    
    # High balance definition (75th percentile)
    high_balance_threshold = df['Balance'].quantile(0.75)
    high_balance_churn_rate = df[df['Balance'] > high_balance_threshold]['Exited'].mean()
    low_balance_churn_rate = df[df['Balance'] <= high_balance_threshold]['Exited'].mean()
    
    print(f"\nHigh-Balance Customers (>75th percentile):")
    print(f"  Count: {(df['Balance'] > high_balance_threshold).sum()}")
    print(f"  Churn Rate: {high_balance_churn_rate:.2%}")
    print(f"  Average Balance: ${df[df['Balance'] > high_balance_threshold]['Balance'].mean():,.0f}")
    
    print(f"\nLow-Balance Customers (<=75th percentile):")
    print(f"  Count: {(df['Balance'] <= high_balance_threshold).sum()}")
    print(f"  Churn Rate: {low_balance_churn_rate:.2%}")
    
    # Credit card ownership impact
    cc_churn = df[df['HasCrCard'] == 1]['Exited'].mean()
    no_cc_churn = df[df['HasCrCard'] == 0]['Exited'].mean()
    credit_card_stickiness = (1 - cc_churn) / (1 - no_cc_churn) if no_cc_churn > 0 else 0
    
    print(f"\nCredit Card Impact:")
    print(f"  With CC - Churn Rate: {cc_churn:.2%}, Retention: {(1-cc_churn):.2%}")
    print(f"  Without CC - Churn Rate: {no_cc_churn:.2%}, Retention: {(1-no_cc_churn):.2%}")
    print(f"  Credit Card Stickiness Score: {credit_card_stickiness:.3f}")
    
    return df


# ============================================================================
# 5. RETENTION STRENGTH SCORING
# ============================================================================

def assess_retention_strength(df):
    """Calculate retention strength indicators"""
    print("\n" + "=" * 80)
    print("STEP 5: RETENTION STRENGTH ASSESSMENT")
    print("=" * 80)
    
    # Retention Strength Indicator (RSI)
    # Factors: IsActiveMember, NumOfProducts, Balance, HasCrCard, Tenure
    
    df_rsi = df.copy()
    
    # Normalize factors (0-1 scale)
    df_rsi['balance_norm'] = (df_rsi['Balance'] - df_rsi['Balance'].min()) / (df_rsi['Balance'].max() - df_rsi['Balance'].min())
    df_rsi['tenure_norm'] = (df_rsi['Tenure'] - df_rsi['Tenure'].min()) / (df_rsi['Tenure'].max() - df_rsi['Tenure'].min())
    df_rsi['products_norm'] = (df_rsi['NumOfProducts'] - 1) / (df_rsi['NumOfProducts'].max() - 1)
    
    # RSI = 0.35*active + 0.25*balance_norm + 0.20*products_norm + 0.15*cc + 0.05*tenure_norm
    df_rsi['RSI'] = (0.35 * df_rsi['IsActiveMember'] + 
                     0.25 * df_rsi['balance_norm'] + 
                     0.20 * df_rsi['products_norm'] + 
                     0.15 * df_rsi['HasCrCard'] + 
                     0.05 * df_rsi['tenure_norm'])
    
    print(f"\nRetention Strength Indicator (RSI) Statistics:")
    print(f"  Mean: {df_rsi['RSI'].mean():.3f}")
    print(f"  Median: {df_rsi['RSI'].median():.3f}")
    print(f"  Std Dev: {df_rsi['RSI'].std():.3f}")
    print(f"  Min: {df_rsi['RSI'].min():.3f}")
    print(f"  Max: {df_rsi['RSI'].max():.3f}")
    
    # RSI by churn status
    print(f"\nRSI by Customer Status:")
    print(f"  Retained Customers - Mean RSI: {df_rsi[df_rsi['Exited']==0]['RSI'].mean():.3f}")
    print(f"  Churned Customers - Mean RSI: {df_rsi[df_rsi['Exited']==1]['RSI'].mean():.3f}")
    
    df = df_rsi.copy()
    
    return df


# ============================================================================
# 6. KEY PERFORMANCE INDICATORS
# ============================================================================

def calculate_kpis(df):
    """Calculate strategic KPIs"""
    print("\n" + "=" * 80)
    print("STEP 6: KEY PERFORMANCE INDICATORS (KPIs)")
    print("=" * 80)
    
    # KPI 1: Engagement Retention Ratio
    active_churn = df[df['IsActiveMember'] == 1]['Exited'].mean()
    inactive_churn = df[df['IsActiveMember'] == 0]['Exited'].mean()
    engagement_retention_ratio = (1 - active_churn) / (1 - inactive_churn) if inactive_churn > 0 else 0
    
    print(f"\nKPI 1: Engagement Retention Ratio")
    print(f"  Active Member Retention: {(1-active_churn):.2%}")
    print(f"  Inactive Member Retention: {(1-inactive_churn):.2%}")
    print(f"  Engagement Retention Ratio: {engagement_retention_ratio:.2f}x")
    
    # KPI 2: Product Depth Index
    multi_product_pct = (df['NumOfProducts'] >= 2).sum() / len(df)
    product_depth_index = df['NumOfProducts'].mean()
    
    print(f"\nKPI 2: Product Depth Index")
    print(f"  Average Products per Customer: {product_depth_index:.2f}")
    print(f"  Multi-Product Customers: {multi_product_pct:.2%}")
    
    # KPI 3: High-Balance Disengagement Rate
    high_balance = df[df['Balance'] > df['Balance'].quantile(0.75)]
    high_balance_disen_rate = (high_balance['Exited'] == 1).sum() / len(high_balance) * 100 if len(high_balance) > 0 else 0
    
    print(f"\nKPI 3: High-Balance Disengagement Rate")
    print(f"  High-Balance Churned: {high_balance_disen_rate:.1f}%")
    print(f"  AUM at Risk (High-Balance Churned): ${high_balance[high_balance['Exited']==1]['Balance'].sum()/1e6:.1f}M")
    
    # KPI 4: Credit Card Stickiness
    with_cc_retention = (1 - df[df['HasCrCard'] == 1]['Exited'].mean())
    without_cc_retention = (1 - df[df['HasCrCard'] == 0]['Exited'].mean())
    cc_stickiness = with_cc_retention / without_cc_retention if without_cc_retention > 0 else 0
    
    print(f"\nKPI 4: Credit Card Stickiness Score")
    print(f"  With Credit Card Retention: {with_cc_retention:.2%}")
    print(f"  Without Credit Card Retention: {without_cc_retention:.2%}")
    print(f"  Stickiness Score: {cc_stickiness:.2f}x")
    
    # KPI 5: Tenure-Churn Correlation
    tenure_churn_corr = df['Tenure'].corr(df['Exited'])
    
    print(f"\nKPI 5: Tenure Impact")
    print(f"  Tenure-Churn Correlation: {tenure_churn_corr:.3f}")
    print(f"  Average Tenure (Retained): {df[df['Exited']==0]['Tenure'].mean():.1f} years")
    print(f"  Average Tenure (Churned): {df[df['Exited']==1]['Tenure'].mean():.1f} years")
    
    return {
        'engagement_retention_ratio': engagement_retention_ratio,
        'product_depth_index': product_depth_index,
        'high_balance_disen_rate': high_balance_disen_rate,
        'credit_card_stickiness': cc_stickiness,
        'tenure_churn_corr': tenure_churn_corr
    }


# ============================================================================
# 7. MAIN EXECUTION
# ============================================================================

def main():
    """Main execution function"""
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 78 + "║")
    print("║" + "Customer Engagement & Product Utilization Analytics".center(78) + "║")
    print("║" + "Retention Strategy Analysis".center(78) + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "=" * 78 + "╝")
    
    # Load data
    df = load_and_validate_data('European_Bank.csv')
    
    # Engagement classification
    df = classify_engagement(df)
    
    # Product utilization
    df = analyze_product_utilization(df)
    
    # Financial commitment
    df = analyze_financial_commitment(df)
    
    # Retention strength
    df = assess_retention_strength(df)
    
    # KPIs
    kpis = calculate_kpis(df)
    
    # Save processed data
    df.to_csv('European_Bank_Processed.csv', index=False)
    print("\n✓ Processed data saved to European_Bank_Processed.csv")
    
    # Summary
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)
    print(f"\nTotal Customers Analyzed: {len(df):,}")
    print(f"Overall Churn Rate: {df['Exited'].mean():.2%}")
    print(f"Total AUM: ${df['Balance'].sum()/1e6:.1f}M")
    print(f"Average AUM per Customer: ${df['Balance'].mean():,.0f}")
    
    return df, kpis


if __name__ == "__main__":
    df_final, kpis_final = main()
