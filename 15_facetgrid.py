"""
=============================================================================
  SEABORN FacetGrid (sns.FacetGrid) - Complete Beginner's Guide
=============================================================================

FacetGrid is Seaborn's most flexible multi-plot layout tool. It creates
a grid of subplots based on categorical variables, then lets you MAP
any plotting function onto each panel.

Think of it as a template:
  1. Define the grid layout (which variable for rows, which for columns)
  2. Map a plot function onto every panel

FacetGrid is the engine behind lmplot, catplot, relplot, and displot.
Learning FacetGrid means understanding how ALL of Seaborn's figure-level
functions work under the hood.

Topics covered:
  1. Creating a basic FacetGrid
  2. Mapping plot functions with .map()
  3. Using .map_dataframe() for Seaborn functions
  4. Row and column variables together
  5. col_wrap for wrapping columns
  6. Adding legends
  7. Sharing vs independent axes
  8. Custom functions with FacetGrid
  9. FacetGrid with different plot types

Datasets used: 'tips', 'titanic'
=============================================================================
"""

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# ====================================================================
#  SETUP: Configure Seaborn and Load Datasets
# ====================================================================

sns.set_theme(style="whitegrid", font_scale=1.0)

# Load the tips dataset — restaurant tipping data
tips = sns.load_dataset("tips")

# Load the Titanic dataset — survival data for Titanic passengers
# Columns: survived, pclass, sex, age, sibsp, parch, fare, embarked,
#           class, who, adult_male, deck, embark_town, alive, alone
titanic = sns.load_dataset("titanic")

print("Tips dataset shape:", tips.shape)
print("Tips columns:", list(tips.columns))
print()
print("Titanic dataset shape:", titanic.shape)
print("Titanic columns:", list(titanic.columns))
print()


