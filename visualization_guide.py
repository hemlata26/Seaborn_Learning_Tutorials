"""
╔══════════════════════════════════════════════════════════════════════════════╗
║               VISUALIZATION TYPE SELECTION GUIDE                           ║
║          When to Use Which Seaborn Plot — with Comparisons                 ║
╚══════════════════════════════════════════════════════════════════════════════╝

This guide helps you pick the right visualization for your data. It includes:
  1. A decision tree (in comments) for quick lookup
  2. Comparison plots showing similar chart types side by side
  3. Practical tips for each category

DECISION TREE — "What plot should I use?"
─────────────────────────────────────────
What kind of data / question do you have?
│
├── CATEGORICAL data (e.g., groups, labels)
│   ├── Counts / frequencies?
│   │   └── countplot, histplot(stat="count")
│   ├── Summarized numeric (mean/median per group)?
│   │   └── barplot, pointplot
│   ├── Full distribution per group?
│   │   ├── Few data points   → stripplot, swarmplot
│   │   ├── Many data points  → boxplot, boxenplot
│   │   └── Shape of dist.    → violinplot
│   └── Comparison across two categories?
│       └── catplot with hue + col/row facets
│
├── NUMERIC DISTRIBUTION (single variable)
│   ├── Shape overview?        → histplot, kdeplot
│   ├── Cumulative view?       → ecdfplot
│   ├── Raw data positions?    → rugplot (combine with kde/hist)
│   └── Multiple groups?       → displot with hue
│
├── RELATIONSHIP between two numeric variables
│   ├── General trend?         → scatterplot
│   ├── With regression?       → regplot, lmplot
│   ├── Time series?           → lineplot
│   ├── Dense data?            → kdeplot(2D), hexbin
│   └── All pairs?             → pairplot, PairGrid
│
├── COMPOSITION / PROPORTION
│   ├── Part of whole?         → stacked barplot, histplot(multiple="fill")
│   └── Matrix of values?     → heatmap
│
└── MULTIVARIATE EXPLORATION
    ├── 2 vars + grouping?     → scatterplot with hue/size/style
    ├── 3+ vars pairwise?      → pairplot
    ├── Panels by category?    → FacetGrid / catplot / relplot with col/row
    └── Correlation matrix?    → heatmap of df.corr()

Author : Seaborn for Beginners
Python : 3.8+
Seaborn: 0.12+
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ─── Setup ────────────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", context="notebook", font_scale=1.0)
tips = sns.load_dataset("tips")
penguins = sns.load_dataset("penguins").dropna()
titanic = sns.load_dataset("titanic")


# =============================================================================
# SECTION 1: CATEGORICAL DATA — Which plot to choose?
# =============================================================================

def compare_categorical_plots():
    """
    Side-by-side comparison of 6 categorical plot types.

    WHEN TO USE EACH:
    ─────────────────
    • barplot      → Show mean (or other aggregate) per group.
    • countplot    → Show frequency/count of each category.
    • boxplot      → Show distribution summary (median, quartiles, outliers).
    • violinplot   → Show distribution shape (KDE) per group.
    • stripplot    → Show individual data points (good for small n).
    • swarmplot    → Like stripplot but avoids overlapping (slow for big data).
    """
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    fig.suptitle("Categorical Data — Plot Type Comparison", fontsize=16, fontweight="bold")

    common = dict(data=tips, x="day", y="total_bill",
                  order=["Thur", "Fri", "Sat", "Sun"])

    # Row 1
    sns.barplot(**common, palette="Blues_d", ax=axes[0, 0])
    axes[0, 0].set_title("barplot\n(mean + CI)", fontsize=11)

    sns.countplot(data=tips, x="day", palette="Greens_d",
                  order=["Thur", "Fri", "Sat", "Sun"], ax=axes[0, 1])
    axes[0, 1].set_title("countplot\n(frequency)", fontsize=11)

    sns.boxplot(**common, palette="Oranges", ax=axes[0, 2])
    axes[0, 2].set_title("boxplot\n(distribution summary)", fontsize=11)

    # Row 2
    sns.violinplot(**common, palette="Purples", inner="quart", ax=axes[1, 0])
    axes[1, 0].set_title("violinplot\n(distribution shape)", fontsize=11)

    sns.stripplot(**common, palette="Set2", jitter=True, alpha=0.6, ax=axes[1, 1])
    axes[1, 1].set_title("stripplot\n(individual points)", fontsize=11)

    sns.swarmplot(**common, palette="Set1", size=4, ax=axes[1, 2])
    axes[1, 2].set_title("swarmplot\n(non-overlapping points)", fontsize=11)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.show()


# =============================================================================
# SECTION 2: DISTRIBUTION — Which plot to choose?
# =============================================================================

def compare_distribution_plots():
    """
    Side-by-side comparison of distribution plot types.

    WHEN TO USE EACH:
    ─────────────────
    • histplot   → Classic histogram; good default for distribution overview.
    • kdeplot    → Smooth estimate; better for comparing shapes across groups.
    • ecdfplot   → Cumulative distribution; great for percentile analysis.
    • rugplot    → Raw data marks; best combined with kde/hist for context.
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Distribution — Plot Type Comparison", fontsize=16, fontweight="bold")

    col = "total_bill"

    # histplot
    sns.histplot(data=tips, x=col, hue="time", bins=20, kde=True,
                 palette="Set1", ax=axes[0, 0])
    axes[0, 0].set_title("histplot\n(bins + optional KDE overlay)", fontsize=11)

    # kdeplot
    sns.kdeplot(data=tips, x=col, hue="time", fill=True,
                common_norm=False, palette="Set1", ax=axes[0, 1])
    axes[0, 1].set_title("kdeplot\n(smooth density estimate)", fontsize=11)

    # ecdfplot
    sns.ecdfplot(data=tips, x=col, hue="time", palette="Set1", ax=axes[1, 0])
    axes[1, 0].set_title("ecdfplot\n(cumulative distribution)", fontsize=11)

    # rugplot combined with kdeplot
    sns.kdeplot(data=tips, x=col, fill=True, color="steelblue", ax=axes[1, 1])
    sns.rugplot(data=tips, x=col, color="darkred", height=0.06, ax=axes[1, 1])
    axes[1, 1].set_title("kdeplot + rugplot\n(density with raw data marks)", fontsize=11)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.show()


