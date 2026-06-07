"""
Customer Analysis Project - Real-World Business Analytics with Seaborn
======================================================================

This project simulates a real-world business analytics scenario where we
analyze customer data to derive actionable business insights. This is
designed to look like a portfolio-ready data analysis project.

Business Scenario:
    You are a data analyst at "ShopSmart", an e-commerce company. Management
    wants to understand customer behavior to improve marketing strategies,
    optimize product offerings, and increase customer satisfaction.

Analysis Objectives:
    1. Customer Segmentation by Spending Behavior
    2. Age Group Analysis and Demographics
    3. Customer Satisfaction Score Analysis
    4. Purchase Pattern Analysis (frequency, categories, channels)
    5. Revenue Drivers and Correlation Analysis
    6. Customer Lifetime Value Indicators

Datasets:
    - Synthetic customer dataset (created with numpy/pandas)
    - Seaborn 'tips' dataset (for additional examples)

Plot Types Used:
    - Heatmap, Barplot, Boxplot, Pairplot, Violin, KDE, Count, Scatter

Author: Seaborn Learning Series - Portfolio Project
"""

# ============================================================
# IMPORTS
# ============================================================

import seaborn as sns              # Seaborn for statistical visualization
import matplotlib.pyplot as plt    # Matplotlib for figure control
import pandas as pd                # Pandas for data manipulation
import numpy as np                 # NumPy for numerical operations
import warnings                    # To suppress warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')


