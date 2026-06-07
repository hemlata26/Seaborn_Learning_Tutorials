"""
01_seaborn_intro.py — Introduction to Seaborn
===============================================

What you'll learn in this file:
    1. What is Seaborn and why use it over plain Matplotlib?
    2. How to install Seaborn (`pip install seaborn`).
    3. Importing Seaborn and its common aliases.
    4. Setting themes and styles (set_theme, set_style, set_palette, set_context).
    5. Exploring all 5 built-in themes/styles.
    6. Loading built-in practice datasets with load_dataset().
    7. Customizing figure sizes.
    8. A side-by-side comparison of Matplotlib vs Seaborn.

Prerequisites:
    - Python 3.8+
    - Install with:  pip install seaborn matplotlib pandas numpy

Author : Seaborn Learner
Date   : 2026
"""

# ============================================================
# Section 1 — Installation & Imports
# ============================================================
# To install Seaborn, run this command in your terminal/command prompt:
#     pip install seaborn
#
# Seaborn is built ON TOP of Matplotlib.  It provides a higher-level
# interface for drawing attractive and informative statistical graphics.
# Under the hood every Seaborn plot is still a Matplotlib figure, so
# you can always drop down to Matplotlib for fine-grained control.

import seaborn as sns          # 'sns' is the universally-used alias
import matplotlib.pyplot as plt  # We still need Matplotlib for plt.show(), subplots, etc.
import pandas as pd             # Seaborn works best with Pandas DataFrames
import numpy as np               # Occasionally useful for numeric operations

# ============================================================
# Section 2 — Built-in Datasets
# ============================================================
# Seaborn ships with several toy datasets that are perfect for learning.
# You can list every available dataset with sns.get_dataset_names().

print("=" * 60)
print("SECTION 2: Built-in Datasets")
print("=" * 60)

# Print all available dataset names
available_datasets = sns.get_dataset_names()
print(f"\nSeaborn has {len(available_datasets)} built-in datasets:")
for i, name in enumerate(available_datasets, 1):
    print(f"  {i:2d}. {name}")

# Load the 'tips' dataset — a classic dataset about restaurant tips
tips = sns.load_dataset("tips")
print("\n--- Preview of the 'tips' dataset ---")
print(tips.head(10))          # Show the first 10 rows
print(f"\nShape: {tips.shape}  (rows, columns)")
print(f"Columns: {list(tips.columns)}")

# Load the 'iris' dataset — famous flower measurement dataset
iris = sns.load_dataset("iris")
print("\n--- Preview of the 'iris' dataset ---")
print(iris.head())

# ============================================================
# Section 3 — The 5 Built-in Styles
# ============================================================
# Seaborn offers 5 built-in styles that control the overall look:
#   1. darkgrid  (default) — dark background with gridlines
#   2. whitegrid           — white background with gridlines
#   3. dark                — dark background, no gridlines
#   4. white               — white background, no gridlines
#   5. ticks               — white background with tick marks on axes
#
# Use sns.set_style("stylename") to apply one globally, or use
# sns.axes_style("stylename") as a context manager for temporary use.

print("\n" + "=" * 60)
print("SECTION 3: The 5 Built-in Styles")
print("=" * 60)
print("Generating a 2×3 grid showing every style...\n")

styles = ["darkgrid", "whitegrid", "dark", "white", "ticks"]

fig, axes = plt.subplots(2, 3, figsize=(16, 10))
axes = axes.flatten()  # Flatten so we can iterate easily

for idx, style in enumerate(styles):
    ax = axes[idx]
    # Use axes_style as a context manager so each subplot gets its own style
    with sns.axes_style(style):
        # We must create a NEW axes inside the context to apply the style.
        # However, since we already have axes, we simply draw on them and
        # set the title.  The context manager still adjusts rc params.
        sns.lineplot(
            data=tips, x="total_bill", y="tip",
            ax=ax, color="coral"
        )
        ax.set_title(f'Style: "{style}"', fontsize=14, fontweight="bold")