# =============================================================================
# SECTION 3: RELATIONSHIPS — Which plot to choose?
# =============================================================================

def compare_relationship_plots():
    """
    Side-by-side comparison of relationship plot types.

    WHEN TO USE EACH:
    ─────────────────
    • scatterplot → Default for two numeric variables; add hue/size for depth.
    • lineplot    → Best for ordered/time-series data; shows trends + CI.
    • regplot     → scatterplot + regression line; quick trend assessment.
    • kdeplot 2D  → When you have dense/overlapping scatter data.
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Relationships — Plot Type Comparison", fontsize=16, fontweight="bold")

    # scatterplot
    sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time",
                    style="smoker", size="size", palette="deep",
                    alpha=0.7, ax=axes[0, 0])
    axes[0, 0].set_title("scatterplot\n(multi-variable encoding)", fontsize=11)

    # lineplot (aggregated by size)
    sns.lineplot(data=tips, x="size", y="tip", hue="time",
                 errorbar="sd", markers=True, palette="dark", ax=axes[0, 1])
    axes[0, 1].set_title("lineplot\n(trend + error bands)", fontsize=11)

    # regplot
    sns.regplot(data=tips, x="total_bill", y="tip",
                scatter_kws={"alpha": 0.4}, line_kws={"color": "red"},
                ci=95, ax=axes[1, 0])
    axes[1, 0].set_title("regplot\n(scatter + regression line)", fontsize=11)

    # 2D kdeplot for dense data
    sns.kdeplot(data=tips, x="total_bill", y="tip", hue="time",
                fill=True, levels=5, palette="crest", ax=axes[1, 1])
    axes[1, 1].set_title("kdeplot 2D\n(density contours for dense data)", fontsize=11)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.show()


# =============================================================================
# SECTION 4: COMPOSITION & HEATMAPS
# =============================================================================

def compare_composition_plots():
    """
    Heatmaps and composition-style plots.

    WHEN TO USE EACH:
    ─────────────────
    • heatmap           → Matrix of values (correlation, pivot tables).
    • stacked bar       → Part-of-whole across categories.
    • clustermap        → Heatmap + hierarchical clustering.
    """
    fig, axes = plt.subplots(1, 3, figsize=(20, 6))
    fig.suptitle("Composition & Heatmaps", fontsize=16, fontweight="bold")

    # --- Heatmap: Correlation matrix ---
    numeric_cols = penguins.select_dtypes(include="number")
    corr = numeric_cols.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f",
                cmap="coolwarm", center=0, square=True,
                linewidths=1, ax=axes[0])
    axes[0].set_title("heatmap\n(correlation matrix)", fontsize=11)

    # --- Stacked bar: Survival by class ---
    ct = pd.crosstab(titanic["class"], titanic["survived"], normalize="index")
    ct.plot(kind="bar", stacked=True, color=["#e74c3c", "#2ecc71"], ax=axes[1])
    axes[1].set_title("Stacked bar\n(part-of-whole)", fontsize=11)
    axes[1].set_ylabel("Proportion")
    axes[1].legend(title="Survived", labels=["No", "Yes"])

    # --- Pivot heatmap ---
    flights = sns.load_dataset("flights")
    pivot = flights.pivot(index="month", columns="year", values="passengers")
    sns.heatmap(pivot, cmap="YlOrRd", annot=False, ax=axes[2])
    axes[2].set_title("heatmap\n(pivot table: flights)", fontsize=11)

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.show()


# =============================================================================
# SECTION 5: GROUPED COMPARISONS
# =============================================================================

def compare_grouped_plots():
    """
    Grouped and side-by-side comparisons across categories.

    WHEN TO USE EACH:
    ─────────────────
    • Grouped barplot       → Compare means of subgroups.
    • Side-by-side boxplot  → Compare distributions of subgroups.
    • Faceted scatter       → Compare relationships across panels.
    """
    fig, axes = plt.subplots(1, 3, figsize=(20, 6))
    fig.suptitle("Grouped Comparisons — Side by Side", fontsize=16, fontweight="bold")

    # Grouped bar
    sns.barplot(data=tips, x="day", y="total_bill", hue="sex",
                palette="Set2", ax=axes[0],
                order=["Thur", "Fri", "Sat", "Sun"])
    axes[0].set_title("Grouped barplot\n(subgroup means)", fontsize=11)

    # Side-by-side box
    sns.boxplot(data=tips, x="day", y="total_bill", hue="smoker",
                palette="Paired", ax=axes[1],
                order=["Thur", "Fri", "Sat", "Sun"])
    axes[1].set_title("Grouped boxplot\n(subgroup distributions)", fontsize=11)

    # Overlaid violin + strip
    sns.violinplot(data=tips, x="day", y="total_bill", hue="smoker",
                   split=True, inner=None, palette="muted", alpha=0.4,
                   order=["Thur", "Fri", "Sat", "Sun"], ax=axes[2])
    sns.stripplot(data=tips, x="day", y="total_bill", hue="smoker",
                  dodge=True, palette="dark", size=3, alpha=0.6,
                  order=["Thur", "Fri", "Sat", "Sun"], ax=axes[2],
                  legend=False)
    axes[2].set_title("Violin + Strip overlay\n(shape + individual points)", fontsize=11)

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.show()


# =============================================================================
# SECTION 6: QUICK DECISION SUMMARY TABLE
# =============================================================================

def print_decision_summary():
    """Print a quick-reference table to the console."""
    table = """
    ┌─────────────────────────────┬────────────────────────────────────────────┐
    │  YOUR QUESTION              │  RECOMMENDED PLOT(S)                      │
    ├─────────────────────────────┼────────────────────────────────────────────┤
    │  How many in each group?    │  countplot, histplot(stat='count')        │
    │  Average per group?         │  barplot, pointplot                       │
    │  Distribution per group?    │  boxplot, violinplot, stripplot           │
    │  Overall distribution?      │  histplot, kdeplot, ecdfplot              │
    │  Two-variable trend?        │  scatterplot, lineplot                    │
    │  Regression fit?            │  regplot, lmplot                          │
    │  All pairwise combos?       │  pairplot, PairGrid                      │
    │  Correlation matrix?        │  heatmap(df.corr())                       │
    │  Time series trend?         │  lineplot                                 │
    │  Dense scatter data?        │  kdeplot(2D), hexbin                      │
    │  Part-of-whole?             │  stacked bar, histplot(multiple='fill')   │
    │  Multi-panel comparison?    │  FacetGrid, catplot, relplot              │
    │  Bivariate + marginals?     │  jointplot                                │
    └─────────────────────────────┴────────────────────────────────────────────┘
    """
    print(table)


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  VISUALIZATION GUIDE — Which Plot Should I Use?")
    print("  Close each plot window to see the next comparison.")
    print("=" * 60)

    # Print the quick-reference decision table
    print_decision_summary()

    # Run each comparison section
    sections = [
        ("1/5: Categorical Data Comparison",   compare_categorical_plots),
        ("2/5: Distribution Comparison",        compare_distribution_plots),
        ("3/5: Relationship Comparison",        compare_relationship_plots),
        ("4/5: Composition & Heatmaps",         compare_composition_plots),
        ("5/5: Grouped Comparisons",            compare_grouped_plots),
    ]

    for title, func in sections:
        print(f"\n>>> {title}")
        func()

    print("\n✅ Visualization guide complete!")
