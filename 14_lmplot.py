"""
=============================================================================
  SEABORN lmplot (sns.lmplot) - Complete Beginner's Guide
=============================================================================

lmplot is a FIGURE-LEVEL function that combines regplot with FacetGrid.
It creates regression plots split across multiple panels (facets) based
on categorical variables.

KEY DIFFERENCE: regplot vs lmplot
  - sns.regplot()  → Axes-level: draws on a SINGLE matplotlib Axes
  - sns.lmplot()   → Figure-level: creates its OWN figure with facets

Use regplot when you want to add a regression to an existing subplot.
Use lmplot when you want to compare regressions across groups/panels.

Topics covered:
  1. lmplot vs regplot comparison
  2. Using 'col' for column-based faceting
  3. Using 'row' for row-based faceting
  4. Using 'hue' for grouped regressions
  5. Combining hue + col for rich comparisons
  6. col_wrap for wrapping columns
  7. Controlling aspect and height
  8. Customizing with scatter_kws

Datasets used: 'tips', 'exercise'
=============================================================================
"""

import seaborn as sns
import matplotlib.pyplot as plt

# ====================================================================
#  SETUP: Configure Seaborn and Load Datasets
# ====================================================================

sns.set_theme(style="whitegrid", font_scale=1.0)

# Load the tips dataset — restaurant tipping data
tips = sns.load_dataset("tips")

# Load the exercise dataset — pulse rate during exercise
# Columns: id, diet, pulse, time, kind
exercise = sns.load_dataset("exercise")

print("Tips dataset shape:", tips.shape)
print("Tips columns:", list(tips.columns))
print()
print("Exercise dataset shape:", exercise.shape)
print("Exercise columns:", list(exercise.columns))
print("Exercise 'time' values:", list(exercise["time"].unique()))
print("Exercise 'kind' values:", list(exercise["kind"].unique()))
print("Exercise 'diet' values:", list(exercise["diet"].unique()))
print()


def example_1_lmplot_vs_regplot():
    """
    EXAMPLE 1: lmplot vs regplot — What's the Difference?
    --------------------------------------------------------
    Both draw regression plots, but they work at different levels:

    sns.regplot() — AXES-level
      - Draws on a specific Axes (subplot)
      - You create the figure yourself
      - Use when embedding in custom subplot layouts
      - Returns a matplotlib Axes object

    sns.lmplot() — FIGURE-level
      - Creates its own Figure + FacetGrid
      - Supports col, row, hue for faceting
      - You DON'T create the figure yourself
      - Returns a FacetGrid object
    """
    print("=" * 60)
    print("EXAMPLE 1: lmplot vs regplot Comparison")
    print("=" * 60)
    print("Both produce regression plots, but lmplot creates its own figure")
    print("and supports faceting (col, row), while regplot draws on")
    print("an existing Axes that you provide.")
    print()

    # --- regplot: Axes-level (you create the figure) ---
    print("  1a. regplot (axes-level):")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.regplot(data=tips, x="total_bill", y="tip", ax=ax)
    ax.set_title("regplot — Axes-level (you control the figure)", fontsize=13)
    plt.tight_layout()
    plt.show()

    # --- lmplot: Figure-level (creates its own figure) ---
    print("  1b. lmplot (figure-level):")
    g = sns.lmplot(data=tips, x="total_bill", y="tip", height=5, aspect=1.3)
    g.figure.suptitle("lmplot — Figure-level (creates its own figure)", y=1.02)
    plt.tight_layout()
    plt.show()