def example_1_basic_facetgrid():
    """
    EXAMPLE 1: Creating a Basic FacetGrid
    ----------------------------------------
    FacetGrid works in two steps:
      Step 1: Create the grid layout with FacetGrid(data, col=..., row=...)
      Step 2: Map a plot function onto the grid with .map() or .map_dataframe()

    The .map() method takes a MATPLOTLIB plotting function and column names.
    It automatically subsets the data for each panel and calls the function.
    """
    print("=" * 60)
    print("EXAMPLE 1: Basic FacetGrid with Histograms")
    print("=" * 60)
    print("Creating a FacetGrid with col='time' (Lunch vs Dinner).")
    print("Then mapping plt.hist onto each panel to show tip distributions.")
    print()

    # Step 1: Create the grid
    # col='time' → one panel per meal time (Lunch, Dinner)
    g = sns.FacetGrid(
        tips,
        col="time",        # One column per unique value in 'time'
        height=5,          # Height of each panel in inches
        aspect=1.2,        # Width = height × aspect
    )

    # Step 2: Map a plotting function onto each panel
    # .map() takes a function and column name(s)
    # plt.hist is called once for each panel with the appropriate data subset
    g.map(plt.hist, "total_bill", bins=15, color="steelblue", edgecolor="white")

    # Add titles and labels
    g.set_axis_labels("Total Bill ($)", "Count")
    g.set_titles("{col_name}")  # Title format: just the column value

    g.figure.suptitle("Bill Distribution: Lunch vs Dinner", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_2_map_scatter():
    """
    EXAMPLE 2: Mapping Scatter Plots with .map()
    ------------------------------------------------
    .map() works with any matplotlib function that accepts
    positional arguments for x and y data.

    plt.scatter(x, y) → g.map(plt.scatter, "x_col", "y_col")

    You can pass additional keyword arguments after the column names —
    they get forwarded to the plot function.
    """
    print("=" * 60)
    print("EXAMPLE 2: FacetGrid with Scatter Plots")
    print("=" * 60)
    print("Creating scatter plots of total_bill vs tip,")
    print("faceted by 'smoker' status.")
    print()

    g = sns.FacetGrid(
        tips,
        col="smoker",       # Split by smoker (Yes/No)
        height=5,
        aspect=1.0,
    )

    # Map scatter plot — pass kwargs for styling
    g.map(
        plt.scatter,
        "total_bill",        # x-axis column
        "tip",               # y-axis column
        alpha=0.6,           # Transparency
        s=50,                # Marker size
        color="coral",       # Point color
        edgecolor="white",   # White outline
    )

    g.set_axis_labels("Total Bill ($)", "Tip ($)")
    g.set_titles("Smoker: {col_name}")

    g.figure.suptitle("Bill vs Tip — Smoker Comparison", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_3_map_dataframe():
    """
    EXAMPLE 3: Using .map_dataframe() for Seaborn Functions
    ----------------------------------------------------------
    .map() works with matplotlib functions that take array-like data.
    .map_dataframe() works with Seaborn/pandas functions that take
    a DataFrame and column name strings.

    Use .map_dataframe() when you want to use Seaborn plot functions
    like sns.scatterplot, sns.histplot, sns.kdeplot, etc.

    The difference:
      .map(func, "col1", "col2")          → func(data["col1"], data["col2"])
      .map_dataframe(func, x="col1", y="col2") → func(data=subset_df, x="col1", y="col2")
    """
    print("=" * 60)
    print("EXAMPLE 3: map_dataframe with sns.scatterplot")
    print("=" * 60)
    print("Using .map_dataframe() to call sns.scatterplot.")
    print("This gives us access to Seaborn's advanced features like")
    print("hue, size, and style within each facet panel.")
    print()

    g = sns.FacetGrid(
        tips,
        col="time",         # Facet by meal time
        height=5,
        aspect=1.2,
    )

    # map_dataframe passes the subset DataFrame to the function
    g.map_dataframe(
        sns.scatterplot,
        x="total_bill",
        y="tip",
        hue="sex",           # Color by sex WITHIN each panel
        style="sex",         # Different marker per sex
        alpha=0.7,
        s=60,
    )

    g.set_axis_labels("Total Bill ($)", "Tip ($)")
    g.set_titles("{col_name}")
    g.add_legend()           # Add the legend for hue/style

    g.figure.suptitle("Tips by Gender and Meal Time", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_4_row_and_col():
    """
    EXAMPLE 4: Row AND Column Variables (2D Grid)
    ------------------------------------------------
    You can use BOTH row and col to create a 2D grid of panels.
    This is incredibly powerful for exploring interactions between
    two categorical variables.

    Example: row='sex' × col='smoker' creates a 2×2 grid:
      [Female, Non-smoker]  [Female, Smoker]
      [Male,   Non-smoker]  [Male,   Smoker]
    """
    print("=" * 60)
    print("EXAMPLE 4: 2D Grid with row='sex' and col='smoker'")
    print("=" * 60)
    print("Creating a 2×2 grid: rows=sex, columns=smoker.")
    print("Each panel shows the histogram for that specific group.")
    print()

    g = sns.FacetGrid(
        tips,
        row="sex",          # Rows: one per gender
        col="smoker",       # Columns: one per smoker status
        height=4,
        aspect=1.2,
        margin_titles=True, # Put row labels on the right margin
    )

    g.map(plt.hist, "total_bill", bins=15, color="teal", edgecolor="white", alpha=0.7)

    g.set_axis_labels("Total Bill ($)", "Count")
    g.set_titles(row_template="{row_name}", col_template="{col_name}")

    g.figure.suptitle(
        "Bill Distributions: Gender × Smoker Status",
        y=1.02, fontsize=14
    )
    plt.tight_layout()
    plt.show()


def example_5_col_wrap():
    """
    EXAMPLE 5: col_wrap for Wrapping Many Panels
    ------------------------------------------------
    When your faceting variable has many levels, the panels stretch
    horizontally. 'col_wrap' limits the number of panels per row
    and wraps the rest to the next line.

    NOTE: col_wrap cannot be used together with 'row'.
    """
    print("=" * 60)
    print("EXAMPLE 5: col_wrap with 'day' (4 levels)")
    print("=" * 60)
    print("'day' has 4 values (Thur, Fri, Sat, Sun).")
    print("col_wrap=2 arranges them in a 2×2 layout.")
    print()

    g = sns.FacetGrid(
        tips,
        col="day",          # 4 panels (one per day)
        col_wrap=2,         # Wrap after 2 columns → 2×2 grid
        height=4,
        aspect=1.2,
    )

    # Map a KDE (density) plot
    g.map_dataframe(sns.kdeplot, x="total_bill", fill=True, alpha=0.5, color="purple")

    g.set_axis_labels("Total Bill ($)", "Density")
    g.set_titles("{col_name}")

    g.figure.suptitle("Bill Distribution by Day of Week", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def example_6_sharing_axes():
    """
    EXAMPLE 6: Sharing vs Independent Axes
    -----------------------------------------
    By default, FacetGrid shares both x and y axes across all panels,
    so you can directly compare values across facets.

    You can change this with:
      - sharex=True/False — share the x-axis range
      - sharey=True/False — share the y-axis range

    Independent axes let each panel zoom to its own data range,
    which is useful when groups have very different scales.
    """
    print("=" * 60)
    print("EXAMPLE 6: Shared vs Independent Axes")
    print("=" * 60)
    print("Comparing shared (default) vs independent y-axes.")
    print("Shared: same y-range for all panels (easy comparison).")
    print("Independent: each panel uses its own range (shows detail).")
    print()

    # --- Shared axes (default) ---
    print("  6a. Shared axes (default):")
    g = sns.FacetGrid(tips, col="day", col_wrap=2, height=4)
    g.map(plt.hist, "tip", bins=10, color="steelblue", edgecolor="white")
    g.set_titles("{col_name}")
    g.figure.suptitle("Shared Y-Axis (default)", y=1.02, fontsize=13)
    plt.tight_layout()
    plt.show()

    # --- Independent y-axes ---
    print("  6b. Independent y-axes (sharey=False):")
    g = sns.FacetGrid(tips, col="day", col_wrap=2, height=4, sharey=False)
    g.map(plt.hist, "tip", bins=10, color="coral", edgecolor="white")
    g.set_titles("{col_name}")
    g.figure.suptitle("Independent Y-Axes (sharey=False)", y=1.02, fontsize=13)
    plt.tight_layout()
    plt.show()


def example_7_custom_functions():
    """
    EXAMPLE 7: Custom Functions with FacetGrid
    ---------------------------------------------
    You can map ANY function onto FacetGrid, including your own!
    The function should:
      1. Accept data (positional args for .map, or data= for .map_dataframe)
      2. Plot using matplotlib/seaborn on the current Axes
      3. Not create its own figure (FacetGrid handles that)

    This makes FacetGrid incredibly extensible — you can create
    complex custom visualizations across facets.
    """
    print("=" * 60)
    print("EXAMPLE 7: Custom Function Mapped onto FacetGrid")
    print("=" * 60)
    print("We define a custom function that draws a scatter plot")
    print("with a mean annotation, then map it across day panels.")
    print()

    def scatter_with_mean(data, x, y, **kwargs):
        """Custom function: scatter plot + mean annotation."""
        ax = plt.gca()  # Get current axes (FacetGrid sets this)

        # Draw scatter
        ax.scatter(data[x], data[y], alpha=0.5, s=40, **kwargs)

        # Calculate and annotate the mean
        mean_x = data[x].mean()
        mean_y = data[y].mean()
        ax.axhline(mean_y, color="red", linestyle="--", alpha=0.5, linewidth=1)
        ax.axvline(mean_x, color="red", linestyle="--", alpha=0.5, linewidth=1)
        ax.plot(mean_x, mean_y, "r*", markersize=15, zorder=5)
        ax.annotate(
            f"Mean: ({mean_x:.1f}, {mean_y:.1f})",
            xy=(mean_x, mean_y),
            xytext=(10, 10),
            textcoords="offset points",
            fontsize=9,
            color="red",
            fontweight="bold",
        )

    g = sns.FacetGrid(
        tips,
        col="day",
        col_wrap=2,
        height=4,
        aspect=1.2,
    )

    # Map our custom function
    g.map_dataframe(scatter_with_mean, x="total_bill", y="tip", color="teal")

    g.set_axis_labels("Total Bill ($)", "Tip ($)")
    g.set_titles("{col_name}")

    g.figure.suptitle(
        "Custom Function: Scatter + Mean Marker",
        y=1.02, fontsize=14
    )
    plt.tight_layout()
    plt.show()


def example_8_titanic_facetgrid():
    """
    EXAMPLE 8: Titanic Dataset — Multi-plot FacetGrid
    ----------------------------------------------------
    Using the Titanic dataset for a more complex FacetGrid example.
    We'll create a grid showing age distributions across different
    passenger classes and survival status.
    """
    print("=" * 60)
    print("EXAMPLE 8: Titanic — Age by Class and Survival")
    print("=" * 60)
    print("Faceting by: rows=survived, columns=class.")
    print("Each panel shows the age distribution for that group.")
    print("We can quickly see that survival varied by age and class.")
    print()

    # Drop rows with missing age values
    titanic_clean = titanic.dropna(subset=["age"])

    g = sns.FacetGrid(
        titanic_clean,
        row="survived",        # Rows: 0=died, 1=survived
        col="class",           # Columns: First, Second, Third
        height=4,
        aspect=1.0,
        margin_titles=True,
    )

    # Map histplot with KDE overlay
    g.map_dataframe(
        sns.histplot,
        x="age",
        kde=True,              # Add KDE curve overlay
        color="steelblue",
        edgecolor="white",
        alpha=0.6,
    )

    g.set_axis_labels("Age", "Count")
    g.set_titles(
        row_template="Survived: {row_name}",
        col_template="{col_name} Class",
    )

    g.figure.suptitle(
        "Titanic: Age Distribution by Class & Survival",
        y=1.02, fontsize=14
    )
    plt.tight_layout()
    plt.show()


def example_9_mixed_plot_types():
    """
    EXAMPLE 9: FacetGrid with Different Plot Types
    --------------------------------------------------
    Demonstrating FacetGrid's versatility by using different
    Seaborn plot types: histplot, kdeplot, and scatterplot,
    each mapped via map_dataframe.
    """
    print("=" * 60)
    print("EXAMPLE 9: Different Plot Types on FacetGrid")
    print("=" * 60)
    print("Showing 3 different views of the tips data using FacetGrid:")
    print("  (a) Histogram (histplot)")
    print("  (b) KDE density plot")
    print("  (c) Scatter plot with hue")
    print()

    # --- 9a: Histograms faceted by day ---
    print("  9a. Histograms by day:")
    g = sns.FacetGrid(tips, col="day", col_wrap=2, height=3.5, aspect=1.2)
    g.map_dataframe(sns.histplot, x="tip", bins=12, kde=True, color="mediumpurple")
    g.set_axis_labels("Tip ($)", "Count")
    g.set_titles("{col_name}")
    g.figure.suptitle("Tip Histograms by Day", y=1.02, fontsize=13)
    plt.tight_layout()
    plt.show()

    # --- 9b: KDE plots faceted by time ---
    print("  9b. KDE plots by time:")
    g = sns.FacetGrid(tips, col="time", height=5, aspect=1.2)
    g.map_dataframe(
        sns.kdeplot,
        x="total_bill",
        hue="sex",           # Separate density for each sex
        fill=True,
        alpha=0.4,
        palette="Set1",
    )
    g.set_axis_labels("Total Bill ($)", "Density")
    g.set_titles("{col_name}")
    g.add_legend()
    g.figure.suptitle("Bill Distribution by Gender & Time", y=1.02, fontsize=13)
    plt.tight_layout()
    plt.show()

    # --- 9c: Scatter plots faceted by smoker ---
    print("  9c. Scatter plots by smoker status:")
    g = sns.FacetGrid(tips, col="smoker", hue="sex", height=5, aspect=1.0,
                      palette="dark")
    g.map_dataframe(sns.scatterplot, x="total_bill", y="tip", alpha=0.7, s=50)
    g.set_axis_labels("Total Bill ($)", "Tip ($)")
    g.set_titles("Smoker: {col_name}")
    g.add_legend()
    g.figure.suptitle("Scatter: Bill vs Tip by Gender & Smoking", y=1.02, fontsize=13)
    plt.tight_layout()
    plt.show()


# ====================================================================
#  MAIN EXECUTION BLOCK
# ====================================================================

if __name__ == "__main__":
    print()
    print("*" * 60)
    print("  SEABORN FacetGrid — Complete Tutorial")
    print("  Running 9 examples with detailed explanations")
    print("*" * 60)
    print()

    example_1_basic_facetgrid()
    example_2_map_scatter()
    example_3_map_dataframe()
    example_4_row_and_col()
    example_5_col_wrap()
    example_6_sharing_axes()
    example_7_custom_functions()
    example_8_titanic_facetgrid()
    example_9_mixed_plot_types()

    print()
    print("=" * 60)
    print("  ALL FacetGrid EXAMPLES COMPLETE!")
    print("=" * 60)
    print()
    print("KEY TAKEAWAYS:")
    print("  1. FacetGrid creates a grid of subplots from a DataFrame")
    print("  2. .map() for matplotlib functions; .map_dataframe() for Seaborn")
    print("  3. 'col' creates horizontal panels; 'row' creates vertical")
    print("  4. 'col_wrap' wraps many panels into rows")
    print("  5. 'hue' adds color grouping within each panel")
    print("  6. sharex/sharey control whether axes are linked")
    print("  7. You can map CUSTOM functions for unlimited flexibility")
    print("  8. FacetGrid powers lmplot, catplot, relplot, displot")
    print()
