"""
08_violinplot.py — Violin Plots with Seaborn
==============================================

A violin plot combines:
  • a box plot (summary statistics) — drawn inside the violin
  • a KDE (kernel density estimate) — the mirrored "blob" shape

The wider the violin at a given value, the more data points are
concentrated there.  This gives you a much richer picture of the
distribution than a box plot alone.

Key concepts covered:
  1. Basic violin plot
  2. The 'inner' parameter — box, quartile, point, stick
  3. Split violin plot (comparing two hue levels side-by-side)
  4. The 'bw_adjust' parameter — smoothing bandwidth
  5. The 'cut' parameter — how far the KDE extends beyond data
  6. Violin plot vs Box plot — side-by-side comparison
  7. Using 'hue' for multi-group violins

Datasets used:
  • tips — restaurant tipping data
  • iris — flower measurement data (sepal/petal length & width)
"""

import seaborn as sns
import matplotlib.pyplot as plt

# ====================================================================
# Load datasets
# ====================================================================
tips = sns.load_dataset("tips")
iris = sns.load_dataset("iris")


def example_1_basic_violin():
    """
    EXAMPLE 1 — Basic Violin Plot
    -------------------------------
    The default violin plot shows:
      • KDE shape (the blob)
      • A mini box plot inside (white dot = median)
    """
    print("\n🎻 Example 1: Basic Violin Plot")
    print("   Each 'violin' represents the distribution of tip amounts")
    print("   for a given day.  The fatter the violin, the more data.\n")

    plt.figure(figsize=(9, 5))

    sns.violinplot(data=tips, x="day", y="tip", palette="Set2")

    plt.title("Tip Amount by Day — Violin Plot", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Tip ($)")
    plt.tight_layout()
    plt.show()


def example_2_inner_parameter():
    """
    EXAMPLE 2 — The 'inner' Parameter
    ------------------------------------
    The 'inner' parameter controls what is drawn INSIDE the violin:

    • "box"      → mini box plot with whiskers (default)
    • "quartile" → horizontal lines at Q1, median, Q3
    • "point"    → individual data points (scatter)
    • "stick"    → thin lines for every observation
    • None       → empty violin (KDE only)

    Choosing the right inner representation depends on your audience:
    - "box" is familiar and compact
    - "quartile" highlights the three key percentiles
    - "point"/"stick" show every observation (best for small n)
    """
    print("\n🎻 Example 2: The 'inner' Parameter")
    print("   Five panels showing the same data with different inner")
    print('   styles: "box", "quartile", "point", "stick", and None.\n')

    inner_options = ["box", "quartile", "point", "stick", None]
    fig, axes = plt.subplots(1, 5, figsize=(20, 5), sharey=True)

    for ax, inner in zip(axes, inner_options):
        sns.violinplot(
            data=tips, x="time", y="total_bill",
            inner=inner, palette="muted", ax=ax
        )
        label = f'"{inner}"' if inner else "None"
        ax.set_title(f"inner = {label}", fontsize=12)
        ax.set_xlabel("Meal Time")
        if ax != axes[0]:
            ax.set_ylabel("")  # only label the leftmost y-axis

    fig.suptitle("Effect of the 'inner' Parameter", fontsize=15, y=1.02)
    plt.tight_layout()
    plt.show()


def example_3_split_violin():
    """
    EXAMPLE 3 — Split Violin Plot
    --------------------------------
    When your 'hue' variable has exactly TWO levels, you can set
    split=True to draw half a violin for each level, mirrored on
    opposite sides.  This makes direct comparison much easier.

    Requirement: the 'hue' column must have exactly 2 unique values.
    """
    print("\n🎻 Example 3: Split Violin Plot")
    print("   Each violin is split in half: one side for smokers,")
    print("   the other for non-smokers.\n")

    plt.figure(figsize=(9, 5))

    sns.violinplot(
        data=tips, x="day", y="total_bill",
        hue="sex",        # sex has 2 levels: Male / Female
        split=True,        # ← split each violin in two halves
        inner="quartile",  # show Q1, median, Q3 lines
        palette={"Male": "#457B9D", "Female": "#E63946"}
    )

    plt.title("Split Violin — Total Bill by Day & Sex", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Total Bill ($)")
    plt.legend(title="Sex")
    plt.tight_layout()
    plt.show()


def example_4_bw_adjust_and_cut():
    """
    EXAMPLE 4 — 'bw_adjust' and 'cut' Parameters
    ------------------------------------------------
    bw_adjust  (float, default 1):
        Multiplier for the KDE bandwidth.
        • < 1 → less smoothing (captures more detail / more jagged)
        • > 1 → more smoothing (smoother / might blur features)

    cut  (float, default 2):
        How far (in bandwidth units) the KDE extends past the
        extreme data points.
        • 0  → KDE is clipped exactly at min/max of the data
        • >0 → KDE "tail" extends beyond the data range

    Experiment with both to see how they affect the visual.
    """
    print("\n🎻 Example 4: bw_adjust and cut Parameters")
    print("   Top row: varying bw_adjust (0.3, 1.0, 2.0)")
    print("   Bottom row: varying cut (0, 1, 3)\n")

    fig, axes = plt.subplots(2, 3, figsize=(16, 10), sharey=True)

    # --- Top row: bw_adjust ---
    bw_values = [0.3, 1.0, 2.0]
    for ax, bw in zip(axes[0], bw_values):
        sns.violinplot(
            data=tips, x="time", y="total_bill",
            bw_adjust=bw, color="#2A9D8F", inner="quartile", ax=ax
        )
        ax.set_title(f"bw_adjust = {bw}", fontsize=12)
        ax.set_xlabel("Meal Time")

    # --- Bottom row: cut ---
    cut_values = [0, 1, 3]
    for ax, c in zip(axes[1], cut_values):
        sns.violinplot(
            data=tips, x="time", y="total_bill",
            cut=c, color="#E9C46A", inner="quartile", ax=ax
        )
        ax.set_title(f"cut = {c}", fontsize=12)
        ax.set_xlabel("Meal Time")

    fig.suptitle("Smoothing (bw_adjust) and Extension (cut)", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_5_violin_vs_box():
    """
    EXAMPLE 5 — Violin Plot vs Box Plot (Side-by-Side Comparison)
    ---------------------------------------------------------------
    Place a box plot and a violin plot next to each other on the
    SAME data so you can appreciate what extra information the
    violin provides.

    Key difference:
      • Box plot → five-number summary only (min, Q1, med, Q3, max).
      • Violin   → full estimated density shape.

    A bimodal distribution will look like a *single* box in a box
    plot but will clearly show two bumps in a violin plot.
    """
    print("\n🎻 Example 5: Violin Plot vs Box Plot")
    print("   The iris dataset's petal_length is multimodal for some")
    print("   species — violins reveal this; box plots cannot.\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)

    # --- Left: Box plot ---
    sns.boxplot(
        data=iris, x="species", y="petal_length",
        palette="pastel", ax=axes[0]
    )
    axes[0].set_title("Box Plot", fontsize=13)
    axes[0].set_xlabel("Species")
    axes[0].set_ylabel("Petal Length (cm)")

    # --- Right: Violin plot ---
    sns.violinplot(
        data=iris, x="species", y="petal_length",
        palette="pastel", inner="box", ax=axes[1]
    )
    axes[1].set_title("Violin Plot", fontsize=13)
    axes[1].set_xlabel("Species")
    axes[1].set_ylabel("")

    fig.suptitle(
        "Violin vs Box — Same Data, Different Stories",
        fontsize=15
    )
    plt.tight_layout()
    plt.show()

    print("   💡 Notice: the violin for 'virginica' shows a slight")
    print("   second bump that the box plot completely hides.\n")


def example_6_hue_multi_group():
    """
    EXAMPLE 6 — Multi-Group Violins with 'hue' (Iris Dataset)
    ------------------------------------------------------------
    You can use 'hue' without split=True to get separate side-by-side
    violins for each hue level within each x-category.

    Here we use the iris dataset, melted to long form, to compare
    all four measurements across the three species in a single plot.
    """
    print("\n🎻 Example 6: Multi-Group Violins Using Hue (Iris)")
    print("   We melt the iris dataset so each measurement becomes a")
    print("   row, then use 'hue' to colour by species.\n")

    # Melt iris from wide to long format:
    #   species | variable        | value
    #   setosa  | sepal_length    | 5.1
    #   ...
    iris_long = iris.melt(
        id_vars="species",
        var_name="measurement",
        value_name="cm"
    )

    plt.figure(figsize=(12, 6))

    sns.violinplot(
        data=iris_long,
        x="measurement", y="cm", hue="species",
        palette="Set2", inner="quartile"
    )

    plt.title("Iris Measurements by Species — Violin Plot", fontsize=14)
    plt.xlabel("Measurement")
    plt.ylabel("Centimetres")
    plt.legend(title="Species", loc="upper right")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.show()


# ====================================================================
# Main entry point
# ====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print(" SEABORN VIOLINPLOT — Violin Plot Tutorial")
    print("=" * 60)
    print()
    print("Datasets loaded:")
    print(f"  • tips : {tips.shape[0]} rows × {tips.shape[1]} cols")
    print(f"  • iris : {iris.shape[0]} rows × {iris.shape[1]} cols")

    # Run all six examples
    example_1_basic_violin()
    example_2_inner_parameter()
    example_3_split_violin()
    example_4_bw_adjust_and_cut()
    example_5_violin_vs_box()
    example_6_hue_multi_group()

    print("\n✅ All violinplot examples complete!")
    print("   Next file → 09_stripplot.py")
