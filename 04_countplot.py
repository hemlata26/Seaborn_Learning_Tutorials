"""
04_countplot.py — Count Plots with Seaborn
============================================

What you'll learn in this file:
    1. What a count plot is and how it differs from a bar plot.
    2. Basic vertical count plot with sns.countplot().
    3. Horizontal count plot.
    4. Using hue for grouped counting.
    5. Ordering bars by frequency (most common first).
    6. Custom colors and palettes.
    7. Annotating bars with exact count values.
    8. Side-by-side comparison: countplot vs. barplot.

Key difference — countplot vs. barplot:
    • countplot  : Counts the NUMBER of observations in each category.
                   You only provide x (or y), NOT both.
    • barplot    : Computes a STATISTIC (mean, median, sum, …) of a
                   numeric variable for each category.  You provide
                   both x AND y.

Datasets used:
    - 'titanic' : Titanic survival data (great for categorical counts)
    - 'tips'    : Restaurant tipping data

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

# Apply a polished theme
sns.set_theme(style="whitegrid", palette="deep", font_scale=1.1, context="notebook")

# ============================================================
# Load Datasets
# ============================================================
titanic = sns.load_dataset("titanic")
tips = sns.load_dataset("tips")

print("=" * 60)
print("DATASETS LOADED")
print("=" * 60)
print(f"\ntitanic : {titanic.shape}  columns → {list(titanic.columns)}")
print(f"tips    : {tips.shape}  columns → {list(tips.columns)}")
print("\n--- titanic preview ---")
print(titanic.head())


# ============================================================
# Plot 1 — Basic Count Plot (Vertical)
# ============================================================
# countplot is the categorical equivalent of a histogram.
# It simply COUNTS how many rows exist for each category.
#
# Here: "How many passengers were in each class?"

print("\n" + "=" * 60)
print("PLOT 1: Basic Vertical Count Plot (Titanic — class)")
print("=" * 60)

plt.figure(figsize=(8, 5))
sns.countplot(
    data=titanic,
    x="class",           # Count observations per class
    palette="pastel"
)
plt.title("Number of Passengers by Class", fontsize=14, fontweight="bold")
plt.xlabel("Passenger Class")
plt.ylabel("Count")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 2 — Horizontal Count Plot
# ============================================================
# To make the bars horizontal, use y= instead of x=.
# This is useful when you have many categories or long labels.

print("\n" + "=" * 60)
print("PLOT 2: Horizontal Count Plot (Titanic — embark_town)")
print("=" * 60)

plt.figure(figsize=(8, 5))
sns.countplot(
    data=titanic,
    y="embark_town",    # Categorical on y → horizontal bars
    palette="muted",
    edgecolor="white",
    linewidth=1.5
)
plt.title("Passengers by Embarkation Town (Horizontal)", fontsize=14, fontweight="bold")
plt.xlabel("Count")
plt.ylabel("Embarkation Town")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 3 — Count Plot with hue (Grouped Counting)
# ============================================================
# Adding 'hue' splits each category bar into sub-bars.
# Example: "How many survived vs. died in each class?"
#
# The 'survived' column: 0 = died, 1 = survived.

print("\n" + "=" * 60)
print("PLOT 3: Count Plot with hue (class × survived)")
print("=" * 60)

plt.figure(figsize=(9, 5))
sns.countplot(
    data=titanic,
    x="class",
    hue="survived",      # Split each class bar by survival status
    palette=["#e74c3c", "#2ecc71"]  # Red = died, Green = survived
)
plt.title("Survival Count by Passenger Class", fontsize=14, fontweight="bold")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")
plt.legend(title="Survived", labels=["No (0)", "Yes (1)"])
plt.tight_layout()
plt.show()


# ============================================================
# Plot 4 — Ordering Bars by Count (Most Common First)
# ============================================================
# By default, categories appear in the order they are in the data.
# To sort by frequency (descending), compute the counts first
# and pass the sorted order via the 'order' parameter.

print("\n" + "=" * 60)
print("PLOT 4: Order Bars by Frequency (Descending)")
print("=" * 60)

# Compute the count for each 'who' category and sort
who_order = titanic["who"].value_counts().index.tolist()
print(f"Categories sorted by count: {who_order}")

plt.figure(figsize=(8, 5))
sns.countplot(
    data=titanic,
    x="who",
    order=who_order,     # Most common category first
    palette="rocket",
    edgecolor="white",
    linewidth=1
)
plt.title("Passengers by 'Who' — Sorted by Count", fontsize=14, fontweight="bold")
plt.xlabel("Who")
plt.ylabel("Count")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 5 — Annotating Bars with Exact Counts
# ============================================================
# Adding text labels on top of (or inside) each bar makes the
# chart much easier to read, especially in presentations.
#
# We iterate over ax.patches (each bar is a Rectangle patch)
# and place a text label at the top center.

print("\n" + "=" * 60)
print("PLOT 5: Annotated Count Plot (tips — day)")
print("=" * 60)

plt.figure(figsize=(9, 6))
ax = sns.countplot(
    data=tips,
    x="day",
    order=["Thur", "Fri", "Sat", "Sun"],
    palette="Set2",
    edgecolor="white",
    linewidth=1.5
)

# Add count labels on top of each bar
total = len(tips)
for patch in ax.patches:
    count = int(patch.get_height())
    percentage = count / total * 100
    ax.text(
        patch.get_x() + patch.get_width() / 2.0,   # X: center of bar
        patch.get_height() + 1,                      # Y: just above bar
        f"{count}\n({percentage:.1f}%)",              # Label: count + %
        ha="center", va="bottom",
        fontsize=11, fontweight="bold", color="#2c3e50"
    )

plt.title("Number of Dining Records by Day (Annotated)", fontsize=14, fontweight="bold")
plt.xlabel("Day of the Week")
plt.ylabel("Count")
plt.ylim(0, tips["day"].value_counts().max() + 15)  # Extra room for labels
plt.tight_layout()
plt.show()


# ============================================================
# Plot 6 — Multi-Variable Count Plot with hue + Annotations
# ============================================================
# Combining hue grouping with annotations for a rich visualization.

print("\n" + "=" * 60)
print("PLOT 6: Grouped Count Plot with Annotations (titanic — sex × class)")
print("=" * 60)

plt.figure(figsize=(10, 6))
ax = sns.countplot(
    data=titanic,
    x="class",
    hue="sex",
    palette=["#e74c3c", "#3498db"],
    edgecolor="white",
    linewidth=1.5
)

# Annotate every bar (including hue sub-bars)
for patch in ax.patches:
    count = int(patch.get_height())
    if count > 0:  # Skip zero-height bars
        ax.text(
            patch.get_x() + patch.get_width() / 2.0,
            patch.get_height() + 2,
            str(count),
            ha="center", va="bottom",
            fontsize=10, fontweight="bold"
        )

plt.title("Passenger Count by Class & Sex (Annotated)", fontsize=14, fontweight="bold")
plt.xlabel("Passenger Class")
plt.ylabel("Count")
plt.legend(title="Sex")
plt.ylim(0, titanic.groupby(["class", "sex"]).size().max() + 25)
plt.tight_layout()
plt.show()


# ============================================================
# Plot 7 — Countplot vs Barplot: Side-by-Side Comparison
# ============================================================
# This plot clearly illustrates the KEY DIFFERENCE:
#   countplot → counts occurrences (you give only x OR y)
#   barplot   → computes a statistic of y for each x category
#
# Left:  "How MANY records per day?"         (countplot)
# Right: "What is the AVERAGE tip per day?"  (barplot)

print("\n" + "=" * 60)
print("PLOT 7: Countplot vs. Barplot — Side by Side")
print("=" * 60)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# Left — countplot: counts records per day
sns.countplot(data=tips, x="day", palette="pastel", ax=ax1,
              order=["Thur", "Fri", "Sat", "Sun"])
ax1.set_title("countplot(x='day')\n→ Counts occurrences",
              fontsize=13, fontweight="bold")
ax1.set_ylabel("Number of Records")

# Right — barplot: mean tip per day
sns.barplot(data=tips, x="day", y="tip", palette="pastel", ax=ax2,
            order=["Thur", "Fri", "Sat", "Sun"])
ax2.set_title("barplot(x='day', y='tip')\n→ Mean of 'tip'",
              fontsize=13, fontweight="bold")
ax2.set_ylabel("Average Tip ($)")

fig.suptitle("countplot vs. barplot — Know the Difference!",
             fontsize=16, fontweight="bold", y=1.02)
plt.tight_layout()
plt.show()


# ============================================================
# Plot 8 — Customized Count Plot (Titanic: Deck)
# ============================================================
# A real-world example showing how to handle missing values and
# create a polished, presentation-ready count plot.

print("\n" + "=" * 60)
print("PLOT 8: Polished Count Plot — Titanic Deck (drop NaN)")
print("=" * 60)

# The 'deck' column has many NaN values — let's drop them
titanic_deck = titanic.dropna(subset=["deck"])
deck_order = titanic_deck["deck"].value_counts().index.tolist()

plt.figure(figsize=(10, 6))
ax = sns.countplot(
    data=titanic_deck,
    x="deck",
    order=deck_order,          # Sort by frequency
    hue="alive",               # Color by survival
    palette={"yes": "#27ae60", "no": "#c0392b"},
    edgecolor="white",
    linewidth=1.5,
    saturation=0.9
)
plt.title("Titanic Passengers by Deck & Survival", fontsize=14, fontweight="bold")
plt.xlabel("Deck")
plt.ylabel("Count")
plt.legend(title="Survived?")
plt.tight_layout()
plt.show()


# ============================================================
# Summary
# ============================================================
print("\n" + "=" * 60)
print("SUMMARY — Key sns.countplot() Parameters")
print("=" * 60)
print("""
  data      : DataFrame
  x  OR  y  : Column name (only ONE — the categorical variable)
              x → vertical bars  |  y → horizontal bars
  hue       : Column for sub-grouping (dodged bars)
  order     : List of category values for custom bar order
  hue_order : List for hue ordering
  palette   : Named palette, list, or dict
  orient    : "v" or "h" (usually inferred from x/y)
  edgecolor : Border color of bars
  linewidth : Border width
  saturation: 0–1, desaturation level
  dodge     : True (default, side-by-side) or False (overlap)

  KEY DIFFERENCE from barplot:
    countplot : Counts rows in each category (no y needed).
    barplot   : Computes a STATISTIC (mean, etc.) of y for each x.
""")

print("🎉 Done! Move on to 05_scatterplot.py to learn about scatter plots.")


# ============================================================
# Main Guard
# ============================================================
if __name__ == "__main__":
    pass