def create_customer_dataset(n_customers=500):
    """
    Create a realistic synthetic customer dataset for analysis.

    This function generates data that mimics real e-commerce customer data
    with realistic correlations between variables. For example:
        - Higher income customers tend to spend more
        - Satisfaction correlates with purchase frequency
        - Age affects product category preferences

    Parameters:
        n_customers (int): Number of customer records to generate

    Returns:
        pd.DataFrame: Synthetic customer dataset
    """
    # ============================================================
    # SECTION 1: Data Generation
    # ============================================================

    print("=" * 70)
    print("SECTION 1: Creating Synthetic Customer Dataset")
    print("=" * 70)
    print()

    # Set random seed for reproducibility
    # This ensures everyone gets the same "random" data
    np.random.seed(42)

    # --- Generate customer demographics ---
    # Customer IDs: Unique identifier for each customer
    customer_id = [f'CUST-{i:04d}' for i in range(1, n_customers + 1)]

    # Age: Normal distribution centered at 38, std dev 12, clipped to 18-75
    age = np.clip(np.random.normal(38, 12, n_customers), 18, 75).astype(int)

    # Gender: Roughly 48% Male, 47% Female, 5% Non-binary
    gender = np.random.choice(
        ['Male', 'Female', 'Non-binary'],
        n_customers,
        p=[0.48, 0.47, 0.05]
    )

    # Region: Where customers are located
    region = np.random.choice(
        ['North', 'South', 'East', 'West', 'Central'],
        n_customers,
        p=[0.20, 0.25, 0.15, 0.25, 0.15]
    )

    # Membership tier: Based on spending history
    membership = np.random.choice(
        ['Bronze', 'Silver', 'Gold', 'Platinum'],
        n_customers,
        p=[0.40, 0.30, 0.20, 0.10]
    )

    # --- Generate financial data (with realistic correlations) ---
    # Annual income: Log-normal distribution (right-skewed, like real income)
    annual_income = np.clip(
        np.random.lognormal(mean=10.8, sigma=0.5, size=n_customers),
        20000, 200000
    ).astype(int)

    # Total spending: Correlated with income (higher income = higher spending)
    # Add noise to make it realistic (not perfectly correlated)
    spending_ratio = np.random.uniform(0.02, 0.15, n_customers)
    total_spending = (annual_income * spending_ratio).astype(int)

    # Purchase frequency: Number of orders in the past year
    # Correlated with membership tier
    base_frequency = {'Bronze': 3, 'Silver': 7, 'Gold': 12, 'Platinum': 20}
    purchase_frequency = np.array([
        max(1, int(np.random.normal(base_frequency[m], 3)))
        for m in membership
    ])

    # Average order value: Total spending / frequency
    avg_order_value = np.round(total_spending / purchase_frequency, 2)

    # --- Generate satisfaction and behavior data ---
    # Satisfaction score: 1-10, correlated with membership and spending
    membership_bonus = {'Bronze': 0, 'Silver': 1, 'Gold': 2, 'Platinum': 3}
    satisfaction = np.clip(
        np.array([
            np.random.normal(6 + membership_bonus[m], 1.5)
            for m in membership
        ]),
        1, 10
    ).round(1)

    # Preferred category
    category = np.random.choice(
        ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books', 'Food'],
        n_customers,
        p=[0.20, 0.25, 0.15, 0.15, 0.10, 0.15]
    )

    # Preferred shopping channel
    channel = np.random.choice(
        ['Website', 'Mobile App', 'In-Store'],
        n_customers,
        p=[0.45, 0.35, 0.20]
    )

    # Days since last purchase (recency)
    recency_days = np.clip(
        np.random.exponential(30, n_customers), 1, 365
    ).astype(int)

    # --- Assemble the DataFrame ---
    df = pd.DataFrame({
        'customer_id': customer_id,
        'age': age,
        'gender': gender,
        'region': region,
        'membership': membership,
        'annual_income': annual_income,
        'total_spending': total_spending,
        'purchase_frequency': purchase_frequency,
        'avg_order_value': avg_order_value,
        'satisfaction_score': satisfaction,
        'preferred_category': category,
        'shopping_channel': channel,
        'days_since_purchase': recency_days
    })

    # Set categorical order for membership tiers
    df['membership'] = pd.Categorical(
        df['membership'],
        categories=['Bronze', 'Silver', 'Gold', 'Platinum'],
        ordered=True
    )

    # Create age groups for easier analysis
    df['age_group'] = pd.cut(
        df['age'],
        bins=[17, 25, 35, 45, 55, 75],
        labels=['18-25', '26-35', '36-45', '46-55', '56+']
    )

    # Create spending tier
    df['spending_tier'] = pd.cut(
        df['total_spending'],
        bins=[0, 2000, 5000, 10000, 50000],
        labels=['Low', 'Medium', 'High', 'Premium']
    )

    # Print dataset overview
    print(f"Dataset created with {len(df)} customers")
    print(f"Columns: {list(df.columns)}")
    print()
    print("First 5 rows:")
    print(df.head().to_string())
    print()
    print("Dataset Statistics:")
    print(df.describe().round(2).to_string())
    print()

    return df


