"""
05_scatterplot.py — Scatter Plots with Seaborn
=================================================

What you'll learn in this file:
    1. Basic scatter plot with sns.scatterplot().
    2. Using hue to color points by a categorical variable.
    3. Using size to create bubble plots.
    4. Using style to vary marker shapes.
    5. Combining hue + size + style for multidimensional encoding.
    6. Controlling alpha (transparency) for overlapping points.
    7. Custom markers and color palettes.
    8. Adding a regression line overlay with sns.regplot().
    9. Exploring relationships between variables.

Datasets used:
    - 'tips'     : restaurant tipping data
    - 'iris'     : classic flower measurements (sepal/petal)
    - 'penguins' : Palmer penguins (bill, flipper, body mass)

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

# Apply a clean, modern theme
sns.set_theme(style="whitegrid", palette="deep", font_scale=1.1, context="notebook")

# ============================================================
# Load Datasets
# ============================================================
tips = sns.load_dataset("tips")
iris = sns.load_dataset("iris")
penguins = sns.load_dataset("penguins").dropna()  # Drop NaN rows for clean plots

print("=" * 60)
print("DATASETS LOADED")
print("=" * 60)
print(f"\ntips     : {tips.shape}  columns → {list(tips.columns)}")
print(f"iris     : {iris.shape}  columns → {list(iris.columns)}")
print(f"penguins : {penguins.shape}  columns → {list(penguins.columns)}")
print("\n--- tips preview ---")
print(tips.head())
print("\n--- iris preview ---")
print(iris.head())
print("\n--- penguins preview ---")
print(penguins.head())


# ============================================================
# Plot 1 — Basic Scatter Plot
# ============================================================
# sns.scatterplot() draws a point for each observation.
# This is the go-to plot for exploring the RELATIONSHIP between
# two numeric variables.
#
# Question: "Is there a relationship between total bill and tip?"

print("\n" + "=" * 60)
print("PLOT 1: Basic Scatter Plot (total_bill vs. tip)")
print("=" * 60)

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=tips,
    x="total_bill",   # Numeric variable on x-axis
    y="tip"            # Numeric variable on y-axis
)
plt.title("Total Bill vs. Tip — Basic Scatter Plot", fontsize=14, fontweight="bold")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 2 — Scatter Plot with hue (Color by Category)
# ============================================================
# Adding 'hue' colors each point by a categorical variable.
# This reveals patterns within subgroups.
#
# Question: "Do smokers tip differently from non-smokers?"

print("\n" + "=" * 60)
print("PLOT 2: Scatter Plot with hue (smoker)")
print("=" * 60)

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=tips,
    x="total_bill",
    y="tip",
    hue="smoker",      # Color points by smoker status
    palette=["#3498db", "#e74c3c"],  # Blue = No, Red = Yes
    alpha=0.7,          # Slight transparency for overlap
    edgecolor="white",  # White border makes points pop
    linewidth=0.5
)
plt.title("Tips by Smoker Status (hue='smoker')", fontsize=14, fontweight="bold")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.legend(title="Smoker?")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 3 — Bubble Plot (using size=)
# ============================================================
# The 'size' parameter maps a numeric variable to the AREA of
# each point.  Larger values → bigger dots.
# This creates what is commonly called a "bubble chart".
#
# Question: "Does party size affect the tip?"

print("\n" + "=" * 60)
print("PLOT 3: Bubble Plot (size='size' — party size)")
print("=" * 60)

plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=tips,
    x="total_bill",
    y="tip",
    size="size",            # Bubble size = party size
    sizes=(20, 300),        # Range of point sizes (min, max)
    hue="time",             # Color by meal time (Lunch/Dinner)
    palette="Set2",
    alpha=0.7,
    edgecolor="gray",
    linewidth=0.5
)
plt.title("Bubble Plot — Size = Party Size, Color = Meal Time",
          fontsize=14, fontweight="bold")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.legend(title="Legend", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 4 — Using style= for Marker Shapes
# ============================================================
# 'style' varies the MARKER SHAPE for each category.
# Combined with 'hue', this gives both color AND shape encoding,
# which is great for accessibility (colorblind-friendly).
#
# Dataset: Iris (3 flower species)

print("\n" + "=" * 60)
print("PLOT 4: hue + style (Iris — species)")
print("=" * 60)

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=iris,
    x="sepal_length",
    y="sepal_width",
    hue="species",          # Color by species
    style="species",         # Marker shape by species
    palette="bright",
    s=100,                   # Fixed size for all points
    edgecolor="white",
    linewidth=0.7
)
plt.title("Iris Sepal Dimensions — hue + style by Species",
          fontsize=14, fontweight="bold")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal Width (cm)")
plt.legend(title="Species")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 5 — Alpha Transparency for Dense Data
# ============================================================
# When you have many overlapping points, setting alpha < 1
# (e.g., 0.3–0.6) reveals density patterns.
# Areas with many overlapping points appear darker.

print("\n" + "=" * 60)
print("PLOT 5: Alpha Transparency Comparison")
print("=" * 60)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# 5a — No transparency (alpha=1.0)
sns.scatterplot(data=tips, x="total_bill", y="tip",
                alpha=1.0, color="#e74c3c", ax=axes[0], s=60)
axes[0].set_title("alpha=1.0 (opaque)", fontweight="bold")

# 5b — Medium transparency (alpha=0.5)
sns.scatterplot(data=tips, x="total_bill", y="tip",
                alpha=0.5, color="#e74c3c", ax=axes[1], s=60)
axes[1].set_title("alpha=0.5 (semi-transparent)", fontweight="bold")

# 5c — High transparency (alpha=0.2)
sns.scatterplot(data=tips, x="total_bill", y="tip",
                alpha=0.2, color="#e74c3c", ax=axes[2], s=60)
axes[2].set_title("alpha=0.2 (very transparent)", fontweight="bold")

fig.suptitle("Effect of Alpha Transparency on Dense Scatter Plots",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 6 — Penguins: Multidimensional Scatter Plot
# ============================================================
# Combining hue + size + style to encode THREE categorical/numeric
# dimensions onto a single scatter plot.
#
# The Penguins dataset has: species, island, bill, flipper, mass, sex.

print("\n" + "=" * 60)
print("PLOT 6: Penguins — hue + size + style (3 dimensions)")
print("=" * 60)

plt.figure(figsize=(11, 7))
sns.scatterplot(
    data=penguins,
    x="bill_length_mm",      # X: bill length
    y="flipper_length_mm",   # Y: flipper length
    hue="species",            # Color: species
    style="island",           # Marker shape: island
    size="body_mass_g",       # Bubble size: body mass
    sizes=(30, 250),          # Size range
    palette="dark",
    alpha=0.75,
    edgecolor="white",
    linewidth=0.5
)
plt.title("Penguins — Bill vs Flipper Length\n(Color=Species, Shape=Island, Size=Mass)",
          fontsize=14, fontweight="bold")
plt.xlabel("Bill Length (mm)")
plt.ylabel("Flipper Length (mm)")
plt.legend(title="Legend", bbox_to_anchor=(1.02, 1), loc="upper left",
           fontsize=9, title_fontsize=10)
plt.tight_layout()
plt.show()


# ============================================================
# Plot 7 — Scatter Plot + Regression Line (regplot overlay)
# ============================================================
# sns.regplot() draws a scatter plot WITH a regression line and
# its confidence interval.
#
# You can also use sns.lmplot() for the same purpose with more
# faceting options, but regplot works on a specific axes.

print("\n" + "=" * 60)
print("PLOT 7: Scatter Plot with Regression Line (regplot)")
print("=" * 60)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# 7a — Linear regression
sns.regplot(
    data=tips,
    x="total_bill",
    y="tip",
    scatter_kws={"alpha": 0.5, "color": "#3498db", "edgecolor": "white"},
    line_kws={"color": "#e74c3c", "linewidth": 2},
    ci=95,                  # 95% confidence interval band
    ax=axes[0]
)
axes[0].set_title("Linear Regression (order=1)", fontweight="bold", fontsize=13)
axes[0].set_xlabel("Total Bill ($)")
axes[0].set_ylabel("Tip ($)")

# 7b — Polynomial regression (order=2)
sns.regplot(
    data=tips,
    x="total_bill",
    y="tip",
    scatter_kws={"alpha": 0.5, "color": "#2ecc71", "edgecolor": "white"},
    line_kws={"color": "#8e44ad", "linewidth": 2},
    order=2,                 # Quadratic fit
    ci=95,
    ax=axes[1]
)
axes[1].set_title("Polynomial Regression (order=2)", fontweight="bold", fontsize=13)
axes[1].set_xlabel("Total Bill ($)")
axes[1].set_ylabel("Tip ($)")

fig.suptitle("Regression Line Overlay with sns.regplot()",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 8 — Custom Markers and Full Customization
# ============================================================
# You can specify custom markers for each category using the
# 'markers' parameter (a list or dict).
#
# Available markers include:
#   "o" circle   "s" square   "D" diamond   "^" triangle up
#   "v" triangle down   "P" plus filled   "X" x filled
#   "*" star     "p" pentagon

print("\n" + "=" * 60)
print("PLOT 8: Custom Markers (Iris — fully customized)")
print("=" * 60)

# Custom markers for each species
custom_markers = {"setosa": "D", "versicolor": "s", "virginica": "^"}

plt.figure(figsize=(10, 7))
sns.scatterplot(
    data=iris,
    x="petal_length",
    y="petal_width",
    hue="species",
    style="species",
    markers=custom_markers,       # Diamond, Square, Triangle
    palette=["#e74c3c", "#3498db", "#2ecc71"],
    s=120,                        # Point size
    alpha=0.8,
    edgecolor="black",
    linewidth=0.8
)
plt.title("Iris Petal Dimensions — Custom Markers per Species",
          fontsize=14, fontweight="bold")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.legend(title="Species", fontsize=11)
plt.tight_layout()
plt.show()


# ============================================================
# Plot 9 — Scatter Matrix Overview (pairplot teaser)
# ============================================================
# While not strictly scatterplot(), sns.pairplot() creates a
# matrix of scatter plots for ALL numeric pairs in your dataset.
# It's the fastest way to explore pairwise relationships.
#
# We include it here as a teaser — it's so useful!

print("\n" + "=" * 60)
print("PLOT 9: Pairplot — Scatter Matrix (Penguins)")
print("=" * 60)
print("This may take a few seconds for large datasets...\n")

sns.pairplot(
    penguins,
    hue="species",
    palette="bright",
    diag_kind="kde",            # Diagonal: density plot instead of histogram
    plot_kws={"alpha": 0.6, "edgecolor": "white", "linewidth": 0.5},
    height=2.5                   # Size of each subplot
)
plt.suptitle("Pair Plot — Penguins Dataset", fontsize=16,
             fontweight="bold", y=1.02)
plt.tight_layout()
plt.show()


# ============================================================
# Summary
# ============================================================
print("\n" + "=" * 60)
print("SUMMARY — Key sns.scatterplot() Parameters")
print("=" * 60)
print("""
  data        : DataFrame
  x, y        : Column names for the two numeric axes
  hue         : Column to color points by (categorical or numeric)
  size        : Column to vary point SIZE (creates bubble charts)
  style       : Column to vary MARKER SHAPE
  sizes       : (min, max) tuple for size range
  markers     : List or dict of marker shapes per style category
  palette     : Named palette, list, or dict
  alpha       : Transparency (0=invisible, 1=opaque)
  s           : Fixed marker size (when 'size' param is not used)
  edgecolor   : Border color of markers
  linewidth   : Border width of markers
  legend      : "auto" | "brief" | "full" | False

  RELATED FUNCTIONS:
    sns.regplot()   : Scatter + regression line
    sns.lmplot()    : Scatter + regression with faceting (FacetGrid)
    sns.pairplot()  : Matrix of scatter plots for all variable pairs
    sns.jointplot() : Scatter + marginal distributions
""")

print("🎉 Congratulations! You've completed all 5 beginner files!")
print("   You now know: intro, lineplot, barplot, countplot, scatterplot.")
print("   Next steps: histplot, boxplot, heatmap, pairplot, catplot...")


# ============================================================
# Main Guard
# ============================================================
if __name__ == "__main__":
    pass
