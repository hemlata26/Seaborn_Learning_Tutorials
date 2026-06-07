"""
╔══════════════════════════════════════════════════════════════════════════════╗
║              5 REAL-WORLD ANALYTICS SCENARIOS WITH SEABORN                 ║
║       E-commerce · Healthcare · Finance · Education · Marketing            ║
╚══════════════════════════════════════════════════════════════════════════════╝

Each scenario generates synthetic but realistic data, then creates a
multi-panel analytics dashboard using Seaborn. Run this file to see
all five dashboards sequentially.

Author : Seaborn for Beginners
Python : 3.8+
Seaborn: 0.12+
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# ─── Global Setup ─────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", context="notebook", font_scale=1.0)
RNG = np.random.default_rng(42)


# =============================================================================
# SCENARIO 1: E-COMMERCE — Product Performance Analysis
# =============================================================================
# Business context:
#   An online store wants to analyze product categories, revenue drivers,
#   customer ratings, and seasonal trends.
# =============================================================================

def generate_ecommerce_data(n=500):
    """Generate synthetic e-commerce transaction data."""
    categories = ["Electronics", "Clothing", "Home & Kitchen", "Books", "Sports"]
    regions = ["North", "South", "East", "West"]

    data = {
        "order_id": range(1, n + 1),
        "date": [datetime(2025, 1, 1) + timedelta(days=int(RNG.integers(0, 365)))
                 for _ in range(n)],
        "category": RNG.choice(categories, n),
        "region": RNG.choice(regions, n),
        "quantity": RNG.integers(1, 10, n),
        "unit_price": RNG.uniform(10, 500, n).round(2),
        "rating": RNG.choice([1, 2, 3, 4, 5], n, p=[0.02, 0.05, 0.15, 0.38, 0.40]),
        "is_returned": RNG.choice([True, False], n, p=[0.08, 0.92]),
    }
    df = pd.DataFrame(data)
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["month"] = df["date"].dt.month_name()
    df["month_num"] = df["date"].dt.month
    return df


def scenario_ecommerce():
    """E-Commerce Product Performance Dashboard."""
    df = generate_ecommerce_data()

    fig, axes = plt.subplots(2, 3, figsize=(20, 12))
    fig.suptitle("📦 E-Commerce Product Performance Dashboard",
                 fontsize=18, fontweight="bold", y=1.01)

    # 1. Revenue by Category (bar)
    category_rev = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    sns.barplot(x=category_rev.values, y=category_rev.index,
                palette="viridis", ax=axes[0, 0])
    axes[0, 0].set_title("Total Revenue by Category")
    axes[0, 0].set_xlabel("Revenue ($)")

    # 2. Revenue Distribution (histogram + KDE)
    sns.histplot(data=df, x="revenue", hue="category", kde=True,
                 bins=30, element="step", palette="Set2", ax=axes[0, 1])
    axes[0, 1].set_title("Revenue Distribution per Order")
    axes[0, 1].set_xlabel("Revenue ($)")

    # 3. Ratings by Category (violin)
    sns.violinplot(data=df, x="category", y="rating", palette="muted",
                   inner="box", ax=axes[0, 2])
    axes[0, 2].set_title("Customer Ratings by Category")
    axes[0, 2].tick_params(axis="x", rotation=30)

    # 4. Monthly Revenue Trend (line)
    monthly = (df.groupby("month_num")["revenue"].sum()
               .reset_index().sort_values("month_num"))
    sns.lineplot(data=monthly, x="month_num", y="revenue",
                 marker="o", color="darkorange", linewidth=2, ax=axes[1, 0])
    axes[1, 0].set_title("Monthly Revenue Trend")
    axes[1, 0].set_xlabel("Month")
    axes[1, 0].set_ylabel("Total Revenue ($)")

    # 5. Revenue by Region (box)
    sns.boxplot(data=df, x="region", y="revenue", palette="pastel", ax=axes[1, 1])
    axes[1, 1].set_title("Revenue Distribution by Region")

    # 6. Return Rate by Category (bar with percentages)
    return_rate = (df.groupby("category")["is_returned"].mean() * 100).sort_values()
    sns.barplot(x=return_rate.values, y=return_rate.index,
                palette="Reds_r", ax=axes[1, 2])
    axes[1, 2].set_title("Return Rate by Category (%)")
    axes[1, 2].set_xlabel("Return Rate (%)")
    for i, v in enumerate(return_rate.values):
        axes[1, 2].text(v + 0.3, i, f"{v:.1f}%", va="center", fontsize=10)

    plt.tight_layout()
    plt.show()


# =============================================================================
# SCENARIO 2: HEALTHCARE — Patient Data Visualization
# =============================================================================
# Business context:
#   A hospital wants to analyze patient demographics, treatment outcomes,
#   vital signs, and department workloads.
# =============================================================================

def generate_healthcare_data(n=400):
    """Generate synthetic patient records."""
    departments = ["Cardiology", "Orthopedics", "Neurology", "Pediatrics", "Oncology"]
    outcomes = ["Recovered", "Improved", "No Change", "Worsened"]

    data = {
        "patient_id": range(1, n + 1),
        "age": RNG.integers(5, 90, n),
        "gender": RNG.choice(["Male", "Female"], n),
        "department": RNG.choice(departments, n),
        "stay_days": RNG.integers(1, 30, n),
        "blood_pressure_systolic": RNG.integers(90, 180, n),
        "blood_pressure_diastolic": RNG.integers(60, 120, n),
        "heart_rate": RNG.integers(55, 120, n),
        "cholesterol": RNG.normal(200, 40, n).round(0),
        "treatment_outcome": RNG.choice(outcomes, n, p=[0.45, 0.30, 0.15, 0.10]),
        "cost": RNG.uniform(1000, 50000, n).round(2),
    }
    return pd.DataFrame(data)


def scenario_healthcare():
    """Healthcare Patient Analytics Dashboard."""
    df = generate_healthcare_data()

    fig, axes = plt.subplots(2, 3, figsize=(20, 12))
    fig.suptitle("🏥 Healthcare Patient Analytics Dashboard",
                 fontsize=18, fontweight="bold", y=1.01)

    # 1. Age Distribution by Department (boxplot)
    sns.boxplot(data=df, x="department", y="age", palette="coolwarm", ax=axes[0, 0])
    axes[0, 0].set_title("Patient Age by Department")
    axes[0, 0].tick_params(axis="x", rotation=25)

    # 2. Blood Pressure: Systolic vs Diastolic (scatter)
    sns.scatterplot(data=df, x="blood_pressure_systolic", y="blood_pressure_diastolic",
                    hue="department", style="gender", alpha=0.6,
                    palette="Set2", ax=axes[0, 1])
    axes[0, 1].set_title("Blood Pressure: Systolic vs Diastolic")
    axes[0, 1].legend(fontsize=7, loc="upper left")

    # 3. Treatment Outcomes (countplot)
    sns.countplot(data=df, x="treatment_outcome", hue="gender",
                  palette="pastel", order=["Recovered", "Improved", "No Change", "Worsened"],
                  ax=axes[0, 2])
    axes[0, 2].set_title("Treatment Outcomes by Gender")

    # 4. Stay Duration vs Cost (regression)
    sns.regplot(data=df, x="stay_days", y="cost", scatter_kws={"alpha": 0.3},
                line_kws={"color": "red"}, ax=axes[1, 0])
    axes[1, 0].set_title("Stay Duration vs Treatment Cost")
    axes[1, 0].set_xlabel("Days Hospitalized")
    axes[1, 0].set_ylabel("Cost ($)")

    # 5. Heart Rate Distribution (KDE by department)
    sns.kdeplot(data=df, x="heart_rate", hue="department", fill=True,
                common_norm=False, palette="husl", ax=axes[1, 1])
    axes[1, 1].set_title("Heart Rate Distribution by Dept")

    # 6. Cholesterol vs Age (heatmap-style hexbin via KDE)
    sns.kdeplot(data=df, x="age", y="cholesterol", fill=True,
                cmap="YlOrRd", levels=8, ax=axes[1, 2])
    sns.scatterplot(data=df, x="age", y="cholesterol", alpha=0.15,
                    color="black", s=8, ax=axes[1, 2])
    axes[1, 2].set_title("Cholesterol vs Age (Density)")

    plt.tight_layout()
    plt.show()


# =============================================================================
# SCENARIO 3: FINANCE — Stock / Portfolio Analysis
# =============================================================================
# Business context:
#   An investment firm analyzes stock performance, volatility, correlations
#   between assets, and portfolio composition.
# =============================================================================

def generate_finance_data():
    """Generate synthetic daily stock returns for 5 companies."""
    dates = pd.date_range("2024-01-01", periods=252, freq="B")  # 1 year of business days
    tickers = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA"]

    # Simulate cumulative returns via random walk
    np.random.seed(42)
    returns = pd.DataFrame(
        RNG.normal(0.0005, 0.015, (len(dates), len(tickers))),
        index=dates, columns=tickers
    )
    # TSLA is more volatile
    returns["TSLA"] = RNG.normal(0.0003, 0.025, len(dates))
    prices = (1 + returns).cumprod() * 100  # Start at $100

    return prices, returns


def scenario_finance():
    """Finance Stock & Portfolio Dashboard."""
    prices, returns = generate_finance_data()

    fig, axes = plt.subplots(2, 3, figsize=(20, 12))
    fig.suptitle("💰 Finance — Stock & Portfolio Dashboard",
                 fontsize=18, fontweight="bold", y=1.01)

    # 1. Price History (line)
    prices_melted = prices.reset_index().melt(id_vars="index",
                                              var_name="Ticker", value_name="Price")
    sns.lineplot(data=prices_melted, x="index", y="Price", hue="Ticker",
                 palette="bright", ax=axes[0, 0])
    axes[0, 0].set_title("Stock Price History (1 Year)")
    axes[0, 0].set_xlabel("Date")
    axes[0, 0].tick_params(axis="x", rotation=30)

    # 2. Return Distribution (KDE)
    returns_melted = returns.melt(var_name="Ticker", value_name="Return")
    sns.kdeplot(data=returns_melted, x="Return", hue="Ticker",
                fill=True, common_norm=False, palette="Set2", ax=axes[0, 1])
    axes[0, 1].set_title("Daily Return Distribution")
    axes[0, 1].set_xlabel("Daily Return")

    # 3. Correlation Heatmap
    corr = returns.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f",
                cmap="coolwarm", center=0, square=True,
                linewidths=1, ax=axes[0, 2])
    axes[0, 2].set_title("Return Correlations")

    # 4. Volatility Comparison (box)
    sns.boxplot(data=returns_melted, x="Ticker", y="Return",
                palette="muted", ax=axes[1, 0])
    axes[1, 0].set_title("Volatility Comparison (Daily Returns)")

    # 5. AAPL vs GOOGL scatter (relationship)
    sns.regplot(x=returns["AAPL"], y=returns["GOOGL"],
                scatter_kws={"alpha": 0.3, "s": 15},
                line_kws={"color": "red"}, ax=axes[1, 1])
    axes[1, 1].set_title("AAPL vs GOOGL Returns")
    axes[1, 1].set_xlabel("AAPL Daily Return")
    axes[1, 1].set_ylabel("GOOGL Daily Return")

    # 6. Monthly Performance Heatmap
    monthly_returns = returns.resample("ME").sum()
    monthly_returns.index = monthly_returns.index.strftime("%b %Y")
    sns.heatmap(monthly_returns.T, cmap="RdYlGn", center=0,
                annot=True, fmt=".2f", linewidths=0.5, ax=axes[1, 2])
    axes[1, 2].set_title("Monthly Return Heatmap")
    axes[1, 2].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.show()


# =============================================================================
# SCENARIO 4: EDUCATION — Student Performance Analysis
# =============================================================================
# Business context:
#   A school district analyzes student grades, study habits, attendance,
#   and factors influencing academic performance.
# =============================================================================

def generate_education_data(n=300):
    """Generate synthetic student performance data."""
    subjects = ["Math", "Science", "English", "History", "Art"]
    grade_levels = ["9th", "10th", "11th", "12th"]

    study_hours = RNG.uniform(0.5, 8, n)
    attendance = RNG.uniform(60, 100, n)
    # Score correlates with study hours and attendance
    score = (
        40
        + 4 * study_hours
        + 0.3 * attendance
        + RNG.normal(0, 8, n)
    ).clip(0, 100).round(1)

    data = {
        "student_id": range(1, n + 1),
        "grade_level": RNG.choice(grade_levels, n),
        "subject": RNG.choice(subjects, n),
        "study_hours_per_day": study_hours.round(1),
        "attendance_pct": attendance.round(1),
        "score": score,
        "gender": RNG.choice(["Male", "Female"], n),
        "has_tutoring": RNG.choice([True, False], n, p=[0.3, 0.7]),
        "parent_education": RNG.choice(
            ["High School", "Bachelor's", "Master's", "PhD"],
            n, p=[0.30, 0.40, 0.20, 0.10]
        ),
    }
    return pd.DataFrame(data)


def scenario_education():
    """Education Student Performance Dashboard."""
    df = generate_education_data()

    fig, axes = plt.subplots(2, 3, figsize=(20, 12))
    fig.suptitle("🎓 Education — Student Performance Dashboard",
                 fontsize=18, fontweight="bold", y=1.01)

    # 1. Score Distribution by Subject (violin)
    sns.violinplot(data=df, x="subject", y="score", palette="Set3",
                   inner="quart", ax=axes[0, 0])
    axes[0, 0].set_title("Score Distribution by Subject")

    # 2. Study Hours vs Score (regression)
    sns.regplot(data=df, x="study_hours_per_day", y="score",
                scatter_kws={"alpha": 0.3, "s": 15, "color": "steelblue"},
                line_kws={"color": "red"}, ax=axes[0, 1])
    axes[0, 1].set_title("Study Hours vs Score")

    # 3. Attendance vs Score (scatter with hue)
    sns.scatterplot(data=df, x="attendance_pct", y="score",
                    hue="has_tutoring", style="gender",
                    palette="dark", alpha=0.6, ax=axes[0, 2])
    axes[0, 2].set_title("Attendance vs Score (Tutoring Effect)")

    # 4. Average Score by Grade Level (bar)
    sns.barplot(data=df, x="grade_level", y="score",
                order=["9th", "10th", "11th", "12th"],
                palette="Blues_d", ax=axes[1, 0])
    for c in axes[1, 0].containers:
        axes[1, 0].bar_label(c, fmt="%.1f", fontsize=9)
    axes[1, 0].set_title("Average Score by Grade Level")

    # 5. Score Distribution: Tutoring vs No Tutoring (KDE)
    sns.kdeplot(data=df, x="score", hue="has_tutoring", fill=True,
                common_norm=False, palette=["#e74c3c", "#2ecc71"], ax=axes[1, 1])
    axes[1, 1].set_title("Score: Tutoring vs No Tutoring")

    # 6. Score by Parent Education (box)
    edu_order = ["High School", "Bachelor's", "Master's", "PhD"]
    sns.boxplot(data=df, x="parent_education", y="score",
                order=edu_order, palette="Spectral", ax=axes[1, 2])
    axes[1, 2].set_title("Score by Parent Education Level")
    axes[1, 2].tick_params(axis="x", rotation=20)

    plt.tight_layout()
    plt.show()


# =============================================================================
# SCENARIO 5: MARKETING — Campaign Effectiveness Analysis
# =============================================================================
# Business context:
#   A marketing team evaluates campaign performance across channels,
#   customer segments, ROI, and conversion metrics.
# =============================================================================

def generate_marketing_data(n=400):
    """Generate synthetic marketing campaign data."""
    channels = ["Email", "Social Media", "Google Ads", "TV", "Influencer"]
    segments = ["Young Adults", "Professionals", "Seniors", "Students"]
    campaigns = ["Spring Sale", "Summer Blast", "Fall Festival", "Holiday Special"]

    budget = RNG.uniform(500, 50000, n)
    impressions = (budget * RNG.uniform(8, 25, n)).astype(int)
    clicks = (impressions * RNG.uniform(0.01, 0.08, n)).astype(int)
    conversions = (clicks * RNG.uniform(0.02, 0.15, n)).astype(int)
    revenue = conversions * RNG.uniform(20, 200, n)

    data = {
        "campaign_id": range(1, n + 1),
        "campaign": RNG.choice(campaigns, n),
        "channel": RNG.choice(channels, n),
        "segment": RNG.choice(segments, n),
        "budget": budget.round(2),
        "impressions": impressions,
        "clicks": clicks,
        "conversions": conversions,
        "revenue": revenue.round(2),
    }
    df = pd.DataFrame(data)
    df["roi"] = ((df["revenue"] - df["budget"]) / df["budget"] * 100).round(1)
    df["ctr"] = (df["clicks"] / df["impressions"] * 100).round(2)
    df["conversion_rate"] = (df["conversions"] / df["clicks"] * 100).round(2)
    return df


def scenario_marketing():
    """Marketing Campaign Effectiveness Dashboard."""
    df = generate_marketing_data()

    fig, axes = plt.subplots(2, 3, figsize=(20, 12))
    fig.suptitle("📣 Marketing — Campaign Effectiveness Dashboard",
                 fontsize=18, fontweight="bold", y=1.01)

    # 1. ROI by Channel (box)
    sns.boxplot(data=df, x="channel", y="roi", palette="Set2", ax=axes[0, 0])
    axes[0, 0].set_title("ROI by Channel")
    axes[0, 0].set_ylabel("ROI (%)")
    axes[0, 0].tick_params(axis="x", rotation=20)

    # 2. Budget vs Revenue (scatter with regression)
    sns.regplot(data=df, x="budget", y="revenue",
                scatter_kws={"alpha": 0.25, "s": 12},
                line_kws={"color": "darkorange"}, ax=axes[0, 1])
    axes[0, 1].set_title("Budget vs Revenue")
    axes[0, 1].set_xlabel("Campaign Budget ($)")
    axes[0, 1].set_ylabel("Revenue ($)")

    # 3. Click-Through Rate by Channel (violin)
    sns.violinplot(data=df, x="channel", y="ctr", palette="muted",
                   inner="quart", ax=axes[0, 2])
    axes[0, 2].set_title("CTR by Channel")
    axes[0, 2].set_ylabel("Click-Through Rate (%)")
    axes[0, 2].tick_params(axis="x", rotation=20)

    # 4. Conversions by Campaign & Channel (heatmap)
    pivot = df.pivot_table(values="conversions", index="channel",
                           columns="campaign", aggfunc="sum")
    sns.heatmap(pivot, annot=True, fmt="d", cmap="YlGnBu",
                linewidths=0.5, ax=axes[1, 0])
    axes[1, 0].set_title("Total Conversions: Channel × Campaign")

    # 5. Conversion Rate by Segment (bar)
    sns.barplot(data=df, x="segment", y="conversion_rate",
                palette="Spectral", ax=axes[1, 1])
    for c in axes[1, 1].containers:
        axes[1, 1].bar_label(c, fmt="%.1f%%", fontsize=9)
    axes[1, 1].set_title("Avg Conversion Rate by Segment")
    axes[1, 1].set_ylabel("Conversion Rate (%)")

    # 6. Revenue Distribution by Campaign (KDE)
    sns.kdeplot(data=df, x="revenue", hue="campaign", fill=True,
                common_norm=False, palette="dark", ax=axes[1, 2])
    axes[1, 2].set_title("Revenue Distribution by Campaign")
    axes[1, 2].set_xlabel("Revenue ($)")

    plt.tight_layout()
    plt.show()


# =============================================================================
# MAIN — Run all 5 scenarios
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  REAL-WORLD ANALYTICS SCENARIOS")
    print("  Close each dashboard window to see the next one.")
    print("=" * 60)

    scenarios = [
        ("1/5: E-Commerce Analysis",    scenario_ecommerce),
        ("2/5: Healthcare Analytics",    scenario_healthcare),
        ("3/5: Finance Dashboard",       scenario_finance),
        ("4/5: Education Performance",   scenario_education),
        ("5/5: Marketing Effectiveness", scenario_marketing),
    ]

    for title, func in scenarios:
        print(f"\n>>> {title}")
        func()

    print("\n✅ All 5 real-world scenarios complete!")
