"""
Customer Engagement & Product Utilization Analytics Dashboard
Streamlit Web Application
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Customer Engagement Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 10px;
        color: #1f77b4;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #666;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING & CACHING
# ============================================================================

@st.cache_data
def load_data():
    """Load processed dataset"""
    filepath = r'w:\Unified_Mentor\Finance_Analytics\Customer Engagement\European_Bank_Processed.csv'
    df = pd.read_csv(filepath)
    if 'RelationshipStrengthIndex' not in df.columns and 'RSI' in df.columns:
        df['RelationshipStrengthIndex'] = df['RSI']
    return df


def prepare_filtered_data(df, filters):
    """Apply filters to dataframe"""
    filtered_df = df.copy()
    
    # Engagement filter
    if filters['engagement'] != 'All':
        filtered_df = filtered_df[filtered_df['EngagementProfile'] == filters['engagement']]
    
    # Product count filter
    if filters['products'][0] is not None:
        filtered_df = filtered_df[
            (filtered_df['NumOfProducts'] >= filters['products'][0]) &
            (filtered_df['NumOfProducts'] <= filters['products'][1])
        ]
    
    # Balance range filter
    if filters['balance'][0] is not None:
        filtered_df = filtered_df[
            (filtered_df['Balance'] >= filters['balance'][0]) &
            (filtered_df['Balance'] <= filters['balance'][1])
        ]
    
    # Salary range filter
    if filters['salary'][0] is not None:
        filtered_df = filtered_df[
            (filtered_df['EstimatedSalary'] >= filters['salary'][0]) &
            (filtered_df['EstimatedSalary'] <= filters['salary'][1])
        ]
    
    # Geography filter
    if filters['geography'] != 'All':
        filtered_df = filtered_df[filtered_df['Geography'] == filters['geography']]
    
    # Active status filter
    if filters['activity'] != 'All':
        active_status = 1 if filters['activity'] == 'Active' else 0
        filtered_df = filtered_df[filtered_df['IsActiveMember'] == active_status]
    
    return filtered_df


# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    # Load data
    df = load_data()
    
    # Sidebar - Title and Logo
    st.sidebar.markdown("<h1 style='text-align: center; color: #1f77b4;'>🏦</h1>", unsafe_allow_html=True)
    st.sidebar.markdown("<h2 style='text-align: center;'>Customer Engagement Analytics</h2>", unsafe_allow_html=True)
    st.sidebar.markdown("---")
    
    # Navigation
    page = st.sidebar.radio(
        "Select Module:",
        [
            "📈 Overview",
            "🔍 Engagement Analysis",
            "📦 Product Utilization",
            "💰 Financial Analysis",
            "⚠️ At-Risk Customers",
            "🎯 Retention Scoring"
        ]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Filters")
    
    # Define filters
    filters = {
        'engagement': st.sidebar.selectbox(
            "Engagement Profile",
            ['All'] + df['EngagementProfile'].unique().tolist()
        ),
        'products': st.sidebar.slider(
            "Number of Products",
            min_value=int(df['NumOfProducts'].min()),
            max_value=int(df['NumOfProducts'].max()),
            value=(1, 4),
            step=1
        ),
        'balance': st.sidebar.slider(
            "Balance Range ($)",
            min_value=0,
            max_value=int(df['Balance'].max()),
            value=(0, int(df['Balance'].max())),
            step=10000
        ),
        'salary': st.sidebar.slider(
            "Salary Range ($)",
            min_value=int(df['EstimatedSalary'].min()),
            max_value=int(df['EstimatedSalary'].max()),
            value=(int(df['EstimatedSalary'].min()), int(df['EstimatedSalary'].max())),
            step=10000
        ),
        'geography': st.sidebar.selectbox(
            "Geography",
            ['All'] + df['Geography'].unique().tolist()
        ),
        'activity': st.sidebar.selectbox(
            "Activity Status",
            ['All', 'Active', 'Inactive']
        )
    }
    
    # Apply filters
    filtered_df = prepare_filtered_data(df, filters)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"**Filtered Dataset:** {len(filtered_df):,} customers")
    
    # ========================================================================
    # PAGE 1: OVERVIEW
    # ========================================================================
    
    if page == "📈 Overview":
        st.markdown("<h1 class='main-header'>Customer Engagement & Retention Overview</h1>", unsafe_allow_html=True)
        st.markdown("Strategic insights on customer behavior, engagement, and retention drivers")
        st.markdown("---")
        
        # Key Metrics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            total_customers = len(filtered_df)
            st.metric("Total Customers", f"{total_customers:,}")
        
        with col2:
            churn_rate = filtered_df['Exited'].mean()
            st.metric("Churn Rate", f"{churn_rate:.2%}")
        
        with col3:
            avg_balance = filtered_df['Balance'].mean()
            st.metric("Avg Balance", f"${avg_balance:,.0f}")
        
        with col4:
            avg_products = filtered_df['NumOfProducts'].mean()
            st.metric("Avg Products", f"{avg_products:.2f}")
        
        with col5:
            avg_rsi = filtered_df['RelationshipStrengthIndex'].mean()
            st.metric("Avg RSI Score", f"{avg_rsi:.3f}")
        
        st.markdown("---")
        
        # Dashboard sections
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Churn Distribution")
            churn_counts = filtered_df['Exited'].value_counts()
            fig = go.Figure(data=[
                go.Pie(
                    labels=['Retained', 'Churned'],
                    values=[churn_counts[0], churn_counts[1]],
                    marker=dict(colors=['#2ecc71', '#e74c3c']),
                    hole=0.4
                )
            ])
            fig.update_layout(height=400, showlegend=True)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("🌍 Churn by Geography")
            geo_churn = filtered_df.groupby('Geography')['Exited'].mean().sort_values(ascending=False)
            fig = go.Figure(data=[
                go.Bar(
                    x=geo_churn.index,
                    y=geo_churn.values,
                    marker=dict(color=['#e74c3c', '#f39c12', '#2ecc71']),
                    text=[f'{v:.1%}' for v in geo_churn.values],
                    textposition='auto'
                )
            ])
            fig.update_layout(height=400, xaxis_title="Geography", yaxis_title="Churn Rate")
            st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("👥 Churn by Gender")
            gender_churn = filtered_df.groupby('Gender')['Exited'].mean()
            fig = go.Figure(data=[
                go.Bar(
                    x=gender_churn.index,
                    y=gender_churn.values,
                    marker=dict(color=['#3498db', '#e91e63']),
                    text=[f'{v:.1%}' for v in gender_churn.values],
                    textposition='auto'
                )
            ])
            fig.update_layout(height=400, xaxis_title="Gender", yaxis_title="Churn Rate")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("📍 Churn by Age Group")
            filtered_df['AgeGroup'] = pd.cut(filtered_df['Age'], bins=[0, 30, 40, 50, 60, 100],
                                           labels=['<30', '30-40', '40-50', '50-60', '60+'])
            age_churn = filtered_df.groupby('AgeGroup')['Exited'].agg(['count', 'mean'])
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=age_churn.index,
                y=age_churn['mean'],
                marker=dict(color=age_churn['mean'], colorscale='Reds'),
                text=[f'{v:.1%}' for v in age_churn['mean']],
                textposition='auto',
                name='Churn Rate'
            ))
            fig.update_layout(height=400, xaxis_title="Age Group", yaxis_title="Churn Rate")
            st.plotly_chart(fig, use_container_width=True)
    
    # ========================================================================
    # PAGE 2: ENGAGEMENT ANALYSIS
    # ========================================================================
    
    elif page == "🔍 Engagement Analysis":
        st.markdown("<h1 class='main-header'>Engagement vs Churn Analysis</h1>", unsafe_allow_html=True)
        st.markdown("Understanding how customer engagement drives retention")
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            active_count = (filtered_df['IsActiveMember'] == 1).sum()
            st.metric("Active Members", f"{active_count:,}")
        
        with col2:
            active_churn = filtered_df[filtered_df['IsActiveMember'] == 1]['Exited'].mean()
            st.metric("Active Member Churn", f"{active_churn:.2%}")
        
        with col3:
            inactive_churn = filtered_df[filtered_df['IsActiveMember'] == 0]['Exited'].mean()
            st.metric("Inactive Member Churn", f"{inactive_churn:.2%}")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📋 Engagement Profile Distribution")
            engagement_dist = filtered_df['EngagementProfile'].value_counts()
            fig = go.Figure(data=[
                go.Bar(
                    x=engagement_dist.index,
                    y=engagement_dist.values,
                    marker=dict(color=['#3498db', '#e74c3c', '#f39c12', '#2ecc71']),
                    text=engagement_dist.values,
                    textposition='auto'
                )
            ])
            fig.update_layout(height=400, xaxis_title="Engagement Profile", yaxis_title="Count",
                            xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("⚡ Churn by Engagement Profile")
            engagement_churn = filtered_df.groupby('EngagementProfile')['Exited'].mean().sort_values(ascending=False)
            fig = go.Figure(data=[
                go.Bar(
                    x=engagement_churn.index,
                    y=engagement_churn.values,
                    marker=dict(color=engagement_churn.values, colorscale='Reds'),
                    text=[f'{v:.1%}' for v in engagement_churn.values],
                    textposition='auto'
                )
            ])
            fig.update_layout(height=400, xaxis_title="Engagement Profile", yaxis_title="Churn Rate",
                            xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Activity Status Impact")
            activity_data = filtered_df.groupby('IsActiveMember').agg({
                'Exited': ['count', 'sum', 'mean']
            }).round(4)
            activity_data.columns = ['Total', 'Churned', 'Churn_Rate']
            # Only rename if we have both active and inactive members
            if len(activity_data) == 2:
                activity_data.index = ['Inactive', 'Active']
            elif len(activity_data) == 1:
                activity_data.index = ['Active' if activity_data.index[0] == 1 else 'Inactive']
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                name='Retained',
                x=activity_data.index,
                y=activity_data['Total'] - activity_data['Churned'],
                marker_color='#2ecc71'
            ))
            fig.add_trace(go.Bar(
                name='Churned',
                x=activity_data.index,
                y=activity_data['Churned'],
                marker_color='#e74c3c'
            ))
            fig.update_layout(height=400, barmode='stack', yaxis_title="Customer Count")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("📈 Engagement Metrics Table")
            engagement_churn = filtered_df.groupby('EngagementProfile').agg({
                'Exited': ['count', 'sum', 'mean'],
                'Balance': 'mean',
                'RelationshipStrengthIndex': 'mean'
            }).round(2)
            engagement_churn.columns = ['Total', 'Churned', 'Churn_Rate', 'Avg_Balance', 'Avg_RSI']
            st.dataframe(engagement_churn, use_container_width=True)
    
    # ========================================================================
    # PAGE 3: PRODUCT UTILIZATION
    # ========================================================================
    
    elif page == "📦 Product Utilization":
        st.markdown("<h1 class='main-header'>Product Utilization & Cross-Sell Impact</h1>", unsafe_allow_html=True)
        st.markdown("Analyzing how product adoption drives customer retention")
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            multi_product_pct = (filtered_df['NumOfProducts'] >= 2).mean()
            st.metric("Multi-Product Customers", f"{multi_product_pct:.1%}")
        
        with col2:
            cc_adoption = filtered_df['HasCrCard'].mean()
            st.metric("Credit Card Adoption", f"{cc_adoption:.1%}")
        
        with col3:
            avg_products = filtered_df['NumOfProducts'].mean()
            st.metric("Average Products/Customer", f"{avg_products:.2f}")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🛍️ Products per Customer Distribution")
            product_dist = filtered_df['NumOfProducts'].value_counts().sort_index()
            fig = go.Figure(data=[
                go.Bar(
                    x=product_dist.index,
                    y=product_dist.values,
                    marker_color='steelblue',
                    text=product_dist.values,
                    textposition='auto'
                )
            ])
            fig.update_layout(height=400, xaxis_title="Number of Products", yaxis_title="Customer Count")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("📉 Churn by Product Count")
            product_churn = filtered_df.groupby('NumOfProducts')['Exited'].mean()
            fig = go.Figure(data=[
                go.Scatter(
                    x=product_churn.index,
                    y=product_churn.values,
                    mode='lines+markers',
                    marker=dict(size=10, color='#e74c3c'),
                    line=dict(color='#e74c3c', width=2),
                    name='Churn Rate'
                )
            ])
            fig.update_layout(height=400, xaxis_title="Number of Products", yaxis_title="Churn Rate")
            st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("💳 Credit Card Impact")
            cc_churn = filtered_df.groupby('HasCrCard')['Exited'].agg(['count', 'sum', 'mean'])
            cc_churn.index = ['No Credit Card', 'Has Credit Card']
            cc_churn.columns = ['Total', 'Churned', 'Churn_Rate']
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                name='Retained',
                x=cc_churn.index,
                y=cc_churn['Total'] - cc_churn['Churned'],
                marker_color='#2ecc71'
            ))
            fig.add_trace(go.Bar(
                name='Churned',
                x=cc_churn.index,
                y=cc_churn['Churned'],
                marker_color='#e74c3c'
            ))
            fig.update_layout(height=400, barmode='stack', yaxis_title="Customer Count")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("📊 Product Utilization Metrics")
            product_metrics = filtered_df.groupby('NumOfProducts').agg({
                'Exited': ['count', 'sum', 'mean'],
                'Balance': 'mean',
                'Tenure': 'mean'
            }).round(2)
            product_metrics.columns = ['Total', 'Churned', 'Churn_Rate', 'Avg_Balance', 'Avg_Tenure']
            st.dataframe(product_metrics, use_container_width=True)
    
    # ========================================================================
    # PAGE 4: FINANCIAL ANALYSIS
    # ========================================================================
    
    elif page == "💰 Financial Analysis":
        st.markdown("<h1 class='main-header'>Financial Commitment vs Engagement</h1>", unsafe_allow_html=True)
        st.markdown("Analyzing balance, salary, and engagement relationships")
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_balance = filtered_df['Balance'].mean()
            st.metric("Average Balance", f"${avg_balance:,.0f}")
        
        with col2:
            avg_salary = filtered_df['EstimatedSalary'].mean()
            st.metric("Average Salary", f"${avg_salary:,.0f}")
        
        with col3:
            balance_salary_ratio = (filtered_df['Balance'].sum() / filtered_df['EstimatedSalary'].sum())
            st.metric("Balance/Salary Ratio", f"{balance_salary_ratio:.3f}")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("💰 Balance Distribution")
            fig = go.Figure()
            fig.add_trace(go.Histogram(
                x=filtered_df[filtered_df['Exited'] == 0]['Balance'],
                name='Retained',
                marker_color='#2ecc71',
                opacity=0.7,
                nbinsx=30
            ))
            fig.add_trace(go.Histogram(
                x=filtered_df[filtered_df['Exited'] == 1]['Balance'],
                name='Churned',
                marker_color='#e74c3c',
                opacity=0.7,
                nbinsx=30
            ))
            fig.update_layout(height=400, xaxis_title="Balance ($)", yaxis_title="Frequency",
                            barmode='overlay')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("💼 Salary Distribution")
            fig = go.Figure()
            fig.add_trace(go.Histogram(
                x=filtered_df[filtered_df['Exited'] == 0]['EstimatedSalary'],
                name='Retained',
                marker_color='#2ecc71',
                opacity=0.7,
                nbinsx=30
            ))
            fig.add_trace(go.Histogram(
                x=filtered_df[filtered_df['Exited'] == 1]['EstimatedSalary'],
                name='Churned',
                marker_color='#e74c3c',
                opacity=0.7,
                nbinsx=30
            ))
            fig.update_layout(height=400, xaxis_title="Salary ($)", yaxis_title="Frequency",
                            barmode='overlay')
            st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Balance vs Activity")
            try:
                filtered_df['BalanceSegment'] = pd.qcut(filtered_df['Balance'], 
                                                         q=3,
                                                         labels=['Low', 'Medium', 'High'],
                                                         duplicates='drop')
            except ValueError:
                # Handle case where duplicates='drop' reduces bins
                filtered_df['BalanceSegment'] = pd.qcut(filtered_df['Balance'], 
                                                         q=3,
                                                         duplicates='drop')
            # Convert intervals to strings for JSON serialization
            filtered_df['BalanceSegment'] = filtered_df['BalanceSegment'].astype(str)
            balance_activity = filtered_df.groupby(['BalanceSegment', 'IsActiveMember'])['Exited'].mean().unstack(fill_value=0)
            # Only rename columns if we have the expected columns
            if len(balance_activity.columns) == 2:
                balance_activity.columns = ['Inactive', 'Active']
            elif len(balance_activity.columns) == 1:
                balance_activity.columns = ['Active' if balance_activity.columns[0] == 1 else 'Inactive']
            
            fig = go.Figure()
            if 'Inactive' in balance_activity.columns:
                fig.add_trace(go.Bar(name='Inactive', x=balance_activity.index, y=balance_activity['Inactive'],
                                    marker_color='#e74c3c'))
            if 'Active' in balance_activity.columns:
                fig.add_trace(go.Bar(name='Active', x=balance_activity.index, y=balance_activity['Active'],
                                    marker_color='#2ecc71'))
            fig.update_layout(height=400, barmode='group', xaxis_title="Balance Segment", yaxis_title="Churn Rate")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("📈 Balance vs Churn Correlation")
            if len(filtered_df) > 0:
                balance_ranges = pd.cut(filtered_df['Balance'], bins=5, duplicates='drop')
                balance_ranges = balance_ranges.astype(str)
                balance_churn = filtered_df.groupby(balance_ranges)['Exited'].mean()
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=[str(x) for x in balance_churn.index],
                    y=balance_churn.values,
                    mode='lines+markers',
                marker=dict(size=10, color='#3498db'),
                line=dict(color='#3498db', width=2),
                name='Churn Rate'
            ))
                fig.update_layout(height=400, xaxis_title="Balance Range", yaxis_title="Churn Rate")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("No data available with current filters")
    
    # ========================================================================
    # PAGE 5: AT-RISK CUSTOMERS
    # ========================================================================
    
    elif page == "⚠️ At-Risk Customers":
        st.markdown("<h1 class='main-header'>At-Risk Customer Detection</h1>", unsafe_allow_html=True)
        st.markdown("Identifying high-value customers with churn risk")
        st.markdown("---")
        
        # Define at-risk segments
        high_balance_threshold = filtered_df['Balance'].quantile(0.75)
        
        # At-risk premium (high balance + inactive)
        at_risk_premium = filtered_df[
            (filtered_df['Balance'] > high_balance_threshold) &
            (filtered_df['IsActiveMember'] == 0)
        ].copy()
        
        # At-risk active (active but low RSI)
        at_risk_active_low_rsi = filtered_df[
            (filtered_df['IsActiveMember'] == 1) &
            (filtered_df['RelationshipStrengthIndex'] < filtered_df['RelationshipStrengthIndex'].quantile(0.25)) &
            (filtered_df['Exited'] == 0)
        ].copy()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("At-Risk Premium", f"{len(at_risk_premium):,}")
        
        with col2:
            st.metric("Premium Churn Rate", f"{at_risk_premium['Exited'].mean():.1%}")
        
        with col3:
            premium_value = at_risk_premium['Balance'].sum()
            st.metric("Premium AUM", f"${premium_value/1e6:.1f}M")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("⚠️ At-Risk Customer Segments")
            at_risk_segments = {
                'High Balance + Inactive': len(at_risk_premium),
                'Active + Low RSI': len(at_risk_active_low_rsi),
                'Senior (60+) + Inactive': len(filtered_df[(filtered_df['Age'] >= 60) & (filtered_df['IsActiveMember'] == 0)]),
                'New (0-2 yrs) + Inactive': len(filtered_df[(filtered_df['Tenure'] <= 2) & (filtered_df['IsActiveMember'] == 0)])
            }
            
            fig = go.Figure(data=[
                go.Bar(
                    x=list(at_risk_segments.keys()),
                    y=list(at_risk_segments.values()),
                    marker_color=['#e74c3c', '#f39c12', '#9b59b6', '#e67e22'],
                    text=list(at_risk_segments.values()),
                    textposition='auto'
                )
            ])
            fig.update_layout(height=400, xaxis_tickangle=-45, yaxis_title="Customer Count")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("📊 At-Risk Premium Metrics")
            metrics = {
                'Count': len(at_risk_premium),
                'Churn Rate': f"{at_risk_premium['Exited'].mean():.1%}",
                'Avg Balance': f"${at_risk_premium['Balance'].mean():,.0f}",
                'Avg Salary': f"${at_risk_premium['EstimatedSalary'].mean():,.0f}",
                'Avg Age': f"{at_risk_premium['Age'].mean():.0f}",
                'Avg Tenure': f"{at_risk_premium['Tenure'].mean():.1f} yrs",
                'Avg Products': f"{at_risk_premium['NumOfProducts'].mean():.1f}",
                'Avg RSI': f"{at_risk_premium['RelationshipStrengthIndex'].mean():.3f}"
            }
            
            metrics_df = pd.DataFrame(list(metrics.items()), columns=['Metric', 'Value'])
            st.dataframe(metrics_df, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        
        st.subheader("🔍 Detailed At-Risk Premium Customer List")
        if len(at_risk_premium) > 0:
            display_cols = ['CustomerId', 'Geography', 'Gender', 'Age', 'Tenure', 'Balance', 
                          'EstimatedSalary', 'NumOfProducts', 'RelationshipStrengthIndex', 'Exited']
            st.dataframe(at_risk_premium[display_cols].head(20), use_container_width=True, hide_index=True)
            
            if len(at_risk_premium) > 20:
                st.info(f"Showing 20 of {len(at_risk_premium)} at-risk premium customers")
        else:
            st.info("No at-risk premium customers found with current filters")
    
    # ========================================================================
    # PAGE 6: RETENTION SCORING
    # ========================================================================
    
    elif page == "🎯 Retention Scoring":
        st.markdown("<h1 class='main-header'>Retention Strength Scoring</h1>", unsafe_allow_html=True)
        st.markdown("Measuring customer relationship strength and retention likelihood")
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_rsi = filtered_df['RelationshipStrengthIndex'].mean()
            st.metric("Avg RSI Score", f"{avg_rsi:.3f}")
        
        with col2:
            high_rsi_count = (filtered_df['RelationshipStrengthIndex'] >= 0.7).sum()
            st.metric("High RSI Customers (≥0.7)", f"{high_rsi_count:,}")
        
        with col3:
            high_rsi_churn = filtered_df[filtered_df['RelationshipStrengthIndex'] >= 0.7]['Exited'].mean()
            st.metric("High RSI Churn Rate", f"{high_rsi_churn:.2%}")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 RSI Score Distribution")
            fig = go.Figure()
            fig.add_trace(go.Histogram(
                x=filtered_df[filtered_df['Exited'] == 0]['RelationshipStrengthIndex'],
                name='Retained',
                marker_color='#2ecc71',
                nbinsx=30,
                opacity=0.7
            ))
            fig.add_trace(go.Histogram(
                x=filtered_df[filtered_df['Exited'] == 1]['RelationshipStrengthIndex'],
                name='Churned',
                marker_color='#e74c3c',
                nbinsx=30,
                opacity=0.7
            ))
            fig.update_layout(height=400, xaxis_title="RSI Score", yaxis_title="Frequency",
                            barmode='overlay')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("🎯 Churn by RSI Tier")
            filtered_df['RSI_Tier'] = pd.cut(filtered_df['RelationshipStrengthIndex'],
                                            bins=[0, 0.25, 0.5, 0.75, 1.0],
                                            labels=['Low (0-0.25)', 'Medium (0.25-0.5)', 
                                                   'High (0.5-0.75)', 'Very High (0.75+)'])
            
            rsi_churn = filtered_df.groupby('RSI_Tier')['Exited'].agg(['count', 'sum', 'mean'])
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                name='Retained',
                x=rsi_churn.index,
                y=rsi_churn['count'] - rsi_churn['sum'],
                marker_color='#2ecc71'
            ))
            fig.add_trace(go.Bar(
                name='Churned',
                x=rsi_churn.index,
                y=rsi_churn['sum'],
                marker_color='#e74c3c'
            ))
            fig.update_layout(height=400, barmode='stack', yaxis_title="Customer Count")
            st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 RSI Metrics by Tier")
            rsi_metrics = filtered_df.groupby('RSI_Tier').agg({
                'Exited': ['count', 'mean'],
                'RelationshipStrengthIndex': 'mean',
                'Age': 'mean',
                'Tenure': 'mean',
                'Balance': 'mean'
            }).round(2)
            rsi_metrics.columns = ['Total', 'Churn_Rate', 'Avg_RSI', 'Avg_Age', 'Avg_Tenure', 'Avg_Balance']
            st.dataframe(rsi_metrics, use_container_width=True)
        
        with col2:
            st.subheader("🏆 Sticky Customer Profile")
            sticky_customers = filtered_df[
                (filtered_df['IsActiveMember'] == 1) &
                (filtered_df['NumOfProducts'] >= 2) &
                (filtered_df['Exited'] == 0)
            ]
            
            sticky_metrics = {
                'Count': len(sticky_customers),
                'Pct of Base': f"{len(sticky_customers)/len(filtered_df):.1%}",
                'Avg RSI': f"{sticky_customers['RelationshipStrengthIndex'].mean():.3f}",
                'Avg Balance': f"${sticky_customers['Balance'].mean():,.0f}",
                'Avg Tenure': f"{sticky_customers['Tenure'].mean():.1f} yrs"
            }
            
            sticky_df = pd.DataFrame(list(sticky_metrics.items()), columns=['Metric', 'Value'])
            st.dataframe(sticky_df, use_container_width=True, hide_index=True)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<p style='text-align: center; color: #666; font-size: 0.9rem;'>"
        f"Customer Engagement & Product Utilization Analytics Dashboard | Updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        "</p>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