def customer_segmentation_analysis(df):
    """
    Analyze customer segments based on spending behavior.

    BUSINESS INSIGHT: Understanding spending segments helps marketing
    allocate budgets effectively - focus on high-value customers for
    retention and medium-value customers for growth.
    """
    # ============================================================
    # SECTION 2: Customer Segmentation by Spending
    # ============================================================

    print("=" * 70)
    print("SECTION 2: Customer Segmentation by Spending")
    print("=" * 70)
    print()

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Customer Segmentation Analysis',
                 fontsize=18, fontweight='bold', y=1.02)

    # --- Plot 1: Spending distribution by membership tier ---
    # INSIGHT: Higher tiers should show higher spending - validate this
    sns.boxplot(
        data=df,
        x='membership',
        y='total_spending',
        palette='YlOrRd',          # Yellow to Red gradient
        order=['Bronze', 'Silver', 'Gold', 'Platinum'],
        ax=axes[0, 0]
    )
    axes[0, 0].set_title('Spending by Membership Tier', fontweight='bold')
    axes[0, 0].set_xlabel('Membership Tier')
    axes[0, 0].set_ylabel('Total Spending ($)')

    # --- Plot 2: Customer count by spending tier and membership ---
    # INSIGHT: Shows distribution of spending levels within each tier
    ct = pd.crosstab(df['spending_tier'], df['membership'])
    ct.plot(kind='bar', stacked=True, ax=axes[0, 1],
            colormap='RdYlGn', edgecolor='white')
    axes[0, 1].set_title('Spending Tier Distribution by Membership',
                         fontweight='bold')
    axes[0, 1].set_xlabel('Spending Tier')
    axes[0, 1].set_ylabel('Number of Customers')
    axes[0, 1].legend(title='Membership', fontsize=8)
    axes[0, 1].tick_params(axis='x', rotation=0)

    # --- Plot 3: Income vs Spending scatter with membership coloring ---
    # INSIGHT: Shows correlation between income and spending
    sns.scatterplot(
        data=df,
        x='annual_income',
        y='total_spending',
        hue='membership',
        size='purchase_frequency',  # Point size = purchase frequency
        sizes=(20, 200),            # Min and max point sizes
        alpha=0.6,
        palette='viridis',
        ax=axes[1, 0]
    )
    axes[1, 0].set_title('Income vs Spending (sized by frequency)',
                         fontweight='bold')
    axes[1, 0].set_xlabel('Annual Income ($)')
    axes[1, 0].set_ylabel('Total Spending ($)')
    axes[1, 0].legend(fontsize=7, loc='upper left')

    # --- Plot 4: Average order value by membership (violin) ---
    # INSIGHT: Shows the distribution shape, not just averages
    sns.violinplot(
        data=df,
        x='membership',
        y='avg_order_value',
        palette='coolwarm',
        inner='box',
        order=['Bronze', 'Silver', 'Gold', 'Platinum'],
        ax=axes[1, 1]
    )
    axes[1, 1].set_title('Avg Order Value Distribution by Tier',
                         fontweight='bold')
    axes[1, 1].set_xlabel('Membership Tier')
    axes[1, 1].set_ylabel('Average Order Value ($)')

    plt.tight_layout()
    plt.show()

    # Print business insights
    print("BUSINESS INSIGHTS - Customer Segmentation:")
    for tier in ['Bronze', 'Silver', 'Gold', 'Platinum']:
        tier_data = df[df['membership'] == tier]
        print(f"  {tier:10s}: {len(tier_data)} customers, "
              f"avg spending = ${tier_data['total_spending'].mean():,.0f}, "
              f"avg orders = {tier_data['purchase_frequency'].mean():.1f}")
    print()


