"""
=============================================================================
  SEABORN HEATMAPS (sns.heatmap) - Complete Beginner's Guide
=============================================================================

A heatmap displays data as a color-encoded matrix. Each cell's color
represents a numeric value, making it easy to spot patterns, clusters,
and outliers in tabular data at a glance.

Common use cases:
  - Correlation matrices (which variables are related?)
  - Pivot tables (e.g., monthly passenger counts)
  - Confusion matrices in machine learning
  - Any 2D numeric data you want to visualize

Topics covered:
  1. Basic heatmap from a 2D array
  2. Correlation matrix heatmap
  3. Annotated heatmap (showing numbers in cells)
  4. Custom colormaps and diverging palettes
  5. Masking the upper triangle (for correlation matrices)
  6. Linewidths, vmin, vmax, and center
  7. Flights dataset pivot table heatmap
  8. Customizing the color bar with cbar_kws

Datasets used: 'flights', 'iris', 'penguins', custom data
=============================================================================
"""

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ====================================================================
#  SETUP: Configure Seaborn and Load Datasets
# ====================================================================

sns.set_theme(style="white", font_scale=1.0)

# Load the flights dataset — monthly airline passenger numbers (1949-1960)
# Columns: year, month, passengers
flights = sns.load_dataset("flights")

# Load iris for correlation example
iris = sns.load_dataset("iris")

# Load penguins for another correlation example
penguins = sns.load_dataset("penguins")

print("Flights dataset shape:", flights.shape)
print("Flights columns:", list(flights.columns))
print()
print("Iris dataset shape:", iris.shape)
print()


def example_1_basic_heatmap():
    """
    EXAMPLE 1: Basic Heatmap from a 2D Array
    -------------------------------------------
    The simplest heatmap — pass any 2D array or DataFrame.
    Seaborn colors each cell by its numeric value.
    A color bar on the right shows the value-to-color mapping.
    """
    print("=" * 60)
    print("EXAMPLE 1: Basic Heatmap from Random Data")
    print("=" * 60)
    print("We create a 5x5 matrix of random numbers and visualize it.")
    print("Higher values appear in warmer colors, lower in cooler colors.")
    print()

    # Create reproducible random data
    np.random.seed(42)
    data = np.random.rand(5, 5)  # 5x5 matrix of values between 0 and 1

    # Create a DataFrame with labeled rows and columns for clarity
    df = pd.DataFrame(
        data,
        index=["Row A", "Row B", "Row C", "Row D", "Row E"],
        columns=["Col 1", "Col 2", "Col 3", "Col 4", "Col 5"],
    )

    plt.figure(figsize=(8, 6))
    # Basic heatmap — Seaborn handles coloring automatically
    sns.heatmap(df)
    plt.title("Basic Heatmap — Random 5x5 Data", fontsize=14, pad=15)
    plt.tight_layout()
    plt.show()


def example_2_correlation_matrix():
    """
    EXAMPLE 2: Correlation Matrix Heatmap
    ----------------------------------------
    One of the MOST common uses of heatmaps in data science!
    A correlation matrix shows how strongly each pair of variables
    is linearly related:
      - +1.0 = perfect positive correlation
      -  0.0 = no linear relationship
      - -1.0 = perfect negative correlation

    We compute the correlation matrix with df.corr() and pass it
    directly to sns.heatmap().
    """
    print("=" * 60)
    print("EXAMPLE 2: Correlation Matrix — Iris Dataset")
    print("=" * 60)
    print("Correlation values range from -1 (inverse) to +1 (direct).")
    print("Petal length and petal width are highly correlated (+0.96).")
    print()

    # Compute the Pearson correlation matrix (only numeric columns)
    # .corr() returns a symmetric DataFrame where each cell [i,j]
    # is the correlation between column i and column j
    corr_matrix = iris.select_dtypes(include=[np.number]).corr()

    print("Correlation matrix:")
    print(corr_matrix.round(2))
    print()

    plt.figure(figsize=(8, 6))
    sns.heatmap(
        corr_matrix,
        annot=True,          # Show correlation values in each cell
        fmt=".2f",           # Format: 2 decimal places
        cmap="coolwarm",     # Diverging colormap: blue (neg) → red (pos)
        square=True,         # Make cells square-shaped
    )
    plt.title("Iris Feature Correlations", fontsize=14, pad=15)
    plt.tight_layout()
    plt.show()


