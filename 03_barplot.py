"""
03_barplot.py — Bar Plots with Seaborn
========================================

What you'll learn in this file:
    1. Basic vertical bar plot with sns.barplot().
    2. Horizontal bar plots (orient="h" or swapping x/y).
    3. Grouped (dodged) bars using hue.
    4. Stacked bar chart workaround (Seaborn doesn't natively stack).
    5. Controlling error bars (ci, sd, or None).
    6. Using the estimator parameter (mean, median, sum, etc.).
    7. Ordering bars by a specific sequence or by value.
    8. Custom color palettes for bar plots.

Datasets used:
    - 'tips'    : restaurant tipping data
    - 'titanic' : Titanic survival data

Prerequisites:
    pip install seaborn matplotlib pandas numpy

Author : Seaborn Learner
Date   : 2026
"""

# ============================================================
# Imports
# ============================================================
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set a clean, modern theme
sns.set_theme(style="whitegrid", palette="deep", font_scale=1.1, context="notebook")

# ============================================================
# Load Datasets
# ============================================================
tips = sns.load_dataset("tips")
titanic = sns.load_dataset("titanic")

print("=" * 60)
print("DATASETS LOADED")
print("=" * 60)
print(f"\ntips    : {tips.shape}  columns → {list(tips.columns)}")
print(f"titanic : {titanic.shape}  columns → {list(titanic.columns)}")
print("\n--- tips preview ---")
print(tips.head())
print("\n--- titanic preview ---")
print(titanic.head())


# ============================================================
# Plot 1 — Basic Vertical Bar Plot
# ============================================================
# sns.barplot() by default computes the MEAN of 'y' for each
# category in 'x', and draws error bars showing the 95% CI.
#
# Think of it as: "What is the average tip for each day?"

print("\n" + "=" * 60)
print("PLOT 1: Basic Vertical Bar Plot (mean tip per day)")
print("=" * 60)

plt.figure(figsize=(8, 5))
sns.barplot(
    data=tips,
    x="day",         # Categorical variable on x-axis
    y="total_bill",  # Numeric variable on y-axis (mean computed automatically)
    palette="pastel"
)
plt.title("Average Total Bill by Day", fontsize=14, fontweight="bold")
plt.xlabel("Day of the Week")
plt.ylabel("Average Total Bill ($)")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 2 — Horizontal Bar Plot
# ============================================================
# To make bars horizontal, simply swap x and y so that the
# categorical variable is on the y-axis.
# This is especially useful when category labels are long.

print("\n" + "=" * 60)
print("PLOT 2: Horizontal Bar Plot")
print("=" * 60)

plt.figure(figsize=(8, 5))
sns.barplot(
    data=titanic,
    x="fare",         # Numeric on x-axis → bars extend horizontally
    y="class",        # Categorical on y-axis
    palette="coolwarm",
    errorbar=("ci", 95)
)
plt.title("Average Fare by Passenger Class (Horizontal)", fontsize=14, fontweight="bold")
plt.xlabel("Average Fare ($)")
plt.ylabel("Passenger Class")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 3 — Grouped (Dodged) Bars with hue
# ============================================================
# Adding 'hue' creates GROUPED bars — bars for each hue category
# are placed side by side within each x-category.
#
# Example: Average tip by day, split by sex.

print("\n" + "=" * 60)
print("PLOT 3: Grouped Bars with hue (day × sex)")
print("=" * 60)

plt.figure(figsize=(9, 5))
sns.barplot(
    data=tips,
    x="day",
    y="tip",
    hue="sex",          # Group by sex within each day
    palette="Set2"
)
plt.title("Average Tip by Day & Sex (Grouped Bars)", fontsize=14, fontweight="bold")
plt.xlabel("Day of the Week")
plt.ylabel("Average Tip ($)")
plt.legend(title="Sex")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 4 — Estimator Parameter (mean, median, sum)
# ============================================================
# By default, barplot uses estimator=mean.
# You can change this to any function: np.median, np.sum, len, etc.
#
# This is VERY powerful — you can show totals, counts, medians, etc.

print("\n" + "=" * 60)
print("PLOT 4: Different Estimators — mean vs. median vs. sum")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# 4a — Mean (default)
sns.barplot(data=tips, x="day", y="total_bill", estimator="mean",
            palette="Blues_d", ax=axes[0], errorbar=("ci", 95))
axes[0].set_title("estimator='mean' (default)", fontweight="bold")
axes[0].set_ylabel("Total Bill ($)")

# 4b — Median
sns.barplot(data=tips, x="day", y="total_bill", estimator="median",
            palette="Greens_d", ax=axes[1], errorbar=None)
axes[1].set_title("estimator='median'", fontweight="bold")
axes[1].set_ylabel("Total Bill ($)")

# 4c — Sum
sns.barplot(data=tips, x="day", y="total_bill", estimator="sum",
            palette="Reds_d", ax=axes[2], errorbar=None)
axes[2].set_title("estimator='sum'", fontweight="bold")
axes[2].set_ylabel("Total Bill ($)")