def age_group_analysis(df):
    """
    Analyze customer behavior by age groups.

    BUSINESS INSIGHT: Age-based analysis reveals generational differences
    in shopping behavior, helping tailor marketing messages and channel
    strategies for each demographic.
    """
    # ============================================================
    # SECTION 3: Age Group Analysis
    # ============================================================

    print("=" * 70)
    print("SECTION 3: Age Group Analysis")
    print("=" * 70)
    print()

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Age Group Analysis Dashboard',
                 fontsize=18, fontweight='bold', y=1.02)

    # --- Plot 1: Age distribution with KDE ---
    sns.histplot(
        data=df,
        x='age',
        bins=30,
        kde=True,
        color='steelblue',
        edgecolor='white',
        alpha=0.7,
        ax=axes[0, 0]
    )
    axes[0, 0].set_title('Customer Age Distribution', fontweight='bold')
    axes[0, 0].set_xlabel('Age')
    axes[0, 0].set_ylabel('Count')
    axes[0, 0].axvline(df['age'].mean(), color='red', linestyle='--',
                       label=f'Mean: {df["age"].mean():.0f}')
    axes[0, 0].legend()

    # --- Plot 2: Spending by age group (bar plot) ---
    # INSIGHT: Which age groups are the biggest spenders?
    age_spending = df.groupby('age_group', observed=True)['total_spending'].mean()
    sns.barplot(
        data=df,
        x='age_group',
        y='total_spending',
        palette='viridis',
        errorbar='ci',
        ax=axes[0, 1]
    )
    axes[0, 1].set_title('Avg Spending by Age Group', fontweight='bold')
    axes[0, 1].set_xlabel('Age Group')
    axes[0, 1].set_ylabel('Average Total Spending ($)')

    # --- Plot 3: Shopping channel preference by age group ---
    # INSIGHT: Younger customers prefer mobile, older prefer in-store
    ct = pd.crosstab(df['age_group'], df['shopping_channel'], normalize='index')
    ct.plot(kind='bar', stacked=True, ax=axes[1, 0],
            colormap='Set2', edgecolor='white')
    axes[1, 0].set_title('Shopping Channel Preference by Age',
                         fontweight='bold')
    axes[1, 0].set_xlabel('Age Group')
    axes[1, 0].set_ylabel('Proportion')
    axes[1, 0].legend(title='Channel', fontsize=8)
    axes[1, 0].tick_params(axis='x', rotation=0)

    # --- Plot 4: Satisfaction by age group (box plot) ---
    # INSIGHT: Are certain age groups more satisfied?
    sns.boxplot(
        data=df,
        x='age_group',
        y='satisfaction_score',
        palette='RdYlGn',
        ax=axes[1, 1]
    )
    axes[1, 1].set_title('Satisfaction Score by Age Group', fontweight='bold')
    axes[1, 1].set_xlabel('Age Group')
    axes[1, 1].set_ylabel('Satisfaction Score (1-10)')
    axes[1, 1].axhline(y=df['satisfaction_score'].mean(), color='red',
                       linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()

    # Print age group insights
    print("BUSINESS INSIGHTS - Age Groups:")
    for group in df['age_group'].cat.categories:
        group_data = df[df['age_group'] == group]
        top_channel = group_data['shopping_channel'].mode().values[0]
        print(f"  {str(group):6s}: {len(group_data)} customers, "
              f"avg spend = ${group_data['total_spending'].mean():,.0f}, "
              f"preferred channel = {top_channel}")
    print()


def satisfaction_analysis(df):
    """
    Deep dive into customer satisfaction scores.

    BUSINESS INSIGHT: Satisfaction analysis helps identify at-risk
    customers (low scores) and understand what drives loyalty.
    """
    # ============================================================
    # SECTION 4: Satisfaction Score Analysis
    # ============================================================

    print("=" * 70)
    print("SECTION 4: Satisfaction Score Analysis")
    print("=" * 70)
    print()

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Customer Satisfaction Deep Dive',
                 fontsize=18, fontweight='bold', y=1.02)

    # --- Plot 1: Overall satisfaction distribution ---
    sns.histplot(
        data=df,
        x='satisfaction_score',
        bins=20,
        kde=True,
        color='coral',
        edgecolor='white',
        ax=axes[0, 0]
    )
    axes[0, 0].set_title('Overall Satisfaction Distribution', fontweight='bold')
    axes[0, 0].set_xlabel('Satisfaction Score')
    axes[0, 0].set_ylabel('Count')
    # Mark the mean
    mean_sat = df['satisfaction_score'].mean()
    axes[0, 0].axvline(mean_sat, color='red', linestyle='--',
                       label=f'Mean: {mean_sat:.1f}')
    axes[0, 0].legend()

    # --- Plot 2: Satisfaction by membership tier ---
    # INSIGHT: Higher tiers should be more satisfied (validation)
    sns.violinplot(
        data=df,
        x='membership',
        y='satisfaction_score',
        palette='RdYlGn',
        inner='box',
        order=['Bronze', 'Silver', 'Gold', 'Platinum'],
        ax=axes[0, 1]
    )
    axes[0, 1].set_title('Satisfaction by Membership Tier', fontweight='bold')
    axes[0, 1].set_xlabel('Membership Tier')
    axes[0, 1].set_ylabel('Satisfaction Score')

    # --- Plot 3: Satisfaction vs spending (scatter) ---
    # INSIGHT: Is there a relationship between spending and satisfaction?
    sns.scatterplot(
        data=df,
        x='total_spending',
        y='satisfaction_score',
        hue='membership',
        alpha=0.5,
        palette='viridis',
        ax=axes[1, 0]
    )
    axes[1, 0].set_title('Satisfaction vs Total Spending', fontweight='bold')
    axes[1, 0].set_xlabel('Total Spending ($)')
    axes[1, 0].set_ylabel('Satisfaction Score')
    axes[1, 0].legend(fontsize=8)

    # --- Plot 4: Satisfaction by category (horizontal bar) ---
    # INSIGHT: Which product categories have happiest customers?
    cat_satisfaction = (df.groupby('preferred_category')['satisfaction_score']
                        .mean().sort_values())
    sns.barplot(
        y=cat_satisfaction.index,
        x=cat_satisfaction.values,
        palette='RdYlGn',
        orient='h',
        ax=axes[1, 1]
    )
    axes[1, 1].set_title('Avg Satisfaction by Product Category',
                         fontweight='bold')
    axes[1, 1].set_xlabel('Average Satisfaction Score')
    axes[1, 1].set_ylabel('Product Category')

    plt.tight_layout()
    plt.show()

    # Identify at-risk customers
    at_risk = df[df['satisfaction_score'] <= 4]
    print(f"AT-RISK CUSTOMERS (Satisfaction ≤ 4): {len(at_risk)} "
          f"({len(at_risk)/len(df)*100:.1f}% of total)")
    print(f"  Average spending of at-risk: ${at_risk['total_spending'].mean():,.0f}")
    print(f"  Average spending of satisfied: "
          f"${df[df['satisfaction_score'] > 4]['total_spending'].mean():,.0f}")
    print()