def example_3_annotated_heatmap():
    """
    EXAMPLE 3: Annotated Heatmap with Custom Formatting
    -----------------------------------------------------
    annot=True writes the numeric value inside each cell.
    You can control the format with 'fmt':
      - '.2f'  → 2 decimal places (e.g., 0.87)
      - '.1f'  → 1 decimal place  (e.g., 0.9)
      - 'd'    → integer          (e.g., 1)
      - '.0%'  → percentage       (e.g., 87%)

    You can also pass annot_kws to style the text (size, color, etc.).
    """
    print("=" * 60)
    print("EXAMPLE 3: Annotated Heatmap — Penguins Correlation")
    print("=" * 60)
    print("Showing penguins correlation with large, bold annotations.")
    print()

    # Drop non-numeric columns and NaN rows
    penguins_numeric = penguins.select_dtypes(include=[np.number]).dropna()
    corr = penguins_numeric.corr()

    plt.figure(figsize=(9, 7))
    sns.heatmap(
        corr,
        annot=True,              # Show values in cells
        fmt=".2f",               # Two decimal places
        annot_kws={
            "size": 12,          # Font size of the annotations
            "fontweight": "bold",
        },
        cmap="RdYlBu_r",        # Red-Yellow-Blue reversed (diverging)
        linewidths=2,            # White lines between cells
        linecolor="white",       # Color of the grid lines
        square=True,
    )
    plt.title("Penguins — Annotated Correlation Heatmap", fontsize=14, pad=15)
    plt.tight_layout()
    plt.show()


def example_4_custom_colormaps():
    """
    EXAMPLE 4: Custom Colormaps and Diverging Palettes
    ----------------------------------------------------
    Seaborn/matplotlib offer MANY colormaps. Choosing the right one
    matters for readability and interpretation.

    Common choices:
      Sequential (low→high):  'viridis', 'magma', 'YlOrRd', 'Blues'
      Diverging (neg↔pos):    'coolwarm', 'RdBu', 'RdYlGn', 'PiYG'
      Qualitative:            'Set2', 'Pastel1' (for categories, not heatmaps)

    Use 'center' to set the midpoint of a diverging colormap.
    Use 'vmin'/'vmax' to clamp the color range.
    """
    print("=" * 60)
    print("EXAMPLE 4: Different Colormaps Side by Side")
    print("=" * 60)
    print("Showing the same data with 3 different colormaps:")
    print("  (a) 'viridis'  — sequential, perceptually uniform")
    print("  (b) 'magma'    — sequential, dark-to-light")
    print("  (c) 'YlGnBu'   — sequential, yellow-green-blue")
    print()

    np.random.seed(0)
    data = np.random.randn(6, 6)  # Random data with positive and negative values

    colormaps = ["viridis", "magma", "YlGnBu"]

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    for ax, cmap in zip(axes, colormaps):
        sns.heatmap(
            data,
            ax=ax,
            cmap=cmap,
            annot=True,
            fmt=".1f",
            center=0,       # Center the colormap at 0
            square=True,
        )
        ax.set_title(f"cmap='{cmap}'", fontsize=12)

    fig.suptitle("Comparing Colormaps", fontsize=14, y=1.02)
    plt.tight_layout()
    plt.show()


