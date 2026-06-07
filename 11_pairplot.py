"""
=============================================================================
  SEABORN PAIR PLOTS (sns.pairplot) - Complete Beginner's Guide
=============================================================================

This file covers pair plots — one of Seaborn's most powerful tools for
exploring relationships between MULTIPLE numeric variables at once.

A pair plot creates a grid of scatter plots for every pair of numeric
columns in your DataFrame, with distribution plots along the diagonal.
It's like getting dozens of plots with a single line of code!

Topics covered:
  1. Basic pair plot with the iris dataset
  2. Using 'hue' to color by a categorical variable
  3. Selecting specific variables with 'vars'
  4. Corner plot (lower triangle only)
  5. Changing plot 'kind' (scatter, kde, hist, reg)
  6. Changing diagonal plot type with 'diag_kind'
  7. Custom markers per group
  8. Customizing scatter appearance with 'plot_kws'
  9. Pair plot with the penguins dataset

Datasets used: 'iris', 'penguins'
=============================================================================
"""

import seaborn as sns
import matplotlib.pyplot as plt

# ====================================================================
#  SETUP: Configure Seaborn and Load Datasets
# ====================================================================

# Set a clean visual style for all plots
sns.set_theme(style="ticks", font_scale=1.0)

# Load the classic Iris dataset — 150 samples of 3 iris species
# Columns: sepal_length, sepal_width, petal_length, petal_width, species
iris = sns.load_dataset("iris")

# Load the Palmer Penguins dataset — measurements of 3 penguin species
# Columns: species, island, bill_length_mm, bill_depth_mm,
#           flipper_length_mm, body_mass_g, sex
penguins = sns.load_dataset("penguins")

print("Iris dataset shape:", iris.shape)
print("Iris columns:", list(iris.columns))
print()
print("Penguins dataset shape:", penguins.shape)
print("Penguins columns:", list(penguins.columns))
print()