def purchase_pattern_analysis(df):
    """
    Analyze purchase patterns across categories, channels, and time.

    BUSINESS INSIGHT: Purchase patterns reveal which categories drive
    revenue, which channels are most effective, and where to focus
    inventory and marketing efforts.
    """
    # ============================================================
    # SECTION 5: Purchase Pattern Analysis
    # ============================================================

    print("=" * 70)
    print("SECTION 5: Purchase Pattern Analysis")
    print("=" * 70)
    print()

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Purchase Pattern Analysis',
                 fontsize=18, fontweight='bold', y=1.02)

    # --- Plot 1: Category popularity (count plot) ---
    order = df['preferred_category'].value_counts().index
    sns.countplot(
        data=df,
        y='preferred_category',
        order=order,
        palette='viridis',
        ax=axes[0, 0]
    )
    axes[0, 0].set_title('Customer Count by Preferred Category',
                         fontweight='bold')
    axes[0, 0].set_xlabel('Number of Customers')
    axes[0, 0].set_ylabel('Product Category')
    # Add count labels
    for container in axes[0, 0].containers:
        axes[0, 0].bar_label(container, padding=3, fontsize=9)

    # --- Plot 2: Spending by category and gender ---
    # INSIGHT: Spending differences between demographics per category
    sns.barplot(
        data=df,
        x='preferred_category',
        y='total_spending',
        hue='gender',
        palette='Set2',
        errorbar='ci',
        ax=axes[0, 1]
    )
    axes[0, 1].set_title('Avg Spending by Category & Gender',
                         fontweight='bold')
    axes[0, 1].set_xlabel('Product Category')
    axes[0, 1].set_ylabel('Average Total Spending ($)')
    axes[0, 1].tick_params(axis='x', rotation=45)
    axes[0, 1].legend(title='Gender', fontsize=8)

    # --- Plot 3: Purchase frequency by channel (violin) ---
    sns.violinplot(
        data=df,
        x='shopping_channel',
        y='purchase_frequency',
        palette='pastel',
        inner='box',
        ax=axes[1, 0]
    )
    axes[1, 0].set_title('Purchase Frequency by Channel', fontweight='bold')
    axes[1, 0].set_xlabel('Shopping Channel')
    axes[1, 0].set_ylabel('Purchase Frequency (orders/year)')

    # --- Plot 4: Recency analysis (days since last purchase) ---
    # INSIGHT: Identify potentially churning customers
    sns.histplot(
        data=df,
        x='days_since_purchase',
        hue='membership',
        bins=30,
        multiple='stack',
        palette='YlOrRd',
        edgecolor='white',
        ax=axes[1, 1]
    )
    axes[1, 1].set_title('Days Since Last Purchase by Tier', fontweight='bold')
    axes[1, 1].set_xlabel('Days Since Last Purchase')
    axes[1, 1].set_ylabel('Count')
    # Mark 90-day threshold for churn risk
    axes[1, 1].axvline(x=90, color='red', linestyle='--', alpha=0.7,
                       label='90-day churn threshold')
    axes[1, 1].legend(fontsize=8)

    plt.tight_layout()
    plt.show()

    # Print churn risk analysis
    churn_risk = df[df['days_since_purchase'] > 90]
    print(f"CHURN RISK (>90 days since purchase): {len(churn_risk)} customers "
          f"({len(churn_risk)/len(df)*100:.1f}%)")
    print(f"  Revenue at risk: ${churn_risk['total_spending'].sum():,.0f}")
    print()


