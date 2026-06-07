"""
Sales Analysis Dashboard Project - Business Intelligence with Seaborn
=====================================================================

This project creates a comprehensive sales analysis dashboard using Seaborn
and Matplotlib. It demonstrates how to build a portfolio-quality business
intelligence analysis from synthetic sales data.

Business Scenario:
    You are a data analyst at "TechMart", a multi-regional electronics
    retailer. The VP of Sales wants a quarterly review dashboard showing
    performance across regions, products, and time periods.

Analysis Objectives:
    1. Monthly Revenue Trends (line plots)
    2. Top Products by Revenue (bar plots)
    3. Regional Performance Comparison (heatmap)
    4. Seasonal Patterns (grouped line plots)
    5. Revenue Distribution Analysis (boxplot/violin)
    6. Dashboard-Style Multi-Panel Layout

Datasets:
    - Synthetic monthly sales data with regions, products, and revenue

Plot Types Used:
    - Lineplot, Barplot, Heatmap, Boxplot, Violinplot, Subplots dashboard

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


def create_sales_dataset():
    """
    Create a realistic synthetic sales dataset spanning 2 years.

    The dataset simulates monthly sales data for a multi-regional
    electronics retailer with:
        - 5 regions (North, South, East, West, Central)
        - 6 product categories
        - 24 months of data (2023-2024)
        - Realistic seasonal patterns (holiday spikes, summer dips)
        - Region-specific performance differences

    Returns:
        pd.DataFrame: Synthetic sales dataset
    """
    # ============================================================
    # SECTION 1: Data Generation
    # ============================================================

    print("=" * 70)
    print("SECTION 1: Creating Synthetic Sales Dataset")
    print("=" * 70)
    print()

    np.random.seed(42)

    # Define dimensions
    regions = ['North', 'South', 'East', 'West', 'Central']
    products = ['Laptops', 'Smartphones', 'Tablets', 'Accessories',
                'Gaming', 'Smart Home']

    # Date range: 24 months
    dates = pd.date_range(start='2023-01-01', end='2024-12-31', freq='MS')

    # Base monthly revenue per product (in thousands)
    base_revenue = {
        'Laptops': 85, 'Smartphones': 120, 'Tablets': 45,
        'Accessories': 30, 'Gaming': 65, 'Smart Home': 40
    }

    # Regional strength multipliers (some regions sell more)
    region_multiplier = {
        'North': 1.0, 'South': 1.15, 'East': 0.9,
        'West': 1.2, 'Central': 0.85
    }

    # Seasonal multipliers (by month number, 1=Jan, 12=Dec)
    # Higher in Nov/Dec (holidays), lower in Jan-Feb (post-holiday slump)
    seasonal = {
        1: 0.75, 2: 0.70, 3: 0.85, 4: 0.90, 5: 0.95, 6: 1.00,
        7: 0.95, 8: 1.05, 9: 1.10, 10: 1.05, 11: 1.30, 12: 1.45
    }

    # Build the dataset
    records = []
    for date in dates:
        for region in regions:
            for product in products:
                # Calculate revenue with realistic variations
                base = base_revenue[product] * 1000  # Convert to dollars
                reg_mult = region_multiplier[region]
                seas_mult = seasonal[date.month]

                # Add year-over-year growth (2024 is ~8% higher than 2023)
                yoy_growth = 1.08 if date.year == 2024 else 1.0

                # Add random noise (±15%)
                noise = np.random.uniform(0.85, 1.15)

                revenue = base * reg_mult * seas_mult * yoy_growth * noise

                # Units sold (revenue / avg price per unit)
                avg_prices = {
                    'Laptops': 950, 'Smartphones': 650, 'Tablets': 400,
                    'Accessories': 45, 'Gaming': 350, 'Smart Home': 120
                }
                units = int(revenue / avg_prices[product])

                # Cost (60-75% of revenue depending on product)
                cost_ratio = {
                    'Laptops': 0.72, 'Smartphones': 0.65, 'Tablets': 0.68,
                    'Accessories': 0.60, 'Gaming': 0.70, 'Smart Home': 0.63
                }
                cost = revenue * cost_ratio[product]
                profit = revenue - cost

                records.append({
                    'date': date,
                    'year': date.year,
                    'month': date.month,
                    'month_name': date.strftime('%b'),
                    'quarter': f'Q{(date.month - 1) // 3 + 1}',
                    'region': region,
                    'product': product,
                    'revenue': round(revenue, 2),
                    'units_sold': units,
                    'cost': round(cost, 2),
                    'profit': round(profit, 2),
                    'profit_margin': round((profit / revenue) * 100, 1)
                })

    df = pd.DataFrame(records)

    # Set month order for proper sorting
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    df['month_name'] = pd.Categorical(df['month_name'],
                                       categories=month_order, ordered=True)

    # Print dataset overview
    print(f"Dataset shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"Date range: {df['date'].min().strftime('%Y-%m')} to "
          f"{df['date'].max().strftime('%Y-%m')}")
    print(f"Regions: {', '.join(regions)}")
    print(f"Products: {', '.join(products)}")
    print(f"Total Revenue: ${df['revenue'].sum():,.0f}")
    print(f"Total Profit:  ${df['profit'].sum():,.0f}")
    print()
    print("Sample data:")
    print(df.head(10).to_string())
    print()

    return df


def monthly_revenue_trends(df):
    """
    Analyze monthly revenue trends using line plots.

    BUSINESS INSIGHT: Trend analysis reveals growth patterns, seasonal
    effects, and year-over-year performance changes.
    """
    # ============================================================
    # SECTION 2: Monthly Revenue Trends
    # ============================================================

    print("=" * 70)
    print("SECTION 2: Monthly Revenue Trends")
    print("=" * 70)
    print()

    # Aggregate monthly revenue
    monthly = df.groupby(['date', 'year']).agg(
        total_revenue=('revenue', 'sum'),
        total_profit=('profit', 'sum'),
        total_units=('units_sold', 'sum')
    ).reset_index()

    fig, axes = plt.subplots(2, 1, figsize=(14, 10))
    fig.suptitle('Monthly Revenue & Profit Trends (2023-2024)',
                 fontsize=16, fontweight='bold')

    # --- Plot 1: Total monthly revenue ---
    sns.lineplot(
        data=monthly,
        x='date',
        y='total_revenue',
        marker='o',                 # Circle markers at each data point
        color='steelblue',
        linewidth=2.5,
        markersize=6,
        ax=axes[0]
    )
    # Add a trend line using rolling average
    monthly_sorted = monthly.sort_values('date')
    rolling_avg = monthly_sorted['total_revenue'].rolling(3, center=True).mean()
    axes[0].plot(monthly_sorted['date'], rolling_avg,
                 color='red', linewidth=1.5, linestyle='--',
                 label='3-Month Rolling Avg')
    axes[0].set_title('Total Monthly Revenue', fontweight='bold')
    axes[0].set_xlabel('')
    axes[0].set_ylabel('Revenue ($)')
    axes[0].legend()
    # Format y-axis as millions
    axes[0].yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

    # --- Plot 2: Revenue by region over time ---
    monthly_region = df.groupby(['date', 'region'])['revenue'].sum().reset_index()
    sns.lineplot(
        data=monthly_region,
        x='date',
        y='revenue',
        hue='region',               # One line per region
        style='region',             # Different line styles
        markers=True,               # Add markers
        linewidth=2,
        palette='bright',
        ax=axes[1]
    )
    axes[1].set_title('Monthly Revenue by Region', fontweight='bold')
    axes[1].set_xlabel('Date')
    axes[1].set_ylabel('Revenue ($)')
    axes[1].legend(title='Region', bbox_to_anchor=(1.02, 1), loc='upper left')
    axes[1].yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

    plt.tight_layout()
    plt.show()

    # Print trend insights
    rev_2023 = df[df['year'] == 2023]['revenue'].sum()
    rev_2024 = df[df['year'] == 2024]['revenue'].sum()
    growth = (rev_2024 - rev_2023) / rev_2023 * 100
    print(f"TREND INSIGHTS:")
    print(f"  2023 Total Revenue: ${rev_2023:,.0f}")
    print(f"  2024 Total Revenue: ${rev_2024:,.0f}")
    print(f"  Year-over-Year Growth: {growth:.1f}%")
    print()


def top_products_analysis(df):
    """
    Analyze top products by revenue using bar plots.

    BUSINESS INSIGHT: Product analysis identifies your revenue drivers
    and helps allocate resources to the most profitable categories.
    """
    # ============================================================
    # SECTION 3: Top Products Analysis
    # ============================================================

    print("=" * 70)
    print("SECTION 3: Top Products by Revenue")
    print("=" * 70)
    print()

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('Product Performance Analysis',
                 fontsize=16, fontweight='bold')

    # --- Plot 1: Total revenue by product ---
    product_revenue = (df.groupby('product')['revenue']
                       .sum().sort_values(ascending=True))
    colors = sns.color_palette('viridis', n_colors=len(product_revenue))
    sns.barplot(
        y=product_revenue.index,
        x=product_revenue.values,
        palette=colors,
        orient='h',
        ax=axes[0]
    )
    axes[0].set_title('Total Revenue by Product (2023-2024)',
                      fontweight='bold')
    axes[0].set_xlabel('Total Revenue ($)')
    axes[0].set_ylabel('Product Category')
    # Add value labels
    for i, (val, name) in enumerate(zip(product_revenue.values,
                                         product_revenue.index)):
        axes[0].text(val + 50000, i, f'${val/1e6:.1f}M',
                     va='center', fontsize=9)

    # --- Plot 2: Revenue by product and year (grouped bar) ---
    product_year = (df.groupby(['product', 'year'])['revenue']
                    .sum().reset_index())
    sns.barplot(
        data=product_year,
        x='product',
        y='revenue',
        hue='year',
        palette=['#3498db', '#e74c3c'],
        edgecolor='white',
        ax=axes[1]
    )
    axes[1].set_title('Revenue by Product & Year',
                      fontweight='bold')
    axes[1].set_xlabel('Product Category')
    axes[1].set_ylabel('Revenue ($)')
    axes[1].tick_params(axis='x', rotation=45)
    axes[1].legend(title='Year')
    axes[1].yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

    plt.tight_layout()
    plt.show()

    # Print product insights
    print("PRODUCT INSIGHTS:")
    product_stats = df.groupby('product').agg(
        revenue=('revenue', 'sum'),
        profit=('profit', 'sum'),
        margin=('profit_margin', 'mean')
    ).sort_values('revenue', ascending=False)
    for product, row in product_stats.iterrows():
        print(f"  {product:15s}: Revenue=${row['revenue']/1e6:.1f}M, "
              f"Profit=${row['profit']/1e6:.1f}M, "
              f"Margin={row['margin']:.1f}%")
    print()


def regional_heatmap(df):
    """
    Create a heatmap comparing regional performance.

    BUSINESS INSIGHT: Heatmaps make it easy to spot patterns across
    two dimensions simultaneously - which regions are strong in which
    products, and which months perform best where.
    """
    # ============================================================
    # SECTION 4: Regional Performance Heatmap
    # ============================================================

    print("=" * 70)
    print("SECTION 4: Regional Performance Heatmap")
    print("=" * 70)
    print()

    fig, axes = plt.subplots(1, 2, figsize=(18, 7))
    fig.suptitle('Regional Performance Heatmaps',
                 fontsize=16, fontweight='bold')

    # --- Heatmap 1: Revenue by Region × Product ---
    pivot_rp = df.pivot_table(
        values='revenue',
        index='region',
        columns='product',
        aggfunc='sum'
    )
    # Convert to millions for readability
    pivot_rp_m = pivot_rp / 1e6

    sns.heatmap(
        pivot_rp_m,
        annot=True,                 # Show values in cells
        fmt='.1f',                  # Format as 1 decimal float
        cmap='YlOrRd',             # Yellow-Orange-Red colormap
        linewidths=1,
        linecolor='white',
        cbar_kws={'label': 'Revenue ($M)'},
        ax=axes[0]
    )
    axes[0].set_title('Revenue ($M): Region × Product', fontweight='bold')
    axes[0].set_xlabel('Product')
    axes[0].set_ylabel('Region')
    axes[0].set_xticklabels(axes[0].get_xticklabels(), rotation=45, ha='right')

    # --- Heatmap 2: Revenue by Region × Quarter ---
    pivot_rq = df.pivot_table(
        values='revenue',
        index='region',
        columns='quarter',
        aggfunc='sum'
    )
    pivot_rq_m = pivot_rq / 1e6

    sns.heatmap(
        pivot_rq_m,
        annot=True,
        fmt='.1f',
        cmap='Blues',               # Blue colormap
        linewidths=1,
        linecolor='white',
        cbar_kws={'label': 'Revenue ($M)'},
        ax=axes[1]
    )
    axes[1].set_title('Revenue ($M): Region × Quarter', fontweight='bold')
    axes[1].set_xlabel('Quarter')
    axes[1].set_ylabel('Region')

    plt.tight_layout()
    plt.show()

    # Print regional insights
    print("REGIONAL INSIGHTS:")
    region_stats = df.groupby('region').agg(
        revenue=('revenue', 'sum'),
        profit=('profit', 'sum')
    ).sort_values('revenue', ascending=False)
    for region, row in region_stats.iterrows():
        share = row['revenue'] / df['revenue'].sum() * 100
        print(f"  {region:8s}: Revenue=${row['revenue']/1e6:.1f}M "
              f"({share:.1f}% share), "
              f"Profit=${row['profit']/1e6:.1f}M")
    print()


def seasonal_patterns(df):
    """
    Analyze seasonal patterns in sales data.

    BUSINESS INSIGHT: Understanding seasonality is critical for
    inventory planning, staffing, and marketing budget allocation.
    """
    # ============================================================
    # SECTION 5: Seasonal Patterns
    # ============================================================

    print("=" * 70)
    print("SECTION 5: Seasonal Patterns")
    print("=" * 70)
    print()

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('Seasonal Sales Patterns',
                 fontsize=16, fontweight='bold')

    # --- Plot 1: Monthly revenue pattern (averaged across years) ---
    monthly_avg = df.groupby('month_name')['revenue'].mean().reset_index()
    sns.barplot(
        data=monthly_avg,
        x='month_name',
        y='revenue',
        palette='coolwarm',
        edgecolor='white',
        ax=axes[0]
    )
    axes[0].set_title('Average Monthly Revenue Pattern', fontweight='bold')
    axes[0].set_xlabel('Month')
    axes[0].set_ylabel('Average Revenue ($)')
    axes[0].tick_params(axis='x', rotation=45)
    # Add overall mean line
    mean_rev = monthly_avg['revenue'].mean()
    axes[0].axhline(y=mean_rev, color='red', linestyle='--', alpha=0.7,
                    label=f'Mean: ${mean_rev:,.0f}')
    axes[0].legend()

    # --- Plot 2: Year-over-year monthly comparison ---
    monthly_yoy = (df.groupby(['month_name', 'year'])['revenue']
                   .sum().reset_index())
    sns.lineplot(
        data=monthly_yoy,
        x='month_name',
        y='revenue',
        hue='year',
        marker='o',
        linewidth=2.5,
        markersize=8,
        palette=['#3498db', '#e74c3c'],
        ax=axes[1]
    )
    axes[1].set_title('Year-over-Year Monthly Comparison',
                      fontweight='bold')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Total Revenue ($)')
    axes[1].legend(title='Year')
    axes[1].yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

    plt.tight_layout()
    plt.show()

    # Print seasonal insights
    print("SEASONAL INSIGHTS:")
    best_month = monthly_avg.loc[monthly_avg['revenue'].idxmax()]
    worst_month = monthly_avg.loc[monthly_avg['revenue'].idxmin()]
    print(f"  Best Month:  {best_month['month_name']} "
          f"(avg ${best_month['revenue']:,.0f})")
    print(f"  Worst Month: {worst_month['month_name']} "
          f"(avg ${worst_month['revenue']:,.0f})")
    print(f"  Seasonal Variation: "
          f"{(best_month['revenue']/worst_month['revenue'] - 1)*100:.0f}% "
          f"difference between peak and trough")
    print()


def revenue_distribution(df):
    """
    Analyze the distribution of revenue using box and violin plots.

    BUSINESS INSIGHT: Understanding revenue distribution helps identify
    consistency of sales across regions and products, and spots outliers.
    """
    # ============================================================
    # SECTION 6: Revenue Distribution Analysis
    # ============================================================

    print("=" * 70)
    print("SECTION 6: Revenue Distribution Analysis")
    print("=" * 70)
    print()

    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    fig.suptitle('Revenue Distribution Analysis',
                 fontsize=16, fontweight='bold')

    # --- Plot 1: Box plot of revenue by product ---
    order = (df.groupby('product')['revenue']
             .median().sort_values(ascending=False).index)
    sns.boxplot(
        data=df,
        x='product',
        y='revenue',
        order=order,
        palette='Set2',
        showfliers=True,
        flierprops=dict(marker='D', markersize=3, alpha=0.5),
        ax=axes[0]
    )
    axes[0].set_title('Revenue Distribution by Product', fontweight='bold')
    axes[0].set_xlabel('Product Category')
    axes[0].set_ylabel('Monthly Revenue ($)')
    axes[0].tick_params(axis='x', rotation=45)

    # --- Plot 2: Violin plot of profit margin by region ---
    sns.violinplot(
        data=df,
        x='region',
        y='profit_margin',
        palette='pastel',
        inner='box',
        ax=axes[1]
    )
    axes[1].set_title('Profit Margin Distribution by Region',
                      fontweight='bold')
    axes[1].set_xlabel('Region')
    axes[1].set_ylabel('Profit Margin (%)')
    # Add mean line
    axes[1].axhline(y=df['profit_margin'].mean(), color='red',
                    linestyle='--', alpha=0.5,
                    label=f'Mean: {df["profit_margin"].mean():.1f}%')
    axes[1].legend()

    plt.tight_layout()
    plt.show()


def sales_dashboard(df):
    """
    Create a comprehensive dashboard-style layout combining multiple plots.

    This is the showpiece of the project - a single figure that tells
    the complete sales story at a glance. Dashboard design principles:
        1. Most important metric (revenue trend) gets the largest panel
        2. Supporting details fill remaining panels
        3. Consistent color scheme throughout
        4. Clear titles and labels
    """
    # ============================================================
    # SECTION 7: Sales Dashboard (Multi-Panel Layout)
    # ============================================================

    print("=" * 70)
    print("SECTION 7: Sales Dashboard - All Insights in One View")
    print("=" * 70)
    print()
    print("Creating the comprehensive sales dashboard...")
    print()

    # Create a custom layout using GridSpec for flexible panel sizes
    fig = plt.figure(figsize=(20, 14))
    fig.suptitle('TechMart Sales Dashboard (2023-2024)',
                 fontsize=20, fontweight='bold', y=0.98)

    # Define a 3x3 grid layout
    # Top row: Revenue trend (spans 2 cols) + Top products (1 col)
    # Middle row: Regional heatmap (2 cols) + Seasonal (1 col)
    # Bottom row: Distribution (1 col) + Margin (1 col) + KPI cards (1 col)
    gs = fig.add_gridspec(3, 3, hspace=0.35, wspace=0.3)

    # ── Panel 1: Revenue Trend (top-left, spans 2 cols) ──
    ax1 = fig.add_subplot(gs[0, :2])
    monthly = df.groupby('date')['revenue'].sum().reset_index()
    sns.lineplot(data=monthly, x='date', y='revenue',
                 color='steelblue', linewidth=2.5, marker='o',
                 markersize=4, ax=ax1)
    ax1.fill_between(monthly['date'], monthly['revenue'],
                     alpha=0.15, color='steelblue')
    ax1.set_title('📈 Monthly Revenue Trend', fontweight='bold', fontsize=13)
    ax1.set_xlabel('')
    ax1.set_ylabel('Revenue ($)')
    ax1.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

    # ── Panel 2: Top Products (top-right) ──
    ax2 = fig.add_subplot(gs[0, 2])
    prod_rev = (df.groupby('product')['revenue']
                .sum().sort_values(ascending=True))
    colors = sns.color_palette('viridis', len(prod_rev))
    sns.barplot(y=prod_rev.index, x=prod_rev.values,
                palette=colors, orient='h', ax=ax2)
    ax2.set_title('🏆 Revenue by Product', fontweight='bold', fontsize=13)
    ax2.set_xlabel('Total Revenue ($)')
    ax2.xaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, p: f'${x/1e6:.0f}M'))

    # ── Panel 3: Regional Heatmap (middle-left, spans 2 cols) ──
    ax3 = fig.add_subplot(gs[1, :2])
    pivot = df.pivot_table(values='revenue', index='region',
                           columns='product', aggfunc='sum') / 1e6
    sns.heatmap(pivot, annot=True, fmt='.1f', cmap='YlOrRd',
                linewidths=1, linecolor='white',
                cbar_kws={'label': 'Revenue ($M)', 'shrink': 0.8}, ax=ax3)
    ax3.set_title('🗺️ Regional × Product Revenue ($M)',
                  fontweight='bold', fontsize=13)
    ax3.set_xticklabels(ax3.get_xticklabels(), rotation=45, ha='right')

    # ── Panel 4: Seasonal Pattern (middle-right) ──
    ax4 = fig.add_subplot(gs[1, 2])
    monthly_pattern = df.groupby('month_name')['revenue'].mean()
    colors = ['#e74c3c' if v == monthly_pattern.max()
              else '#3498db' if v == monthly_pattern.min()
              else '#95a5a6' for v in monthly_pattern.values]
    sns.barplot(x=monthly_pattern.index, y=monthly_pattern.values,
                palette=colors, ax=ax4)
    ax4.set_title('📅 Avg Monthly Revenue', fontweight='bold', fontsize=13)
    ax4.set_xlabel('')
    ax4.tick_params(axis='x', rotation=90, labelsize=8)

    # ── Panel 5: Revenue Distribution (bottom-left) ──
    ax5 = fig.add_subplot(gs[2, 0])
    sns.boxplot(data=df, x='region', y='revenue',
                palette='Set2', ax=ax5)
    ax5.set_title('📊 Revenue Distribution', fontweight='bold', fontsize=13)
    ax5.set_xlabel('Region')
    ax5.set_ylabel('Revenue ($)')
    ax5.tick_params(axis='x', rotation=45)

    # ── Panel 6: Profit Margin by Product (bottom-middle) ──
    ax6 = fig.add_subplot(gs[2, 1])
    margin_data = (df.groupby('product')['profit_margin']
                   .mean().sort_values(ascending=True))
    bar_colors = ['#e74c3c' if v < 30 else '#2ecc71' if v > 35
                  else '#f39c12' for v in margin_data.values]
    sns.barplot(y=margin_data.index, x=margin_data.values,
                palette=bar_colors, orient='h', ax=ax6)
    ax6.set_title('💰 Avg Profit Margin (%)', fontweight='bold', fontsize=13)
    ax6.set_xlabel('Margin (%)')
    ax6.axvline(x=30, color='red', linestyle='--', alpha=0.5)

    # ── Panel 7: KPI Summary (bottom-right) ──
    ax7 = fig.add_subplot(gs[2, 2])
    ax7.axis('off')  # Turn off axes for text panel

    # Calculate KPIs
    total_rev = df['revenue'].sum()
    total_profit = df['profit'].sum()
    avg_margin = df['profit_margin'].mean()
    total_units = df['units_sold'].sum()
    best_region = df.groupby('region')['revenue'].sum().idxmax()
    best_product = df.groupby('product')['revenue'].sum().idxmax()

    kpi_text = (
        f"── KEY METRICS ──\n\n"
        f"Total Revenue\n${total_rev/1e6:.1f}M\n\n"
        f"Total Profit\n${total_profit/1e6:.1f}M\n\n"
        f"Avg Margin\n{avg_margin:.1f}%\n\n"
        f"Units Sold\n{total_units:,}\n\n"
        f"Top Region: {best_region}\n"
        f"Top Product: {best_product}"
    )
    ax7.text(0.5, 0.5, kpi_text, transform=ax7.transAxes,
             fontsize=11, verticalalignment='center',
             horizontalalignment='center',
             fontfamily='monospace',
             bbox=dict(boxstyle='round,pad=0.8', facecolor='lightyellow',
                      edgecolor='gray', alpha=0.9))

    plt.tight_layout()
    plt.show()


def print_executive_summary(df):
    """
    Print a final executive summary with key findings.
    """
    # ============================================================
    # SECTION 8: Executive Summary
    # ============================================================

    print("=" * 70)
    print("SECTION 8: Executive Summary & Recommendations")
    print("=" * 70)
    print()
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║           TechMart SALES ANALYSIS - KEY FINDINGS            ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()

    # Overall performance
    total_rev = df['revenue'].sum()
    total_profit = df['profit'].sum()
    print(f"  💰 Total Revenue (2023-2024): ${total_rev/1e6:.1f}M")
    print(f"  📈 Total Profit:              ${total_profit/1e6:.1f}M")
    print(f"  📊 Average Profit Margin:     {df['profit_margin'].mean():.1f}%")
    print()

    # Year-over-year growth
    rev_2023 = df[df['year'] == 2023]['revenue'].sum()
    rev_2024 = df[df['year'] == 2024]['revenue'].sum()
    growth = (rev_2024 - rev_2023) / rev_2023 * 100
    print(f"  📅 2023 Revenue: ${rev_2023/1e6:.1f}M")
    print(f"  📅 2024 Revenue: ${rev_2024/1e6:.1f}M")
    print(f"  🚀 YoY Growth:   {growth:.1f}%")
    print()

    # Top performers
    best_region = df.groupby('region')['revenue'].sum().idxmax()
    best_product = df.groupby('product')['revenue'].sum().idxmax()
    best_margin = df.groupby('product')['profit_margin'].mean().idxmax()
    print(f"  🏆 Top Region:          {best_region}")
    print(f"  🏆 Top Product:         {best_product}")
    print(f"  🏆 Best Margin Product: {best_margin}")
    print()

    print("  STRATEGIC RECOMMENDATIONS:")
    print("  ──────────────────────────")
    print("  1. 📦 Increase inventory for Nov-Dec holiday season")
    print("  2. 🎯 Invest more marketing in South and West regions")
    print("  3. 💡 Investigate Accessories for margin improvement")
    print("  4. 📱 Push Smartphones - highest revenue, good margins")
    print("  5. 📊 Address Feb slump with promotions or flash sales")
    print("  6. 🌍 Develop East & Central regions - growth potential")
    print()


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == '__main__':
    # Set professional style
    sns.set_theme(style='whitegrid', font_scale=1.0,
                  rc={'figure.dpi': 100})

    print("╔══════════════════════════════════════════════════════════════╗")
    print("║   TechMart Sales Analysis Dashboard - BI Project            ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()

    # Step 1: Create dataset
    sales_df = create_sales_dataset()

    # Step 2: Run all analyses
    monthly_revenue_trends(sales_df)
    top_products_analysis(sales_df)
    regional_heatmap(sales_df)
    seasonal_patterns(sales_df)
    revenue_distribution(sales_df)

    # Step 3: Create the comprehensive dashboard
    sales_dashboard(sales_df)

    # Step 4: Print executive summary
    print_executive_summary(sales_df)

    print("=" * 70)
    print("DASHBOARD PROJECT COMPLETE!")
    print("=" * 70)
    print("This project demonstrates:")
    print("  - Synthetic data generation with realistic patterns")
    print("  - Line plots for trend analysis")
    print("  - Bar plots for category comparison")
    print("  - Heatmaps for cross-dimensional analysis")
    print("  - Box/violin plots for distribution analysis")
    print("  - Dashboard-style multi-panel layouts")
    print("  - Business insight generation from data")
