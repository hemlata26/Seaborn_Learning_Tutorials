"""
07_boxplot.py — Box Plots (Box-and-Whisker Plots) with Seaborn
================================================================

A box plot summarises a distribution with five key statistics:
  • Minimum  (or lower whisker)
  • Q1       (25th percentile — bottom edge of the box)
  • Median   (50th percentile — line inside the box)
  • Q3       (75th percentile — top edge of the box)
  • Maximum  (or upper whisker)

Outliers (values beyond 1.5 × IQR from Q1/Q3) appear as individual
dots beyond the whiskers.

Key concepts covered:
  1. Basic vertical box plot
  2. Horizontal box plot
  3. Grouped box plot with 'hue'
  4. Annotated box plot explaining quartiles, whiskers, and outliers
  5. Notched box plot (confidence interval on the median)
  6. Custom colours, box width, and flier (outlier) properties
  7. Using the 'diamonds' dataset for a richer example

Datasets used:
  • tips     — restaurant tipping data
  • diamonds — price and attributes of ~54 000 diamonds
"""

import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ====================================================================
# Load datasets
# ====================================================================
tips = sns.load_dataset("tips")
diamonds = sns.load_dataset("diamonds")


def example_1_basic_boxplot():
    """
    EXAMPLE 1 — Basic Box Plot
    ---------------------------
    The simplest box plot: one numerical variable on the y-axis,
    one categorical variable on the x-axis.
    """
    print("\n📊 Example 1: Basic Box Plot")
    print("   Each box shows the spread of total_bill for a given day.")
    print("   The line inside the box is the median.\n")

    plt.figure(figsize=(8, 5))

    # 'x' is categorical, 'y' is numerical.
    sns.boxplot(data=tips, x="day", y="total_bill", palette="Set2")

    plt.title("Total Bill by Day of the Week", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Total Bill ($)")
    plt.tight_layout()
    plt.show()


def example_2_horizontal_boxplot():
    """
    EXAMPLE 2 — Horizontal Box Plot
    ---------------------------------
    Swap x and y to get horizontal boxes.  This is helpful when
    category labels are long or when you have many categories.
    """
    print("\n📊 Example 2: Horizontal Box Plot")
    print("   Same data, but boxes extend left-to-right.\n")

    plt.figure(figsize=(8, 5))

    # Simply assign the numerical column to 'x' and categorical to 'y'.
    sns.boxplot(data=tips, x="total_bill", y="day",
                palette="pastel", orient="h")

    plt.title("Horizontal Box Plot — Total Bill by Day", fontsize=14)
    plt.xlabel("Total Bill ($)")
    plt.ylabel("Day")
    plt.tight_layout()
    plt.show()


def example_3_grouped_boxplot_hue():
    """
    EXAMPLE 3 — Grouped Box Plot with 'hue'
    ------------------------------------------
    Adding 'hue' splits each category into sub-groups, letting you
    compare an extra dimension (e.g., smoker vs non-smoker) within
    each day.
    """
    print("\n📊 Example 3: Grouped Box Plot with 'hue'")
    print("   Each day gets TWO boxes: one for smokers, one for")
    print("   non-smokers, side by side.\n")

    plt.figure(figsize=(9, 5))

    sns.boxplot(
        data=tips, x="day", y="total_bill", hue="smoker",
        palette={"Yes": "#E76F51", "No": "#2A9D8F"}
    )

    plt.title("Total Bill: Smokers vs Non-Smokers by Day", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Total Bill ($)")
    plt.legend(title="Smoker")
    plt.tight_layout()
    plt.show()


def example_4_annotated_boxplot():
    """
    EXAMPLE 4 — Annotated Box Plot (Understanding the Anatomy)
    ------------------------------------------------------------
    This example draws a SINGLE box and annotates every part so
    you can see exactly what Q1, Q3, IQR, whiskers, and outliers
    mean visually.

    Anatomy recap:
      ┌─────────┐ ← Q3 (75th percentile)
      │         │
      │── med ──│ ← Median (50th percentile)
      │         │
      └─────────┘ ← Q1 (25th percentile)

      ──── upper whisker ──── min(max, Q3 + 1.5*IQR)
      ──── lower whisker ──── max(min, Q1 - 1.5*IQR)

      ●  outliers are points beyond the whiskers
    """
    print("\n📊 Example 4: Annotated Box Plot — Anatomy Explained")
    print("   We annotate Q1, Median, Q3, whiskers, and outliers.\n")

    # Use a single variable for clarity
    data = tips["total_bill"].dropna()

    q1 = np.percentile(data, 25)
    median = np.percentile(data, 50)
    q3 = np.percentile(data, 75)
    iqr = q3 - q1
    lower_whisker = max(data.min(), q1 - 1.5 * iqr)
    upper_whisker = min(data.max(), q3 + 1.5 * iqr)

    fig, ax = plt.subplots(figsize=(6, 8))

    # Draw the box plot on a single axis
    sns.boxplot(data=tips, y="total_bill", color="#ADB5BD",
                width=0.4, ax=ax)

    # --- Annotations ---
    x_pos = 0.30  # x position for annotation arrows (slightly right of box)

    annotations = [
        (q1, f"Q1 = {q1:.1f}"),
        (median, f"Median = {median:.1f}"),
        (q3, f"Q3 = {q3:.1f}"),
        (lower_whisker, f"Lower whisker = {lower_whisker:.1f}"),
        (upper_whisker, f"Upper whisker = {upper_whisker:.1f}"),
    ]

    for y_val, label in annotations:
        ax.annotate(
            label,
            xy=(0, y_val),           # point on the box plot
            xytext=(x_pos, y_val),   # text position
            fontsize=10, fontweight="bold", color="#264653",
            arrowprops=dict(arrowstyle="->", color="#264653", lw=1.5),
            va="center"
        )

    # Add IQR brace text
    ax.annotate(
        f"IQR = {iqr:.1f}",
        xy=(0.42, (q1 + q3) / 2), fontsize=11,
        fontweight="bold", color="#E76F51",
        ha="center", va="center",
        xycoords=("axes fraction", "data")
    )

    ax.set_title("Anatomy of a Box Plot", fontsize=15)
    ax.set_ylabel("Total Bill ($)")
    ax.set_xlabel("")
    plt.tight_layout()
    plt.show()

    print(f"   Q1 = {q1:.2f},  Median = {median:.2f},  Q3 = {q3:.2f}")
    print(f"   IQR = {iqr:.2f}")
    print(f"   Whiskers: [{lower_whisker:.2f}, {upper_whisker:.2f}]")


def example_5_notched_boxplot():
    """
    EXAMPLE 5 — Notched Box Plot
    ------------------------------
    A notch is a visual confidence interval around the median.
    If the notches of two boxes do NOT overlap, their medians are
    likely significantly different.

    Enable notches with  notch=True .
    """
    print("\n📊 Example 5: Notched Box Plot")
    print("   Notches show a confidence interval around the median.")
    print("   Non-overlapping notches suggest significantly different")
    print("   medians between groups.\n")

    plt.figure(figsize=(9, 5))

    sns.boxplot(
        data=tips, x="day", y="tip",
        notch=True,                   # ← enable notch
        palette="muted",
        width=0.5                     # ← narrower boxes
    )

    plt.title("Notched Box Plot — Tips by Day", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Tip ($)")
    plt.tight_layout()
    plt.show()


def example_6_custom_flier_properties():
    """
    EXAMPLE 6 — Custom Colours, Box Width, and Outlier Styling
    ------------------------------------------------------------
    You can fine-tune the appearance of the box plot:
      • width        — controls how wide the boxes are
      • flierprops   — a dict that styles the outlier markers
      • linewidth    — thickness of the box edges
      • saturation   — colour intensity (0–1)
    """
    print("\n📊 Example 6: Custom Colours, Width & Flier Properties")
    print("   We style the outliers as red diamonds and set custom")
    print("   box widths and saturation.\n")

    plt.figure(figsize=(9, 5))

    # flierprops controls how outlier points are drawn.
    flier_style = dict(
        marker="D",            # diamond marker
        markerfacecolor="red", # filled red
        markersize=6,
        linestyle="none"
    )

    sns.boxplot(
        data=tips, x="day", y="total_bill",
        width=0.35,            # thinner boxes
        linewidth=1.8,         # thicker outlines
        saturation=0.75,       # slightly desaturated colours
        flierprops=flier_style,
        palette="coolwarm"
    )

    plt.title("Custom Styled Box Plot", fontsize=14)
    plt.xlabel("Day")
    plt.ylabel("Total Bill ($)")
    plt.tight_layout()
    plt.show()


def example_7_diamonds_dataset():
    """
    EXAMPLE 7 — Box Plot with the Diamonds Dataset
    -------------------------------------------------
    The diamonds dataset has ~54 000 rows, making it great for
    showing how box plots handle large data.  We'll look at price
    distributions across different diamond cuts and colours.
    """
    print("\n📊 Example 7: Diamonds Dataset — Price by Cut & Color")
    print(f"   Dataset size: {diamonds.shape[0]:,} rows")
    print("   We compare price across cut quality (Ideal → Fair).\n")

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # --- Left: Price by Cut ---
    cut_order = ["Ideal", "Premium", "Very Good", "Good", "Fair"]
    sns.boxplot(
        data=diamonds, x="cut", y="price",
        order=cut_order, palette="YlOrRd_r", ax=axes[0]
    )
    axes[0].set_title("Diamond Price by Cut", fontsize=13)
    axes[0].set_xlabel("Cut Quality")
    axes[0].set_ylabel("Price ($)")

    # --- Right: Price by Color (using hue for cut) ---
    # Subset to keep it readable: just D, E, F colours
    subset = diamonds[diamonds["color"].isin(["D", "E", "F"])]
    sns.boxplot(
        data=subset, x="color", y="price",
        hue="cut", hue_order=cut_order,
        palette="viridis", ax=axes[1]
    )
    axes[1].set_title("Price by Color & Cut (D, E, F only)", fontsize=13)
    axes[1].set_xlabel("Diamond Color")
    axes[1].set_ylabel("Price ($)")
    axes[1].legend(title="Cut", fontsize=8, title_fontsize=9)

    fig.suptitle("Box Plots with the Diamonds Dataset", fontsize=15)
    plt.tight_layout()
    plt.show()


# ====================================================================
# Main entry point
# ====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print(" SEABORN BOXPLOT — Box-and-Whisker Plot Tutorial")
    print("=" * 60)
    print()
    print("Datasets loaded:")
    print(f"  • tips     : {tips.shape[0]} rows × {tips.shape[1]} cols")
    print(f"  • diamonds : {diamonds.shape[0]:,} rows × {diamonds.shape[1]} cols")

    # Run all seven examples
    example_1_basic_boxplot()
    example_2_horizontal_boxplot()
    example_3_grouped_boxplot_hue()
    example_4_annotated_boxplot()
    example_5_notched_boxplot()
    example_6_custom_flier_properties()
    example_7_diamonds_dataset()

    print("\n✅ All boxplot examples complete!")
    print("   Next file → 08_violinplot.py")