def example_5_masking_triangle():
    """
    EXAMPLE 5: Masking the Upper Triangle
    ----------------------------------------
    Since a correlation matrix is symmetric (corr[i,j] == corr[j,i]),
    the upper-right triangle is redundant. We can mask it to create
    a cleaner, more professional-looking heatmap.

    Steps:
      1. Create a boolean mask with np.triu (upper triangle = True)
      2. Pass mask=mask to sns.heatmap()
      3. Masked cells are left blank (white)
    """
    print("=" * 60)
    print("EXAMPLE 5: Masked Upper Triangle")
    print("=" * 60)
    print("We mask the upper triangle of the correlation matrix.")
    print("This removes redundant information and looks cleaner.")
    print()

    corr = iris.select_dtypes(include=[np.number]).corr()

    # np.triu_indices_from creates indices for the upper triangle
    # np.ones_like creates a matrix of True values with the same shape
    # np.triu converts it to upper-triangular (True above diagonal, False below)
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # You can also include or exclude the diagonal:
    # mask = np.triu(np.ones_like(corr, dtype=bool), k=1)  # excludes diagonal

    plt.figure(figsize=(8, 6))
    sns.heatmap(
        corr,
        mask=mask,               # Hide the upper triangle
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,                # Center the diverging colormap at 0
        square=True,
        linewidths=1,
        linecolor="white",
        cbar_kws={
            "shrink": 0.8,       # Make the color bar 80% of plot height
            "label": "Correlation",  # Label for the color bar
        },
    )
    plt.title("Masked Correlation Heatmap — Iris", fontsize=14, pad=15)
    plt.tight_layout()
    plt.show()


def example_6_vmin_vmax_center():
    """
    EXAMPLE 6: Controlling Color Range with vmin, vmax, and center
    ----------------------------------------------------------------
    By default, the colormap spans from the minimum to maximum value
    in your data. You can override this:

      - vmin: set the minimum value for the colormap
      - vmax: set the maximum value for the colormap
      - center: set the value that maps to the center color

    This is useful when you want consistent coloring across multiple
    plots, or when you want to ensure 0 is always the midpoint.
    """
    print("=" * 60)
    print("EXAMPLE 6: vmin, vmax, and center")
    print("=" * 60)
    print("We create data ranging from -3 to +5, then:")
    print("  - Set vmin=-5, vmax=5 for symmetric color range")
    print("  - Set center=0 so white = zero")
    print()

    np.random.seed(7)
    data = np.random.randn(5, 7) * 2  # Values roughly between -4 and +4

    fig, axes = plt.subplots(1, 2, figsize=(15, 5))

    # Left: Default color range (auto min/max)
    sns.heatmap(
        data, ax=axes[0],
        annot=True, fmt=".1f",
        cmap="RdBu_r",
    )
    axes[0].set_title("Default Range (auto vmin/vmax)", fontsize=12)

    # Right: Fixed symmetric range with center=0
    sns.heatmap(
        data, ax=axes[1],
        annot=True, fmt=".1f",
        cmap="RdBu_r",
        vmin=-5, vmax=5,     # Symmetric range
        center=0,            # White = 0
    )
    axes[1].set_title("Fixed Range (vmin=-5, vmax=5, center=0)", fontsize=12)

    plt.suptitle("Effect of vmin, vmax, and center", fontsize=14, y=1.02)
    plt.tight_layout()
    plt.show()


