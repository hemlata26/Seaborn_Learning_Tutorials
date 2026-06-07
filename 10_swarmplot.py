"""
10_swarmplot.py — Swarm Plots with Seaborn
============================================

A swarm plot is like a strip plot, but with one crucial difference:
points are adjusted so they NEVER overlap.  Each dot is nudged
horizontally just enough to avoid sitting on top of another dot.

This means:
  ✅ You see every single data point — no hiding behind others.
  ✅ The "width" of the swarm at any value hints at the local density
     (similar to a violin plot but with discrete points).
  ⚠️ It becomes slow / impractical for large datasets (> ~500 points
     per category) because the algorithm has to place every point.

Key concepts covered:
  1. Basic swarm plot
  2. Swarm plot vs Strip plot — visual comparison
  3. Using 'hue' for sub-group colouring
  4. 'dodge' parameter — separating hue groups
  5. The 'size' parameter and marker customisation
  6. Overlaying swarm on box / violin plots
  7. Limitations with large datasets

Datasets used:
  • tips — restaurant tipping data
  • iris — classic flower measurement data
"""

import seaborn as sns
import matplotlib.pyplot as plt
import warnings

# ====================================================================
# Load datasets
# ====================================================================
tips = sns.load_dataset("tips")
iris = sns.load_dataset("iris")