def correlation_heatmap(df):
    """
    Create a correlation heatmap to identify relationships between variables.

    BUSINESS INSIGHT: Correlation analysis reveals which factors are
    most strongly associated with key metrics like spending and satisfaction.
    """
    # ============================================================
    # SECTION 6: Correlation Analysis & Heatmap
    # ============================================================

    print("=" * 70)
    print("SECTION 6: Correlation Analysis & Heatmap")
    print("=" * 70)
    print()

    # Select only numeric columns for correlation
    numeric_cols = ['age', 'annual_income', 'total_spending',
                    'purchase_frequency', 'avg_order_value',
                    'satisfaction_score', 'days_since_purchase']
    corr_matrix = df[numeric_cols].corr()

    # Create a large, detailed heatmap
    fig, ax = plt.subplots(figsize=(12, 9))
    sns.heatmap(
        corr_matrix,
        annot=True,                 # Show correlation values
        fmt='.2f',                  # Format to 2 decimal places
        cmap='RdBu_r',             # Red-Blue diverging colormap
        center=0,                   # Center the colormap at 0
        square=True,                # Square cells
        linewidths=1,               # Line width between cells
        linecolor='white',          # White grid lines
        cbar_kws={'shrink': 0.8},   # Slightly smaller color bar
        vmin=-1,                    # Min value for colormap
        vmax=1,                     # Max value for colormap
        ax=ax
    )
    ax.set_title('Customer Metrics Correlation Heatmap',
                 fontsize=16, fontweight='bold', pad=20)
    # Rotate labels for better readability
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')
    ax.set_yticklabels(ax.get_yticklabels(), rotation=0)

    plt.tight_layout()
    plt.show()

    # Print key correlations
    print("KEY CORRELATIONS:")
    for i, col1 in enumerate(numeric_cols):
        for j, col2 in enumerate(numeric_cols):
            if i < j:  # Upper triangle only
                corr_val = corr_matrix.loc[col1, col2]
                if abs(corr_val) > 0.3:  # Only notable correlations
                    strength = "Strong" if abs(corr_val) > 0.6 else "Moderate"
                    direction = "positive" if corr_val > 0 else "negative"
                    print(f"  {col1} ↔ {col2}: {corr_val:.2f} "
                          f"({strength} {direction})")
    print()