def example_1_basic_pairplot():
    """
    EXAMPLE 1: Basic Pair Plot
    --------------------------
    The simplest pair plot — just pass a DataFrame.
    Seaborn automatically picks all numeric columns and creates:
      - Scatter plots for every pair of columns (off-diagonal)
      - Histograms for each column (along the diagonal)
    """
    print("=" * 60)
    print("EXAMPLE 1: Basic Pair Plot (Iris Dataset)")
    print("=" * 60)
    print("sns.pairplot(iris) creates a grid where:")
    print("  - Each row and column represents a numeric variable")
    print("  - Off-diagonal cells show scatter plots (x vs y)")
    print("  - Diagonal cells show the distribution of that variable")
    print()

    # Create the pair plot — this returns a PairGrid object
    # The grid will be 4x4 because iris has 4 numeric columns
    g = sns.pairplot(iris)

    # Add a main title using the underlying matplotlib figure
    g.figure.suptitle("Basic Pair Plot — Iris Dataset", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_2_hue_grouping():
    """
    EXAMPLE 2: Using 'hue' to Color by Category
    ---------------------------------------------
    The 'hue' parameter colors each point by a categorical variable.
    This reveals how different groups cluster in the feature space.
    Each group gets a different color and its own distribution curve
    on the diagonal.
    """
    print("=" * 60)
    print("EXAMPLE 2: Pair Plot with hue='species'")
    print("=" * 60)
    print("Adding hue='species' colors each point by its iris species.")
    print("This shows us that setosa is clearly separable from the others,")
    print("while versicolor and virginica overlap in some features.")
    print()

    # Adding hue='species' colors each observation by its species
    # The legend is automatically added
    g = sns.pairplot(iris, hue="species")

    g.figure.suptitle("Pair Plot with Hue Grouping", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_3_select_variables():
    """
    EXAMPLE 3: Selecting Specific Variables with 'vars'
    ----------------------------------------------------
    If your DataFrame has many columns, you might not want ALL of them.
    Use 'vars' to specify exactly which columns to include in the grid.
    This makes the plot smaller and more focused.
    """
    print("=" * 60)
    print("EXAMPLE 3: Selecting Variables with 'vars'")
    print("=" * 60)
    print("Instead of plotting all 4 features, we pick just 2:")
    print("  'sepal_length' and 'petal_length'")
    print("This creates a smaller 2x2 grid that's easier to read.")
    print()

    # Only plot sepal_length vs petal_length (a 2x2 grid)
    g = sns.pairplot(
        iris,
        hue="species",
        vars=["sepal_length", "petal_length"],  # Only these 2 columns
    )

    g.figure.suptitle("Pair Plot — Selected Variables Only", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_4_corner_plot():
    """
    EXAMPLE 4: Corner Plot (Lower Triangle Only)
    ----------------------------------------------
    A regular pair plot is symmetric — the upper-right and lower-left
    halves show the same information (just with x and y swapped).
    Setting corner=True removes the redundant upper triangle, giving
    you a cleaner "corner" plot that's popular in scientific papers.
    """
    print("=" * 60)
    print("EXAMPLE 4: Corner Plot")
    print("=" * 60)
    print("corner=True removes the redundant upper triangle.")
    print("The diagonal still shows distributions.")
    print("This is popular in astronomy and physics papers.")
    print()

    # corner=True removes the upper triangle (it's redundant)
    g = sns.pairplot(
        iris,
        hue="species",
        corner=True,  # Only show lower triangle + diagonal
    )

    g.figure.suptitle("Corner Plot — No Redundant Upper Triangle", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_5_kind_parameter():
    """
    EXAMPLE 5: Changing the Plot Kind
    -----------------------------------
    The 'kind' parameter controls what appears in the OFF-DIAGONAL cells.
    Options:
      - 'scatter' (default) — scatter plots
      - 'kde'     — 2D kernel density estimate (contour lines)
      - 'hist'    — 2D histograms (heatmap-style)
      - 'reg'     — scatter plot with a regression line

    The 'diag_kind' parameter controls the DIAGONAL cells:
      - 'auto' (default) — auto-selects based on hue
      - 'hist' — histogram
      - 'kde'  — density curve
      - None   — leave diagonal blank
    """
    print("=" * 60)
    print("EXAMPLE 5: Different 'kind' Options")
    print("=" * 60)
    print("We'll show 3 different pair plots with different 'kind' values:")
    print("  (a) kind='kde'  — 2D density contours instead of scatter")
    print("  (b) kind='reg'  — scatter with regression lines")
    print("  (c) kind='hist' — 2D histograms")
    print()

    # --- 5a: KDE (Kernel Density Estimate) ---
    # Shows smooth 2D density contours — great for seeing data density
    print("  Plotting 5a: kind='kde' ...")
    g = sns.pairplot(
        iris,
        hue="species",
        kind="kde",         # 2D KDE contours off-diagonal
        diag_kind="kde",    # 1D KDE curves on diagonal
    )
    g.figure.suptitle("Pair Plot — kind='kde'", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()

    # --- 5b: Regression ---
    # Adds a linear regression line to each scatter plot
    print("  Plotting 5b: kind='reg' ...")
    g = sns.pairplot(
        iris,
        hue="species",
        kind="reg",         # Scatter + regression line off-diagonal
        diag_kind="hist",   # Histograms on diagonal
    )
    g.figure.suptitle("Pair Plot — kind='reg'", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()

    # --- 5c: 2D Histograms ---
    print("  Plotting 5c: kind='hist' ...")
    g = sns.pairplot(
        iris,
        kind="hist",        # 2D histogram off-diagonal
        diag_kind="hist",   # 1D histogram on diagonal
    )
    g.figure.suptitle("Pair Plot — kind='hist' (no hue)", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_6_custom_markers():
    """
    EXAMPLE 6: Custom Markers per Group
    -------------------------------------
    When using 'hue', you can assign a different marker shape to each
    group. This is especially helpful for colorblind-friendly plots,
    since groups are distinguished by BOTH color and shape.
    """
    print("=" * 60)
    print("EXAMPLE 6: Custom Markers per Group")
    print("=" * 60)
    print("Each species gets a unique marker shape:")
    print("  setosa='o' (circle), versicolor='s' (square), virginica='D' (diamond)")
    print("This helps distinguish groups even in black-and-white prints.")
    print()

    # markers takes a list — one marker per hue level (alphabetical order)
    # Iris species in alphabetical order: setosa, versicolor, virginica
    g = sns.pairplot(
        iris,
        hue="species",
        markers=["o", "s", "D"],  # circle, square, diamond
        palette="husl",           # Use the HUSL color palette
    )

    g.figure.suptitle("Custom Markers per Species", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_7_plot_kws():
    """
    EXAMPLE 7: Customizing Scatter Appearance with plot_kws
    ---------------------------------------------------------
    'plot_kws' is a dictionary of keyword arguments passed directly
    to the underlying matplotlib scatter call. You can control:
      - alpha (transparency)
      - s (marker size)
      - edgecolor (outline color)
      - linewidth (outline width)
    """
    print("=" * 60)
    print("EXAMPLE 7: Customizing with plot_kws and diag_kws")
    print("=" * 60)
    print("plot_kws controls the scatter plot appearance:")
    print("  - alpha=0.6 makes points semi-transparent")
    print("  - s=40 sets marker size")
    print("  - edgecolor='white' adds a white outline for clarity")
    print()

    g = sns.pairplot(
        iris,
        hue="species",
        plot_kws={
            "alpha": 0.6,            # Semi-transparent points
            "s": 40,                  # Marker size
            "edgecolor": "white",     # White outline around each point
            "linewidth": 0.5,         # Outline thickness
        },
        diag_kws={
            "alpha": 0.5,            # Semi-transparent diagonal plots
            "linewidth": 2,           # Thicker KDE lines on diagonal
        },
        diag_kind="kde",             # Use KDE on the diagonal
    )

    g.figure.suptitle("Customized Scatter Appearance", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_8_penguins_pairplot():
    """
    EXAMPLE 8: Pair Plot with the Penguins Dataset
    -------------------------------------------------
    The Palmer Penguins dataset is a modern alternative to iris.
    We'll create a polished pair plot that combines several
    techniques from the previous examples.
    """
    print("=" * 60)
    print("EXAMPLE 8: Penguins Dataset — Polished Pair Plot")
    print("=" * 60)
    print("Using the penguins dataset with:")
    print("  - hue='species' for color grouping")
    print("  - vars to select 3 measurements")
    print("  - Custom markers and plot_kws")
    print("  - corner=True for a clean layout")
    print()

    # Drop rows with missing values (penguins has some NaNs)
    penguins_clean = penguins.dropna()

    g = sns.pairplot(
        penguins_clean,
        hue="species",
        vars=["bill_length_mm", "bill_depth_mm", "flipper_length_mm"],
        corner=True,
        markers=["o", "s", "^"],     # circle, square, triangle
        palette="Set2",              # A pleasant qualitative palette
        plot_kws={
            "alpha": 0.7,
            "s": 30,
            "edgecolor": "gray",
            "linewidth": 0.3,
        },
        diag_kind="kde",
    )

    g.figure.suptitle(
        "Palmer Penguins — Bill & Flipper Measurements",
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
    print("  SEABORN PAIR PLOTS — Complete Tutorial")
    print("  Running 8 examples with detailed explanations")
    print("*" * 60)
    print()

    example_1_basic_pairplot()
    example_2_hue_grouping()
    example_3_select_variables()
    example_4_corner_plot()
    example_5_kind_parameter()
    example_6_custom_markers()
    example_7_plot_kws()
    example_8_penguins_pairplot()

    print()
    print("=" * 60)
    print("  ALL PAIR PLOT EXAMPLES COMPLETE!")
    print("=" * 60)
    print()
    print("KEY TAKEAWAYS:")
    print("  1. sns.pairplot() shows relationships between ALL pairs of")
    print("     numeric variables in one call — great for EDA!")
    print("  2. 'hue' adds color grouping to reveal clusters")
    print("  3. 'vars' lets you pick specific columns")
    print("  4. 'kind' changes plot type: scatter, kde, hist, reg")
    print("  5. 'corner=True' removes redundant upper triangle")
    print("  6. 'markers' and 'plot_kws' customize appearance")
    print()