# Hide the 6th (unused) subplot
axes[5].set_visible(False)

fig.suptitle("Seaborn's 5 Built-in Styles", fontsize=18, fontweight="bold", y=1.02)
plt.tight_layout()
plt.show()

# ============================================================
# Section 4 — set_theme() — The All-in-One Function
# ============================================================
# sns.set_theme() is the RECOMMENDED way to configure Seaborn.
# It sets the style, palette, font scale, and context all at once.
#
# Parameters:
#   style   : one of the 5 styles above (default "darkgrid")
#   palette : color palette name (e.g. "deep", "muted", "pastel", ...)
#   font    : font family (e.g. "sans-serif")
#   font_scale : multiplier for font sizes (default 1)
#   context : one of "paper", "notebook", "talk", "poster"
#             Controls line widths, label sizes — basically the "scale"

print("\n" + "=" * 60)
print("SECTION 4: set_theme() — The All-in-One Configuration")
print("=" * 60)
print("Demonstrating set_theme with a custom configuration...\n")

# Apply a polished theme
sns.set_theme(
    style="whitegrid",      # Clean white background with gridlines
    palette="Set2",         # A colorful categorical palette
    font_scale=1.2,         # Slightly larger fonts
    context="notebook"      # Good default sizing for Jupyter / scripts
)

plt.figure(figsize=(8, 5))
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="day", size="size")
plt.title("Demo: set_theme(style='whitegrid', palette='Set2')", fontsize=14)
plt.tight_layout()
plt.show()

# ============================================================
# Section 5 — set_context() — Scaling for Different Outputs
# ============================================================
# The 'context' parameter scales line widths, font sizes, etc.
# There are 4 contexts (from smallest to largest):
#   paper  → notebook  → talk  → poster
#
# This is extremely handy when preparing plots for different media.

print("\n" + "=" * 60)
print("SECTION 5: set_context() — Scaling for Different Outputs")
print("=" * 60)
print("Showing all 4 contexts side by side...\n")

contexts = ["paper", "notebook", "talk", "poster"]

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
axes = axes.flatten()

for idx, ctx in enumerate(contexts):
    sns.set_context(ctx)
    ax = axes[idx]
    sns.lineplot(data=tips, x="total_bill", y="tip", ax=ax, color="steelblue")
    ax.set_title(f'Context: "{ctx}"', fontweight="bold")

fig.suptitle("Seaborn's 4 Contexts — Scaling Comparison",
             fontsize=18, fontweight="bold")
plt.tight_layout()
plt.show()

# Reset to default
sns.set_context("notebook")

# ============================================================
# Section 6 — set_palette() — Color Palettes
# ============================================================
# Seaborn has many built-in palettes:
#   Categorical : deep, muted, pastel, bright, dark, colorblind
#   Sequential  : Blues, Greens, Reds, YlOrRd, viridis, rocket, mako, ...
#   Diverging   : coolwarm, vlag, icefire, ...
#
# You can also create custom palettes with sns.color_palette().

print("\n" + "=" * 60)
print("SECTION 6: Color Palettes")
print("=" * 60)
print("Showing several built-in categorical palettes...\n")

palette_names = ["deep", "muted", "pastel", "bright", "dark", "colorblind"]

fig, axes = plt.subplots(3, 2, figsize=(14, 12))
axes = axes.flatten()

for idx, pal_name in enumerate(palette_names):
    ax = axes[idx]
    sns.set_palette(pal_name)
    sns.barplot(data=tips, x="day", y="total_bill", hue="sex", ax=ax)
    ax.set_title(f'Palette: "{pal_name}"', fontsize=13, fontweight="bold")
    ax.legend(title="Sex", fontsize=9)

fig.suptitle("Seaborn's 6 Categorical Palettes",
             fontsize=18, fontweight="bold")
plt.tight_layout()
plt.show()

# Reset palette
sns.set_palette("deep")

