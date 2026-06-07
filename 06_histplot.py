"""
06_histplot.py — Histograms and Distribution Plots with Seaborn
================================================================

This file teaches you how to visualize the *distribution* of numerical data
using histograms and kernel-density estimates (KDE).

Key concepts covered:
  1. Basic histogram with sns.histplot()
  2. Adding a KDE (smooth curve) overlay
  3. Controlling the number of bins
  4. The 'stat' parameter — count, density, probability
  5. Using 'hue' to compare multiple distributions
  6. Cumulative histograms
  7. Bivariate (2-D) histograms
  8. sns.displot() vs sns.histplot() — when to use which

Datasets used:
  • penguins  — body measurements of three penguin species
  • tips      — restaurant tipping data
"""

import seaborn as sns
import matplotlib.pyplot as plt

# ====================================================================
# Load datasets once so every example can reuse them
# ====================================================================
# 'penguins' contains columns like species, island, bill_length_mm,
# bill_depth_mm, flipper_length_mm, body_mass_g, and sex.
penguins = sns.load_dataset("penguins")

# 'tips' contains columns like total_bill, tip, sex, smoker, day,
# time, and size (party size).
tips = sns.load_dataset("tips")


def example_1_basic_histogram():
    """
    EXAMPLE 1 — Basic Histogram
    ----------------------------
    A histogram divides the range of values into equal-width *bins*
    and draws a bar whose height shows how many data points fall in
    each bin.  This is the simplest way to see the "shape" of your
    data (symmetric? skewed? multimodal?).
    """
    print("\n📊 Example 1: Basic Histogram")
    print("   We plot the distribution of penguin flipper lengths.")
    print("   Each bar represents a range (bin) of lengths and its")
    print("   height tells us how many penguins fall in that range.\n")

    plt.figure(figsize=(8, 5))

    # sns.histplot() needs at minimum 'data' and 'x' (or 'y').
    # 'x' → vertical bars;  'y' → horizontal bars.
    sns.histplot(data=penguins, x="flipper_length_mm")

    plt.title("Distribution of Penguin Flipper Lengths", fontsize=14)
    plt.xlabel("Flipper Length (mm)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()


def example_2_kde_overlay():
    """
    EXAMPLE 2 — Histogram with KDE Overlay
    ----------------------------------------
    KDE (Kernel Density Estimate) draws a smooth curve that estimates
    the underlying probability distribution.  Overlaying it on the
    histogram helps you see the overall trend without being distracted
    by the jaggedness of individual bars.

    Set  kde=True  to add the curve on top of the histogram.
    """
    print("\n📊 Example 2: Histogram + KDE Overlay")
    print("   The smooth curve (KDE) shows the estimated probability")
    print("   density.  The y-axis automatically switches to 'density'")
    print("   so the histogram bars and the curve share the same scale.\n")

    plt.figure(figsize=(8, 5))

    # kde=True adds the smooth density curve on top.
    # When kde=True the stat is automatically set to "density" so the
    # histogram bars and the KDE curve share the same y-axis scale.
    sns.histplot(data=tips, x="total_bill", kde=True, color="coral")

    plt.title("Total Bill Distribution with KDE Curve", fontsize=14)
    plt.xlabel("Total Bill ($)")
    plt.ylabel("Density")
    plt.tight_layout()
    plt.show()


def example_3_bins_parameter():
    """
    EXAMPLE 3 — Controlling the Number of Bins
    --------------------------------------------
    Too few bins → you lose detail.
    Too many bins → the histogram looks noisy.

    You can pass an integer (number of bins) or a string strategy
    like "auto", "fd" (Freedman-Diaconis), or "sturges".
    """
    print("\n📊 Example 3: Effect of the 'bins' Parameter")
    print("   We draw the SAME data with 10, 30, and 50 bins so you")
    print("   can see how bin count changes the visual story.\n")

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    bin_counts = [10, 30, 50]
    colors = ["#5B8FB9", "#B6EADA", "#F4A261"]

    for ax, n_bins, color in zip(axes, bin_counts, colors):
        sns.histplot(
            data=penguins, x="body_mass_g",
            bins=n_bins, color=color, edgecolor="white", ax=ax
        )
        ax.set_title(f"bins = {n_bins}", fontsize=13)
        ax.set_xlabel("Body Mass (g)")
        ax.set_ylabel("Count")

    fig.suptitle("How the 'bins' Parameter Changes the Histogram",
                 fontsize=15, y=1.02)
    plt.tight_layout()
    plt.show()


def example_4_stat_parameter():
    """
    EXAMPLE 4 — The 'stat' Parameter (count, density, probability)
    ----------------------------------------------------------------
    By default the y-axis shows raw *counts*.  You can change this:

    • stat="count"       → raw frequency  (default)
    • stat="density"     → area under all bars sums to 1
    • stat="probability" → bar heights sum to 1
    • stat="percent"     → bar heights sum to 100

    Choosing the right stat makes comparisons between groups fair
    even when group sizes differ.
    """
    print("\n📊 Example 4: stat = count / density / probability / percent")
    print("   Same data, four different y-axis meanings.\n")

    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    stats = ["count", "density", "probability", "percent"]
    palette = ["#264653", "#2A9D8F", "#E9C46A", "#E76F51"]

    for ax, stat, color in zip(axes.flat, stats, palette):
        sns.histplot(
            data=tips, x="total_bill",
            stat=stat, color=color, edgecolor="white", ax=ax
        )
        ax.set_title(f'stat = "{stat}"', fontsize=13)
        ax.set_xlabel("Total Bill ($)")
        ax.set_ylabel(stat.capitalize())

    fig.suptitle("Understanding the 'stat' Parameter", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_5_hue_multiple_distributions():
    """
    EXAMPLE 5 — Comparing Distributions with 'hue'
    -------------------------------------------------
    Pass a categorical column to 'hue' and Seaborn will draw
    separate, color-coded histograms for each category.

    Tip: use  multiple="stack"  or  multiple="dodge"  to avoid
    overlapping bars.
    """
    print("\n📊 Example 5: Multiple Distributions Using 'hue'")
    print("   We compare bill-depth distributions across three")
    print("   penguin species using stacked and layered views.\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # --- Left panel: layered (default) ---
    sns.histplot(
        data=penguins, x="bill_depth_mm", hue="species",
        kde=True, ax=axes[0]
    )
    axes[0].set_title("Layered (default)", fontsize=13)
    axes[0].set_xlabel("Bill Depth (mm)")

    # --- Right panel: stacked ---
    sns.histplot(
        data=penguins, x="bill_depth_mm", hue="species",
        multiple="stack", palette="Set2", ax=axes[1]
    )
    axes[1].set_title('multiple="stack"', fontsize=13)
    axes[1].set_xlabel("Bill Depth (mm)")

    fig.suptitle("Comparing Distributions with 'hue'", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_6_cumulative_histogram():
    """
    EXAMPLE 6 — Cumulative Histogram
    ----------------------------------
    A cumulative histogram shows how the total accumulates as you
    move from left to right.  The last bar always reaches the total
    count (or 1.0 if stat="density" / "probability").

    This is useful for answering questions like:
      "What percentage of tips are below $5?"
    """
    print("\n📊 Example 6: Cumulative Histogram")
    print("   The bars grow monotonically — each bar includes all")
    print("   observations up to that point.\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Regular histogram for reference
    sns.histplot(
        data=tips, x="tip", stat="probability",
        color="#457B9D", edgecolor="white", ax=axes[0]
    )
    axes[0].set_title("Regular Histogram (probability)", fontsize=13)

    # Cumulative version
    sns.histplot(
        data=tips, x="tip", stat="probability",
        cumulative=True, color="#E63946", edgecolor="white", ax=axes[1]
    )
    axes[1].set_title("Cumulative Histogram (probability)", fontsize=13)

    fig.suptitle("Regular vs Cumulative Histogram", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_7_bivariate_histogram():
    """
    EXAMPLE 7 — Bivariate (2-D) Histogram
    ----------------------------------------
    When you pass BOTH 'x' and 'y', Seaborn creates a 2-D histogram
    rendered as a heatmap.  Darker cells mean more observations in
    that (x, y) region.

    This is great for spotting clusters or correlations between two
    continuous variables.
    """
    print("\n📊 Example 7: Bivariate (2-D) Histogram")
    print("   Each cell of the heatmap represents a 2-D bin.")
    print("   Color intensity = number of observations.\n")

    plt.figure(figsize=(8, 6))

    # Passing both x and y creates a 2-D histogram (heatmap).
    sns.histplot(
        data=penguins,
        x="bill_length_mm", y="bill_depth_mm",
        bins=25,          # 25 bins along each axis
        cbar=True,        # show a color bar legend
        cmap="YlGnBu"     # a nice sequential colormap
    )

    plt.title("Bivariate Histogram: Bill Length vs Depth", fontsize=14)
    plt.xlabel("Bill Length (mm)")
    plt.ylabel("Bill Depth (mm)")
    plt.tight_layout()
    plt.show()


def example_8_displot_vs_histplot():
    """
    EXAMPLE 8 — sns.displot() vs sns.histplot()
    ----------------------------------------------
    Both draw histograms, but they differ structurally:

    histplot()  → an *axes-level* function.
        • Draws on a single Matplotlib Axes.
        • You pass  ax=  to place it in a subplot grid you made.

    displot()   → a *figure-level* function.
        • Creates its own Figure + FacetGrid automatically.
        • Supports  col=  and  row=  to facet by category.
        • Cannot be embedded into your own subplot grid.

    Rule of thumb:
        Need facets?  → displot()
        Need full Matplotlib control? → histplot()
    """
    print("\n📊 Example 8: displot() vs histplot()")
    print("   displot() is figure-level — it creates its own figure")
    print("   and can facet across columns/rows automatically.")
    print("   histplot() is axes-level — it draws on an existing Axes.\n")

    # displot with col= creates one subplot per species automatically.
    g = sns.displot(
        data=penguins,
        x="flipper_length_mm",
        hue="sex",
        col="species",         # one column per species → faceted view
        kind="hist",           # "hist" is the default; "kde" and "ecdf" also work
        kde=True,
        height=4, aspect=1.1
    )
    g.figure.suptitle("displot() — Faceted by Species", fontsize=15, y=1.03)
    plt.tight_layout()
    plt.show()

    print("   💡 Tip: displot supports kind='hist', 'kde', and 'ecdf'.")
    print("   It's perfect when you want automatic faceting!\n")


# ====================================================================
# Main entry point
# ====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print(" SEABORN HISTPLOT — Histogram & Distribution Visualizations")
    print("=" * 60)
    print()
    print("Datasets loaded:")
    print(f"  • penguins : {penguins.shape[0]} rows × {penguins.shape[1]} cols")
    print(f"  • tips     : {tips.shape[0]} rows × {tips.shape[1]} cols")

    # Run all eight examples in order
    example_1_basic_histogram()
    example_2_kde_overlay()
    example_3_bins_parameter()
    example_4_stat_parameter()
    example_5_hue_multiple_distributions()
    example_6_cumulative_histogram()
    example_7_bivariate_histogram()
    example_8_displot_vs_histplot()

    print("\n✅ All histplot examples complete!")
    print("   Next file → 07_boxplot.py")
