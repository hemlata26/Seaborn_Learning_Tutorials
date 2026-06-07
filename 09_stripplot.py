"""
09_stripplot.py — Strip Plots with Seaborn
============================================

A strip plot draws one point per observation along a categorical axis.
Think of it as a scatter plot where one axis is categorical.

Why use a strip plot?
  • You see EVERY data point (unlike box/violin which summarise).
  • Great for small-to-medium datasets (< ~500 points per group).
  • Excellent when combined with box or violin plots to show both
    summary statistics AND individual observations.

Key concepts covered:
  1. Basic strip plot
  2. The 'jitter' parameter — spreading overlapping points
  3. Using 'hue' and 'dodge' for sub-groups
  4. Custom markers and alpha (transparency)
  5. Overlaying strip plot on a box plot
  6. Overlaying strip plot on a violin plot

Dataset used:
  • tips — restaurant tipping data
"""

import seaborn as sns
import matplotlib.pyplot as plt

# ====================================================================
# Load dataset
# ====================================================================
tips = sns.load_dataset("tips")


def example_1_basic_strip():
    """
    EXAMPLE 1 — Basic Strip Plot
    ------------------------------
    Each dot represents one observation.  Without jitter, points at
    the same value stack on top of each other (overplotting).
    """
    print("\n📍 Example 1: Basic Strip Plot")
    print("   Every dot is a restaurant bill.  Notice how points at")
    print("   similar values overlap (overplotting).\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # --- Left: NO jitter (points can overlap perfectly) ---
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        jitter=False, color="#264653", ax=axes[0]
    )
    axes[0].set_title("jitter = False (heavy overplotting)", fontsize=12)
    axes[0].set_xlabel("Day")
    axes[0].set_ylabel("Total Bill ($)")

    # --- Right: default jitter (True → 0.05 width of random noise) ---
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        jitter=True, color="#2A9D8F", ax=axes[1]
    )
    axes[1].set_title("jitter = True (default spread)", fontsize=12)
    axes[1].set_xlabel("Day")
    axes[1].set_ylabel("Total Bill ($)")

    fig.suptitle("Strip Plot — Effect of Jitter", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_2_jitter_control():
    """
    EXAMPLE 2 — Fine-Tuning Jitter
    --------------------------------
    jitter can also be a FLOAT that sets the width of the random
    horizontal spread (in category-width units).

    • jitter=0.0  → no spread (same as False)
    • jitter=0.1  → small spread
    • jitter=0.4  → large spread (points may overlap with neighbours)

    Choose a value that reduces overplotting without hiding the
    categorical structure.
    """
    print("\n📍 Example 2: Fine-Tuning the Jitter Amount")
    print("   Three panels with jitter = 0.05, 0.2, and 0.4.\n")

    fig, axes = plt.subplots(1, 3, figsize=(16, 5), sharey=True)
    jitter_vals = [0.05, 0.2, 0.4]
    colors = ["#E76F51", "#F4A261", "#E9C46A"]

    for ax, jit, col in zip(axes, jitter_vals, colors):
        sns.stripplot(
            data=tips, x="day", y="total_bill",
            jitter=jit, color=col, size=5, ax=ax
        )
        ax.set_title(f"jitter = {jit}", fontsize=12)
        ax.set_xlabel("Day")
        if ax == axes[0]:
            ax.set_ylabel("Total Bill ($)")
        else:
            ax.set_ylabel("")

    fig.suptitle("Controlling Jitter Width", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_3_hue_dodge():
    """
    EXAMPLE 3 — Using 'hue' and 'dodge'
    --------------------------------------
    'hue' colours points by a second categorical variable.
    'dodge=True' separates the hue groups horizontally so they
    don't overlap.  Without dodge, all hue levels share the same
    horizontal position.
    """
    print("\n📍 Example 3: Hue & Dodge")
    print("   We colour by 'smoker' and use dodge to separate groups.\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # --- Left: dodge = False (overlapping hue groups) ---
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        hue="smoker", dodge=False,
        palette={"Yes": "#E63946", "No": "#457B9D"},
        alpha=0.7, ax=axes[0]
    )
    axes[0].set_title("dodge = False (overlapping)", fontsize=12)
    axes[0].set_xlabel("Day")
    axes[0].set_ylabel("Total Bill ($)")

    # --- Right: dodge = True (separated hue groups) ---
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        hue="smoker", dodge=True,
        palette={"Yes": "#E63946", "No": "#457B9D"},
        alpha=0.7, ax=axes[1]
    )
    axes[1].set_title("dodge = True (separated)", fontsize=12)
    axes[1].set_xlabel("Day")
    axes[1].set_ylabel("Total Bill ($)")

    fig.suptitle("Using 'hue' and 'dodge' in Strip Plots", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_4_custom_markers_alpha():
    """
    EXAMPLE 4 — Custom Markers and Alpha (Transparency)
    ------------------------------------------------------
    You can customise:
      • marker  — marker shape (e.g., "o", "s", "D", "^", "X")
      • size    — marker size (default ~5)
      • alpha   — transparency (0 = invisible, 1 = opaque)
      • edgecolor — colour of the marker border ("gray", "white", etc.)

    Lowering alpha is essential when you have many overlapping points.
    """
    print("\n📍 Example 4: Custom Markers & Alpha")
    print("   We use diamond markers, a low alpha, and edge colours.\n")

    plt.figure(figsize=(9, 5))

    sns.stripplot(
        data=tips, x="day", y="tip",
        hue="sex",
        marker="D",           # diamond shaped markers
        size=7,               # slightly larger
        alpha=0.5,            # semi-transparent to reveal overlap
        edgecolor="gray",     # subtle border on each point
        linewidth=0.5,        # border thickness
        palette={"Male": "#1D3557", "Female": "#E63946"},
        dodge=True
    )

    plt.title("Custom Markers & Transparency", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Tip ($)")
    plt.legend(title="Sex")
    plt.tight_layout()
    plt.show()


def example_5_overlay_on_boxplot():
    """
    EXAMPLE 5 — Strip Plot Overlaid on a Box Plot
    ------------------------------------------------
    This is a VERY popular technique:  draw a box plot for the
    summary statistics, then overlay a strip plot so every
    individual observation is visible on top.

    Steps:
      1. Draw sns.boxplot() first (it goes to the background).
      2. Draw sns.stripplot() second (on the same Axes).
      3. Use alpha < 1 and a dark colour for the strip points.
      4. Set the box plot colours light so points stand out.

    This combination gives you the best of both worlds.
    """
    print("\n📍 Example 5: Strip Plot + Box Plot Overlay")
    print("   The boxes summarise; the dots show every data point.\n")

    plt.figure(figsize=(9, 6))

    # Step 1: Draw box plot with light, transparent fill
    sns.boxplot(
        data=tips, x="day", y="total_bill",
        color="lightblue",       # uniform light colour
        width=0.5,
        fliersize=0              # hide box-plot outlier markers (strip shows them)
    )

    # Step 2: Overlay strip plot with dark, semi-transparent points
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        color="#264653",         # dark colour for visibility
        alpha=0.45,              # let overlapping points blend
        jitter=True,
        size=4
    )

    plt.title("Box Plot + Strip Plot Overlay", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Total Bill ($)")
    plt.tight_layout()
    plt.show()

    print("   💡 Tip: Set fliersize=0 on the boxplot to avoid")
    print("   duplicate outlier markers from the strip layer.\n")


def example_6_overlay_on_violinplot():
    """
    EXAMPLE 6 — Strip Plot Overlaid on a Violin Plot
    ---------------------------------------------------
    Same idea as Example 5, but using a violin plot underneath.
    The violin shows the density shape; the strip shows individual
    points.

    Best practice:
      • Set inner=None on the violin so it's just the KDE shape.
      • Use a subtle colour or high alpha for the violin.
      • Draw the strip on top with small, dark points.
    """
    print("\n📍 Example 6: Strip Plot + Violin Plot Overlay")
    print("   The violin shows density shape; the dots show every point.\n")

    plt.figure(figsize=(9, 6))

    # Step 1: Violin plot with empty interior (inner=None)
    sns.violinplot(
        data=tips, x="day", y="total_bill",
        inner=None,               # no box or quartile lines inside
        color="#ADB5BD",          # neutral grey
        saturation=0.4            # light fill
    )

    # Step 2: Strip plot on top
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        color="#E63946",          # striking red
        alpha=0.5,
        jitter=True,
        size=3.5
    )

    plt.title("Violin Plot + Strip Plot Overlay", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Total Bill ($)")
    plt.tight_layout()
    plt.show()


# ====================================================================
# Main entry point
# ====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print(" SEABORN STRIPPLOT — Strip Plot Tutorial")
    print("=" * 60)
    print()
    print("Dataset loaded:")
    print(f"  • tips : {tips.shape[0]} rows × {tips.shape[1]} cols")

    # Run all six examples
    example_1_basic_strip()
    example_2_jitter_control()
    example_3_hue_dodge()
    example_4_custom_markers_alpha()
    example_5_overlay_on_boxplot()
    example_6_overlay_on_violinplot()

    print("\n✅ All stripplot examples complete!")
    print("   Next file → 10_swarmplot.py")