# ============================================================
# Section 7 — Customizing Figure Size
# ============================================================
# There are multiple ways to control figure size:
#   1. plt.figure(figsize=(width, height))  — before the plot
#   2. fig, ax = plt.subplots(figsize=(...)) — when creating subplots
#   3. Some Seaborn functions have a height / aspect parameter
#      (e.g., sns.catplot, sns.relplot, sns.displot)

print("\n" + "=" * 60)
print("SECTION 7: Customizing Figure Size")
print("=" * 60)
print("Creating a wide figure (12×4) and a tall figure (5×8)...\n")

# Wide figure
plt.figure(figsize=(12, 4))
sns.histplot(data=tips, x="total_bill", bins=25, kde=True, color="darkorange")
plt.title("Wide Figure (12 × 4)", fontsize=14)
plt.tight_layout()
plt.show()

# Tall figure
plt.figure(figsize=(5, 8))
sns.boxplot(data=tips, y="total_bill", x="day", palette="coolwarm")
plt.title("Tall Figure (5 × 8)", fontsize=14)
plt.tight_layout()
plt.show()

# ============================================================
# Section 8 — Matplotlib vs Seaborn Comparison
# ============================================================
# Below we create the SAME scatter plot using pure Matplotlib on the
# left and Seaborn on the right.  Notice how Seaborn:
#   • Automatically adds a legend for the 'hue' variable
#   • Uses a nicer default color palette
#   • Requires far less code for the same result

print("\n" + "=" * 60)
print("SECTION 8: Matplotlib vs Seaborn — Side by Side")
print("=" * 60)
print("Generating comparison figure...\n")

sns.set_theme(style="whitegrid", palette="deep", context="notebook")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# --- Left: Pure Matplotlib ---
colors_map = {"Sun": "C0", "Sat": "C1", "Thur": "C2", "Fri": "C3"}
for day_name in tips["day"].unique():
    subset = tips[tips["day"] == day_name]
    ax1.scatter(
        subset["total_bill"], subset["tip"],
        label=day_name,
        alpha=0.7, edgecolors="white", linewidth=0.5
    )
ax1.set_xlabel("Total Bill ($)")
ax1.set_ylabel("Tip ($)")
ax1.set_title("Pure Matplotlib", fontsize=14, fontweight="bold")
ax1.legend(title="Day")
ax1.grid(True, linestyle="--", alpha=0.5)

# --- Right: Seaborn (one line!) ---
sns.scatterplot(
    data=tips, x="total_bill", y="tip",
    hue="day", alpha=0.7, edgecolor="white", linewidth=0.5,
    ax=ax2
)
ax2.set_xlabel("Total Bill ($)")
ax2.set_ylabel("Tip ($)")
ax2.set_title("Seaborn (one function call!)", fontsize=14, fontweight="bold")

fig.suptitle("Matplotlib vs Seaborn — Same Plot, Less Code",
             fontsize=16, fontweight="bold", y=1.02)
plt.tight_layout()
plt.show()

print("\n✅  All Section 1-8 demos complete!")
print("    Key takeaway: Seaborn = Matplotlib + beautiful defaults + less code.")


# ============================================================
# Section 9 — Quick Demo: A Beautiful Plot in 3 Lines
# ============================================================
print("\n" + "=" * 60)
print("SECTION 9: Quick Demo — A Beautiful Plot in 3 Lines")
print("=" * 60)

sns.set_theme(style="ticks", palette="muted")
plt.figure(figsize=(9, 6))
sns.violinplot(data=tips, x="day", y="total_bill", hue="sex", split=True)
plt.title("Violin Plot — Total Bill by Day & Sex", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.show()

print("\n🎉 Done! Move on to 02_lineplot.py to learn about line plots.")


# ============================================================
# Main Guard
# ============================================================
if __name__ == "__main__":
    # When this file is run directly (python 01_seaborn_intro.py),
    # all the code above executes automatically because it's at
    # module level.  The main guard here is a Python best practice
    # that lets us add any additional logic that should ONLY run
    # when the file is executed directly (not imported).
    pass