def example_7_flights_pivot():
    """
    EXAMPLE 7: Flights Dataset — Pivot Table Heatmap
    ---------------------------------------------------
    The classic 'flights' dataset records monthly airline passengers.
    We pivot it so rows=months, columns=years, values=passengers.
    The heatmap then beautifully shows seasonal and yearly trends.
    """
    print("=" * 60)
    print("EXAMPLE 7: Flights Pivot Table Heatmap")
    print("=" * 60)
    print("The flights dataset has 144 rows (12 months × 12 years).")
    print("We pivot it into a 12×12 matrix for the heatmap.")
    print("Notice the clear seasonal pattern (summer peaks) and the")
    print("year-over-year growth trend (darker colors to the right).")
    print()

    # Pivot: rows=month, columns=year, values=passengers
    flights_pivot = flights.pivot_table(
        index="month",       # Row labels
        columns="year",      # Column labels
        values="passengers", # Cell values
    )

    print("Pivot table shape:", flights_pivot.shape)
    print()

    plt.figure(figsize=(12, 7))
    sns.heatmap(
        flights_pivot,
        annot=True,           # Show passenger counts in each cell
        fmt="d",              # Integer format (no decimals)
        cmap="YlOrRd",        # Yellow → Orange → Red (sequential)
        linewidths=0.5,       # Thin lines between cells
        linecolor="white",
        cbar_kws={
            "label": "Number of Passengers",  # Color bar label
            "orientation": "vertical",        # Vertical color bar
        },
    )
    plt.title("Airline Passengers per Month (1949–1960)", fontsize=14, pad=15)
    plt.ylabel("Month")
    plt.xlabel("Year")
    plt.tight_layout()
    plt.show()


def example_8_cbar_kws():
    """
    EXAMPLE 8: Customizing the Color Bar with cbar_kws
    -----------------------------------------------------
    The color bar (legend showing value-to-color mapping) can be
    customized extensively with 'cbar_kws' — a dictionary of keyword
    arguments passed to matplotlib's colorbar.

    Common cbar_kws options:
      - 'shrink':      fraction of axes height (default 1.0)
      - 'aspect':      ratio of long to short dimension
      - 'label':       text label for the color bar
      - 'orientation': 'vertical' or 'horizontal'
      - 'ticks':       specific tick values to show
      - 'pad':         spacing between plot and color bar
    """
    print("=" * 60)
    print("EXAMPLE 8: Color Bar Customization")
    print("=" * 60)
    print("We customize the color bar with cbar_kws:")
    print("  - Custom label, shrink, and ticks")
    print()

    corr = iris.select_dtypes(include=[np.number]).corr()
    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)

    plt.figure(figsize=(9, 7))
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".2f",
        cmap="PiYG",               # Pink-Yellow-Green diverging
        center=0,
        square=True,
        linewidths=1.5,
        linecolor="white",
        cbar_kws={
            "shrink": 0.75,        # 75% of plot height
            "label": "Pearson Correlation",
            "ticks": [-1, -0.5, 0, 0.5, 1],  # Specific tick marks
            "pad": 0.02,           # Padding between plot and color bar
        },
    )
    plt.title("Correlation Heatmap with Custom Color Bar", fontsize=14, pad=15)
    plt.tight_layout()
    plt.show()


# ====================================================================
#  MAIN EXECUTION BLOCK
# ====================================================================

if __name__ == "__main__":
    print()
    print("*" * 60)
    print("  SEABORN HEATMAPS — Complete Tutorial")
    print("  Running 8 examples with detailed explanations")
    print("*" * 60)
    print()

    example_1_basic_heatmap()
    example_2_correlation_matrix()
    example_3_annotated_heatmap()
    example_4_custom_colormaps()
    example_5_masking_triangle()
    example_6_vmin_vmax_center()
    example_7_flights_pivot()
    example_8_cbar_kws()

    print()
    print("=" * 60)
    print("  ALL HEATMAP EXAMPLES COMPLETE!")
    print("=" * 60)
    print()
    print("KEY TAKEAWAYS:")
    print("  1. sns.heatmap() visualizes 2D data as a color matrix")
    print("  2. Correlation matrices are the #1 use case in data science")
    print("  3. annot=True shows values in cells; fmt controls formatting")
    print("  4. Choose colormaps carefully: sequential for counts,")
    print("     diverging for correlations")
    print("  5. Mask the upper triangle for cleaner correlation plots")
    print("  6. vmin/vmax/center control the color range")
    print("  7. cbar_kws customizes the color bar legend")
    print()