def example_2_col_faceting():
    """
    EXAMPLE 2: Column Faceting with 'col'
    ----------------------------------------
    The 'col' parameter creates separate panels (columns) for each
    unique value of a categorical variable.

    This lets you compare regression patterns across groups side by side.
    For example: is the bill-tip relationship different for smokers vs non-smokers?
    """
    print("=" * 60)
    print("EXAMPLE 2: Column Faceting (col='smoker')")
    print("=" * 60)
    print("Splitting the regression by smoker status.")
    print("Each panel shows a separate regression for that group.")
    print("This reveals if smokers tip differently than non-smokers.")
    print()

    # col='smoker' creates 2 panels: one for "Yes", one for "No"
    g = sns.lmplot(
        data=tips,
        x="total_bill",
        y="tip",
        col="smoker",         # One column per smoker status
        height=5,
        aspect=1.0,
    )

    g.figure.suptitle("Regression by Smoker Status", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_3_row_faceting():
    """
    EXAMPLE 3: Row Faceting with 'row'
    -------------------------------------
    The 'row' parameter creates separate panels arranged vertically.
    You can also combine 'row' and 'col' for a grid of panels.
    """
    print("=" * 60)
    print("EXAMPLE 3: Row Faceting (row='time')")
    print("=" * 60)
    print("Splitting the regression by meal time (Lunch vs Dinner).")
    print("Panels are stacked vertically, one per time of day.")
    print()

    # row='time' creates 2 rows: one for Lunch, one for Dinner
    g = sns.lmplot(
        data=tips,
        x="total_bill",
        y="tip",
        row="time",           # One row per meal time
        height=4,
        aspect=1.5,
    )

    g.figure.suptitle("Regression by Meal Time", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_4_hue_parameter():
    """
    EXAMPLE 4: Grouped Regressions with 'hue'
    --------------------------------------------
    The 'hue' parameter plots multiple regression lines on the SAME
    panel, colored by a categorical variable.

    Unlike 'col' (which splits into separate panels), 'hue' overlays
    multiple regressions on one set of axes for direct comparison.
    """
    print("=" * 60)
    print("EXAMPLE 4: hue='sex' — Regressions by Gender")
    print("=" * 60)
    print("Both male and female regression lines on the same plot.")
    print("This makes it easy to compare slopes and intercepts.")
    print()

    # hue='sex' plots 2 regression lines on the same axes
    g = sns.lmplot(
        data=tips,
        x="total_bill",
        y="tip",
        hue="sex",            # Color-code by gender
        height=6,
        aspect=1.2,
        markers=["o", "x"],   # Different markers per group
        palette="Set1",        # Vivid color palette
    )

    g.figure.suptitle("Tip vs Bill — Male vs Female", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_5_hue_and_col():
    """
    EXAMPLE 5: Combining hue + col for Rich Comparisons
    ------------------------------------------------------
    You can use BOTH hue and col simultaneously!

    - col splits into separate panels
    - hue overlays multiple regressions within each panel

    This creates a powerful 2-dimensional comparison grid.
    Example: col='smoker' × hue='sex' gives you:
      Panel 1 (Non-smoker): Male vs Female regression
      Panel 2 (Smoker):     Male vs Female regression
    """
    print("=" * 60)
    print("EXAMPLE 5: hue + col Combined")
    print("=" * 60)
    print("col='smoker' creates 2 panels.")
    print("hue='sex' overlays 2 regression lines per panel.")
    print("Result: 4 regressions total (2 panels × 2 groups).")
    print()

    g = sns.lmplot(
        data=tips,
        x="total_bill",
        y="tip",
        hue="sex",            # Color by gender within each panel
        col="smoker",         # Separate panel per smoker status
        height=5,
        aspect=1.0,
        palette="husl",
    )

    g.figure.suptitle("Regression: Gender × Smoker Status", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_6_col_wrap():
    """
    EXAMPLE 6: Using col_wrap for Many Panels
    --------------------------------------------
    When a categorical variable has many levels, the panels would
    stretch horizontally off-screen. 'col_wrap' wraps them into
    multiple rows.

    col_wrap=N means: put at most N panels per row, then wrap.
    """
    print("=" * 60)
    print("EXAMPLE 6: col_wrap with Tips (day of week)")
    print("=" * 60)
    print("'day' has 4 levels (Thur, Fri, Sat, Sun).")
    print("col_wrap=2 puts 2 panels per row → a 2×2 grid.")
    print()

    g = sns.lmplot(
        data=tips,
        x="total_bill",
        y="tip",
        col="day",            # One panel per day of the week
        col_wrap=2,           # Max 2 panels per row
        height=4,
        aspect=1.2,
    )

    g.figure.suptitle("Regression by Day of Week", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_7_exercise_dataset():
    """
    EXAMPLE 7: Exercise Dataset — Faceted Regression
    ---------------------------------------------------
    The exercise dataset has pulse rate measurements during different
    types of exercise (rest, walking, running) at different time points
    (1 min, 15 min, 30 min) for different diets (no fat, low fat).

    We'll use lmplot to explore how pulse varies across these factors.
    """
    print("=" * 60)
    print("EXAMPLE 7: Exercise Dataset — Pulse by Time and Kind")
    print("=" * 60)
    print("Examining how pulse rate changes with time for different")
    print("exercise types, split by diet.")
    print()

    # Convert 'time' to numeric for regression
    # time values are: '1 min', '15 min', '30 min'
    exercise_numeric = exercise.copy()
    time_map = {"1 min": 1, "15 min": 15, "30 min": 30}
    exercise_numeric["time_min"] = exercise_numeric["time"].map(time_map)

    g = sns.lmplot(
        data=exercise_numeric,
        x="time_min",
        y="pulse",
        hue="kind",           # Color by exercise type
        col="diet",           # Split by diet type
        height=5,
        aspect=1.0,
        markers=["o", "s", "D"],
        palette="dark",
        scatter_kws={"alpha": 0.7, "s": 50},
    )

    g.set_axis_labels("Time (minutes)", "Pulse Rate")
    g.figure.suptitle("Pulse Rate by Exercise Type and Diet", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_8_aspect_height_scatter_kws():
    """
    EXAMPLE 8: Controlling Size and Scatter Appearance
    -----------------------------------------------------
    lmplot uses 'height' and 'aspect' instead of figsize:
      - height: height of EACH facet (panel) in inches
      - aspect: width = height × aspect

    scatter_kws passes kwargs to the underlying scatter plot call,
    giving you full control over point styling.
    """
    print("=" * 60)
    print("EXAMPLE 8: Height, Aspect, and scatter_kws")
    print("=" * 60)
    print("Demonstrating size control and scatter customization:")
    print("  - height=6, aspect=1.5 makes each panel 6×9 inches")
    print("  - scatter_kws styles the individual data points")
    print()

    g = sns.lmplot(
        data=tips,
        x="total_bill",
        y="tip",
        hue="day",
        col="time",
        height=5,                # Each panel is 5 inches tall
        aspect=1.3,              # Width = 5 × 1.3 = 6.5 inches
        palette="bright",
        markers=["o", "^", "s", "D"],
        scatter_kws={
            "alpha": 0.7,        # Semi-transparent points
            "s": 50,             # Marker size
            "edgecolor": "gray", # Gray edges for visibility
            "linewidth": 0.5,
        },
    )

    # Add custom axis labels (applied to all facets)
    g.set_axis_labels("Total Bill ($)", "Tip ($)")

    g.figure.suptitle(
        "Tips by Day — Lunch vs Dinner",
        y=1.02, fontsize=14
    )
    plt.tight_layout()
    plt.show()


# ====================================================================
#  MAIN EXECUTION BLOCK
# ====================================================================

if __name__ == "__main__":
    print()
    print("*" * 60)
    print("  SEABORN lmplot — Complete Tutorial")
    print("  Running 8 examples with detailed explanations")
    print("*" * 60)
    print()

    example_1_lmplot_vs_regplot()
    example_2_col_faceting()
    example_3_row_faceting()
    example_4_hue_parameter()
    example_5_hue_and_col()
    example_6_col_wrap()
    example_7_exercise_dataset()
    example_8_aspect_height_scatter_kws()

    print()
    print("=" * 60)
    print("  ALL lmplot EXAMPLES COMPLETE!")
    print("=" * 60)
    print()
    print("KEY TAKEAWAYS:")
    print("  1. lmplot = regplot + FacetGrid (figure-level)")
    print("  2. regplot draws on existing Axes; lmplot creates its own figure")
    print("  3. 'col' creates side-by-side panels")
    print("  4. 'row' creates stacked panels")
    print("  5. 'hue' overlays multiple regressions on the same panel")
    print("  6. Combine col + hue for powerful multi-factor analysis")
    print("  7. 'col_wrap' wraps many panels into rows")
    print("  8. 'height' and 'aspect' control panel dimensions")
    print()