def pairplot_analysis(df):
    """
    Create a pairplot for multi-variable exploration.

    BUSINESS INSIGHT: Pairplots reveal hidden patterns and clusters
    across multiple variables simultaneously - essential for discovering
    customer segments that aren't obvious from single-variable analysis.
    """
    # ============================================================
    # SECTION 7: Pairplot - Multi-Variable Exploration
    # ============================================================

    print("=" * 70)
    print("SECTION 7: Pairplot - Multi-Variable Exploration")
    print("=" * 70)
    print()
    print("Creating pairplot of key customer metrics...")
    print("(This may take a moment with 500 customers)")
    print()

    # Select key variables for pairplot
    # (too many variables makes pairplot unreadable)
    pairplot_vars = ['age', 'annual_income', 'total_spending',
                     'satisfaction_score']

    g = sns.pairplot(
        df,
        vars=pairplot_vars,         # Variables to plot
        hue='membership',           # Color by membership tier
        palette='viridis',
        diag_kind='kde',            # KDE on diagonal (instead of histogram)
        plot_kws={'alpha': 0.5, 's': 30},  # Scatter point settings
        diag_kws={'fill': True, 'alpha': 0.5},
        height=2.5,
        aspect=1.0
    )
    g.figure.suptitle('Customer Metrics Pairplot by Membership Tier',
                      y=1.02, fontsize=16, fontweight='bold')

    plt.tight_layout()
    plt.show()

    print("PAIRPLOT INSIGHTS:")
    print("  - Look for clusters of dots (indicates natural segments)")
    print("  - Look for linear patterns (indicates correlations)")
    print("  - KDE plots on diagonal show distribution per membership tier")
    print("  - If clusters overlap, variables may not distinguish tiers well")
    print()


def executive_summary(df):
    """
    Print an executive summary of all findings.
    """
    # ============================================================
    # SECTION 8: Executive Summary
    # ============================================================

    print("=" * 70)
    print("SECTION 8: Executive Summary & Recommendations")
    print("=" * 70)
    print()
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║              CUSTOMER ANALYSIS - EXECUTIVE SUMMARY          ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()

    # Total metrics
    print(f"  Total Customers Analyzed: {len(df)}")
    print(f"  Total Revenue:            ${df['total_spending'].sum():,.0f}")
    print(f"  Average Satisfaction:      {df['satisfaction_score'].mean():.1f}/10")
    print()

    # Top segment
    top_tier = df.groupby('membership', observed=True)['total_spending'].sum()
    print(f"  Highest Revenue Tier: {top_tier.idxmax()} "
          f"(${top_tier.max():,.0f})")

    # Most popular category
    top_cat = df['preferred_category'].mode().values[0]
    print(f"  Most Popular Category: {top_cat}")

    # Most used channel
    top_channel = df['shopping_channel'].mode().values[0]
    print(f"  Most Used Channel: {top_channel}")

    print()
    print("  RECOMMENDATIONS:")
    print("  1. Focus retention efforts on Platinum & Gold members")
    print("  2. Develop mobile-first strategies for younger demographics")
    print("  3. Investigate low satisfaction scores in specific categories")
    print("  4. Target customers >90 days inactive with re-engagement campaigns")
    print("  5. Use spending patterns to personalize product recommendations")
    print()


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == '__main__':
    # Set a professional style for all plots
    sns.set_theme(style='whitegrid', font_scale=1.0,
                  rc={'figure.dpi': 100})

    print("╔══════════════════════════════════════════════════════════════╗")
    print("║   ShopSmart Customer Analysis - Business Analytics Project  ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    print("This project analyzes customer data to derive actionable")
    print("business insights for marketing, retention, and growth.")
    print()

    # Step 1: Create dataset
    customer_df = create_customer_dataset(n_customers=500)

    # Step 2: Run all analyses
    customer_segmentation_analysis(customer_df)
    age_group_analysis(customer_df)
    satisfaction_analysis(customer_df)
    purchase_pattern_analysis(customer_df)
    correlation_heatmap(customer_df)
    pairplot_analysis(customer_df)

    # Step 3: Print executive summary
    executive_summary(customer_df)

    print("=" * 70)
    print("PROJECT COMPLETE!")
    print("=" * 70)
    print("This analysis can be extended with:")
    print("  - Customer lifetime value (CLV) prediction")
    print("  - Churn prediction using machine learning")
    print("  - A/B testing analysis for marketing campaigns")
    print("  - RFM (Recency, Frequency, Monetary) segmentation")