def example_1_basic_swarm():
    """
    EXAMPLE 1 — Basic Swarm Plot
    ------------------------------
    Every dot is one observation.  Dots are pushed apart horizontally
    so you can see each one, even if they have similar y-values.
    """
    print("\n🐝 Example 1: Basic Swarm Plot")
    print("   Each dot is a dining party.  The wider the swarm at a")
    print("   given tip value, the more parties left that amount.\n")

    plt.figure(figsize=(9, 5))

    sns.swarmplot(data=tips, x="day", y="tip", palette="Set2")

    plt.title("Tip Amount by Day — Swarm Plot", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Tip ($)")
    plt.tight_layout()
    plt.show()


def example_2_swarm_vs_strip():
    """
    EXAMPLE 2 — Swarm Plot vs Strip Plot
    ---------------------------------------
    Place them side by side to appreciate the difference:

    Strip plot:
      • Random jitter → some points still overlap.
      • Faster to render.

    Swarm plot:
      • Algorithm prevents ALL overlap → every point visible.
      • Slower for large datasets.
      • Swarm width mirrors the distribution density.
    """
    print("\n🐝 Example 2: Swarm Plot vs Strip Plot")
    print("   Same data, two techniques.  Notice how the swarm avoids")
    print("   ALL overlap while the strip has some points on top of")
    print("   each other.\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)

    # --- Left: Strip plot ---
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        jitter=True, color="#457B9D", alpha=0.6,
        size=5, ax=axes[0]
    )
    axes[0].set_title("Strip Plot (random jitter)", fontsize=13)
    axes[0].set_xlabel("Day")
    axes[0].set_ylabel("Total Bill ($)")

    # --- Right: Swarm plot ---
    sns.swarmplot(
        data=tips, x="day", y="total_bill",
        color="#E63946", size=5, ax=axes[1]
    )
    axes[1].set_title("Swarm Plot (no overlap)", fontsize=13)
    axes[1].set_xlabel("Day")
    axes[1].set_ylabel("")

    fig.suptitle("Strip Plot vs Swarm Plot — Same Data", fontsize=15)
    plt.tight_layout()
    plt.show()

    print("   💡 Key insight: The swarm's horizontal spread at any")
    print("   y-level acts like a mini density estimate!\n")


def example_3_hue():
    """
    EXAMPLE 3 — Using 'hue' for Sub-Group Colouring
    ---------------------------------------------------
    Just like strip plots, you can pass a categorical column to
    'hue' to colour each point by its group.
    """
    print("\n🐝 Example 3: Swarm Plot with 'hue'")
    print("   Points are coloured by 'sex' (Male / Female).\n")

    plt.figure(figsize=(9, 5))

    sns.swarmplot(
        data=tips, x="day", y="tip",
        hue="sex",
        palette={"Male": "#1D3557", "Female": "#E63946"},
        size=5
    )

    plt.title("Tips by Day — Coloured by Sex", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Tip ($)")
    plt.legend(title="Sex")
    plt.tight_layout()
    plt.show()


def example_4_dodge():
    """
    EXAMPLE 4 — 'dodge' Parameter
    --------------------------------
    When hue is used, dodge=True splits each category into separate
    sub-swarms so hue groups don't overlap.  This mirrors the
    "grouped bar chart" logic applied to point-level data.
    """
    print("\n🐝 Example 4: Dodge — Separating Hue Groups")
    print("   Without dodge, Male & Female points share the same")
    print("   horizontal space.  With dodge, they get their own lanes.\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # --- Left: dodge=False ---
    sns.swarmplot(
        data=tips, x="day", y="total_bill",
        hue="smoker", dodge=False,
        palette="Set1", size=4, ax=axes[0]
    )
    axes[0].set_title("dodge = False", fontsize=12)
    axes[0].set_xlabel("Day")
    axes[0].set_ylabel("Total Bill ($)")

    # --- Right: dodge=True ---
    sns.swarmplot(
        data=tips, x="day", y="total_bill",
        hue="smoker", dodge=True,
        palette="Set1", size=4, ax=axes[1]
    )
    axes[1].set_title("dodge = True", fontsize=12)
    axes[1].set_xlabel("Day")
    axes[1].set_ylabel("")

    fig.suptitle("The 'dodge' Parameter in Swarm Plots", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_5_overlay_box_violin():
    """
    EXAMPLE 5 — Overlaying Swarm on Box and Violin Plots
    -------------------------------------------------------
    This is the most powerful combination:
      • Box / Violin → shows summary statistics or density shape.
      • Swarm        → shows every individual observation.

    Together, you get the complete picture.

    Implementation tips:
      • Draw the box/violin FIRST (background layer).
      • Draw the swarm SECOND (foreground layer).
      • Use a light colour / high transparency for the background.
      • Use a dark colour / lower size for the swarm.
    """
    print("\n🐝 Example 5: Swarm + Box & Swarm + Violin Overlays")
    print("   Summary + detail in a single chart.\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)

    # --- Left: Box + Swarm ---
    sns.boxplot(
        data=tips, x="day", y="total_bill",
        color="lightgray", width=0.5,
        fliersize=0,           # hide boxplot outliers (swarm shows them)
        ax=axes[0]
    )
    sns.swarmplot(
        data=tips, x="day", y="total_bill",
        color="#264653", size=4, alpha=0.6, ax=axes[0]
    )
    axes[0].set_title("Box Plot + Swarm Overlay", fontsize=13)
    axes[0].set_xlabel("Day")
    axes[0].set_ylabel("Total Bill ($)")

    # --- Right: Violin + Swarm ---
    sns.violinplot(
        data=tips, x="day", y="total_bill",
        inner=None, color="#ADB5BD", saturation=0.3,
        ax=axes[1]
    )
    sns.swarmplot(
        data=tips, x="day", y="total_bill",
        color="#E63946", size=3.5, alpha=0.7, ax=axes[1]
    )
    axes[1].set_title("Violin Plot + Swarm Overlay", fontsize=13)
    axes[1].set_xlabel("Day")
    axes[1].set_ylabel("")

    fig.suptitle("Swarm Overlays — Best of Both Worlds", fontsize=15)
    plt.tight_layout()
    plt.show()


def example_6_size_and_iris():
    """
    EXAMPLE 6 — Size Parameter and Iris Dataset
    -----------------------------------------------
    The 'size' parameter controls the diameter of each dot (in
    points).  Smaller sizes work better when you have many points.

    We use the iris dataset here with all four measurements melted
    into long form.
    """
    print("\n🐝 Example 6: Size Parameter & Iris Dataset")
    print("   We show iris measurements with different marker sizes.\n")

    # Melt iris to long form for a richer plot
    iris_long = iris.melt(
        id_vars="species",
        var_name="measurement",
        value_name="cm"
    )

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
    sizes = [3, 6]

    for ax, sz in zip(axes, sizes):
        sns.swarmplot(
            data=iris_long, x="measurement", y="cm",
            hue="species", palette="Set2",
            size=sz, dodge=True, ax=ax
        )
        ax.set_title(f"size = {sz}", fontsize=12)
        ax.set_xlabel("Measurement")
        ax.set_ylabel("Centimetres" if sz == sizes[0] else "")
        ax.tick_params(axis="x", rotation=15)
        ax.legend(title="Species", fontsize=8, title_fontsize=9)

    fig.suptitle("Swarm Plot with Different Marker Sizes (Iris)",
                 fontsize=15)
    plt.tight_layout()
    plt.show()


def example_7_large_dataset_warning():
    """
    EXAMPLE 7 — Limitations with Large Datasets
    -----------------------------------------------
    Swarm plots become impractical when there are too many points
    because:
      1. The algorithm is O(n²) — placing each dot takes longer
         as n grows.
      2. Points get pushed far from the category centre, making the
         plot very wide and hard to read.

    As a demonstration, we use the 'diamonds' dataset which has
    ~54 000 rows.  We'll take a small sample and show the warning.

    Alternatives for large data:
      • Use sns.stripplot() with alpha < 0.3
      • Use sns.violinplot() or sns.boxplot()
      • Sample your data before plotting
    """
    print("\n🐝 Example 7: Large Dataset Limitation")
    print("   Swarm plots struggle with many points.  We sample 200")
    print("   from diamonds to keep it manageable.\n")

    diamonds = sns.load_dataset("diamonds")

    # Take a random sample of 200 rows to keep things fast
    sample = diamonds.sample(n=200, random_state=42)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # --- Left: Strip plot (works fine with large n) ---
    sns.stripplot(
        data=sample, x="cut", y="price",
        jitter=True, alpha=0.5, color="#457B9D", size=4,
        ax=axes[0]
    )
    axes[0].set_title("Strip Plot (200 pts — fast)", fontsize=12)
    axes[0].set_xlabel("Cut")
    axes[0].set_ylabel("Price ($)")

    # --- Right: Swarm plot (manageable at 200 pts) ---
    # Suppress the UserWarning that Seaborn may emit if points
    # can't be placed without overlap on a small axis.
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        sns.swarmplot(
            data=sample, x="cut", y="price",
            color="#E63946", size=4, ax=axes[1]
        )
    axes[1].set_title("Swarm Plot (200 pts — ok)", fontsize=12)
    axes[1].set_xlabel("Cut")
    axes[1].set_ylabel("")

    fig.suptitle("Swarm vs Strip — Handling Larger Data", fontsize=15)
    plt.tight_layout()
    plt.show()

    print("   ⚠️  With the full diamonds dataset (54 000+ rows),")
    print("   swarmplot would be extremely slow or crash.")
    print("   Always consider your dataset size before choosing swarm!")
    print()
    print("   Alternatives for large data:")
    print("     • sns.stripplot(alpha=0.1)")
    print("     • sns.violinplot() or sns.boxplot()")
    print("     • Sample your data: df.sample(n=500)\n")


# ====================================================================
# Main entry point
# ====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print(" SEABORN SWARMPLOT — Swarm Plot Tutorial")
    print("=" * 60)
    print()
    print("Datasets loaded:")
    print(f"  • tips : {tips.shape[0]} rows × {tips.shape[1]} cols")
    print(f"  • iris : {iris.shape[0]} rows × {iris.shape[1]} cols")

    # Run all seven examples
    example_1_basic_swarm()
    example_2_swarm_vs_strip()
    example_3_hue()
    example_4_dodge()
    example_5_overlay_box_violin()
    example_6_size_and_iris()
    example_7_large_dataset_warning()

    print("\n✅ All swarmplot examples complete!")
    print("   🎉 You've finished the categorical plot series!")