fig.suptitle("Estimator Comparison — tips Dataset",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 5 — Error Bars: CI vs. SD vs. None
# ============================================================
# The errorbar parameter controls what the black lines on each bar mean:
#   ("ci", 95)   — 95% confidence interval (default, uses bootstrapping)
#   ("sd", 1)    — ±1 standard deviation
#   ("se", 1)    — ±1 standard error
#   None         — no error bars at all
#
# For presentations, you might want to turn off error bars.
# For scientific papers, keep them on (usually CI or SD).

print("\n" + "=" * 60)
print("PLOT 5: Error Bar Styles")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# 5a — 95% CI (default)
sns.barplot(data=tips, x="day", y="tip", errorbar=("ci", 95),
            palette="muted", ax=axes[0])
axes[0].set_title('errorbar=("ci", 95)', fontweight="bold")

# 5b — Standard Deviation
sns.barplot(data=tips, x="day", y="tip", errorbar=("sd", 1),
            palette="muted", ax=axes[1])
axes[1].set_title('errorbar=("sd", 1)', fontweight="bold")

# 5c — No error bars
sns.barplot(data=tips, x="day", y="tip", errorbar=None,
            palette="muted", ax=axes[2])
axes[2].set_title("errorbar=None", fontweight="bold")

fig.suptitle("Error Bar Comparison — Average Tip",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 6 — Ordering Bars
# ============================================================
# You can control bar order with the 'order' parameter.
# Pass a list of category values in the desired sequence.
# This is great for sorting bars by value (highest first, etc.).

print("\n" + "=" * 60)
print("PLOT 6: Ordering Bars (Custom & by Value)")
print("=" * 60)

# Calculate mean total_bill per day so we can sort
day_order = (
    tips.groupby("day")["total_bill"]
    .mean()
    .sort_values(ascending=False)
    .index
    .tolist()
)
print(f"Days sorted by average total bill (desc): {day_order}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# 6a — Default order (as they appear in the data)
sns.barplot(data=tips, x="day", y="total_bill", palette="pastel", ax=axes[0])
axes[0].set_title("Default Order", fontweight="bold")

# 6b — Sorted by mean total_bill (descending)
sns.barplot(data=tips, x="day", y="total_bill", palette="pastel",
            order=day_order, ax=axes[1])
axes[1].set_title("Sorted by Mean Total Bill (Desc)", fontweight="bold")

fig.suptitle("Ordering Bars", fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 7 — Custom Palettes & Annotating Bars
# ============================================================
# Let's create a publication-quality bar plot with:
#   • Custom hex color palette
#   • Value labels on top of each bar
#   • No error bars (clean look)

print("\n" + "=" * 60)
print("PLOT 7: Custom Palette + Value Labels on Bars")
print("=" * 60)

custom_palette = ["#2c3e50", "#e74c3c", "#3498db", "#2ecc71"]

plt.figure(figsize=(9, 6))
ax = sns.barplot(
    data=tips, x="day", y="total_bill",
    order=["Thur", "Fri", "Sat", "Sun"],
    palette=custom_palette,
    errorbar=None,         # Clean look — no error bars
    edgecolor="white",     # White border around each bar
    linewidth=1.5
)

# Annotate each bar with the exact mean value
for bar in ax.patches:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2.0,  # X position: center of bar
        height + 0.3,                            # Y position: just above bar
        f"${height:.2f}",                        # Label text
        ha="center", va="bottom",               # Alignment
        fontsize=12, fontweight="bold", color="#2c3e50"
    )

plt.title("Average Total Bill by Day (Annotated)", fontsize=14, fontweight="bold")
plt.xlabel("Day of the Week")
plt.ylabel("Average Total Bill ($)")
plt.ylim(0, tips["total_bill"].mean() + 8)  # Extra space for labels
plt.tight_layout()
plt.show()


# ============================================================
# Plot 8 — Stacked Bar Chart (Workaround)
# ============================================================
# Seaborn does NOT have a native stacked bar plot.
# But we can create one using Pandas .plot(kind="bar", stacked=True)
# with Seaborn's styling applied!
#
# Alternatively, you can manually layer barplots, but the Pandas
# approach is cleaner.

print("\n" + "=" * 60)
print("PLOT 8: Stacked Bar Chart (Pandas + Seaborn Styling)")
print("=" * 60)

# Create a cross-tabulation: count of passengers by class and sex
stacked_data = pd.crosstab(titanic["class"], titanic["sex"])
print("\nCross-tabulation (class × sex):")
print(stacked_data)

# Use Seaborn theme but plot with Pandas
plt.figure(figsize=(8, 6))
stacked_data.plot(
    kind="bar",
    stacked=True,
    color=["#e74c3c", "#3498db"],   # Red for female, blue for male
    edgecolor="white",
    linewidth=1.5,
    ax=plt.gca()                     # Draw on the current axes
)
plt.title("Titanic Passengers by Class & Sex (Stacked)", fontsize=14, fontweight="bold")
plt.xlabel("Passenger Class")
plt.ylabel("Count")
plt.legend(title="Sex")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# ============================================================
# Summary
# ============================================================
print("\n" + "=" * 60)
print("SUMMARY — Key sns.barplot() Parameters")
print("=" * 60)
print("""
  data        : DataFrame
  x, y        : Column names (categorical on one axis, numeric on the other)
  hue         : Column for grouped bars
  order       : List of category values to control bar order
  hue_order   : List to control hue ordering
  estimator   : "mean" (default), "median", "sum", np.std, len, ...
  errorbar    : ("ci",95) | ("sd",1) | ("se",1) | None
  palette     : Named palette, list of colors, or dict
  orient      : "v" (vertical) or "h" (horizontal)
  edgecolor   : Color of bar borders
  linewidth   : Width of bar borders
  capsize     : Width of error bar caps
  width       : Width of bars (0–1, default 0.8)
  dodge       : True (grouped) or False (overlapping)

  TIP: For stacked bars, use pd.crosstab() + .plot(stacked=True)
       with Seaborn styling applied via sns.set_theme().
""")

print("🎉 Done! Move on to 04_countplot.py to learn about count plots.")


# ============================================================
# Main Guard
# ============================================================
if __name__ == "__main__":
    pass
