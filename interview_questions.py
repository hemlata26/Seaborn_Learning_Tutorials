"""
╔══════════════════════════════════════════════════════════════════════════════╗
║        TOP 25 SEABORN & DATA VISUALIZATION INTERVIEW QUESTIONS             ║
║              With Answers (Comments) and Code Demonstrations               ║
╚══════════════════════════════════════════════════════════════════════════════╝

Each question is self-contained. Run this file to see the code demonstrations.
Answers are provided in docstrings and comments above each code block.

Author : Seaborn for Beginners
Python : 3.8+
Seaborn: 0.12+
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ─── Setup ────────────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", context="notebook")
tips = sns.load_dataset("tips")
titanic = sns.load_dataset("titanic")
iris = sns.load_dataset("iris")
penguins = sns.load_dataset("penguins").dropna()


# =============================================================================
# Q1: What is Seaborn, and how does it differ from Matplotlib?
# =============================================================================
# ANSWER:
#   Seaborn is a statistical data visualization library built ON TOP of
#   Matplotlib. Key differences:
#   ─────────────────────────────────────────────────────────────────────
#   Feature           Matplotlib              Seaborn
#   ─────────────────────────────────────────────────────────────────────
#   Level             Low-level (fine ctrl)    High-level (quick plots)
#   Defaults          Basic / plain            Beautiful / publication
#   DataFrames        Manual axis arrays       Direct DataFrame support
#   Statistics        None built-in            Built-in aggregations/CI
#   Plot types        All basic + custom       Statistical specialties
#   Theme system      Manual rcParams          set_theme / set_style
#   ─────────────────────────────────────────────────────────────────────

def q01_seaborn_vs_matplotlib():
    """Show the same plot in both Matplotlib and Seaborn."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Pure Matplotlib
    axes[0].bar(tips.groupby("day")["total_bill"].mean().index,
                tips.groupby("day")["total_bill"].mean().values,
                color="steelblue")
    axes[0].set_title("Matplotlib (manual)")
    axes[0].set_ylabel("Mean Total Bill")

    # Seaborn
    sns.barplot(data=tips, x="day", y="total_bill", palette="viridis", ax=axes[1])
    axes[1].set_title("Seaborn (automatic CI bars)")

    plt.suptitle("Q1: Matplotlib vs Seaborn", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q2: How do you create a correlation heatmap in Seaborn?
# =============================================================================
# ANSWER:
#   1. Compute the correlation matrix with df.corr()
#   2. Optionally mask the upper triangle (avoid redundancy)
#   3. Use sns.heatmap() with annot=True for readable values

def q02_correlation_heatmap():
    """Create a masked correlation heatmap."""
    numeric = penguins.select_dtypes(include="number")
    corr = numeric.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))

    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f",
                cmap="coolwarm", center=0, square=True,
                linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax)
    ax.set_title("Q2: Correlation Heatmap (Lower Triangle)")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q3: What is the difference between catplot() and barplot()?
# =============================================================================
# ANSWER:
#   • barplot()  → Axes-level function. Draws on a single Axes.
#   • catplot()  → Figure-level function. Can facet across col/row.
#     catplot(kind="bar") internally uses barplot, but wraps it in a
#     FacetGrid for easy multi-panel layouts.

def q03_catplot_vs_barplot():
    """Show catplot faceting vs a single barplot."""
    # Axes-level barplot — single panel
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=tips, x="day", y="total_bill", hue="sex", palette="Set2", ax=ax)
    ax.set_title("Q3a: barplot (single axes)")
    plt.tight_layout()
    plt.show()

    # Figure-level catplot — faceted panels
    g = sns.catplot(data=tips, x="day", y="total_bill", hue="sex",
                    col="time", kind="bar", palette="Set2", height=4, aspect=1.2)
    g.figure.suptitle("Q3b: catplot (faceted by time)", y=1.03)
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q4: How do you handle overlapping data points in scatter plots?
# =============================================================================
# ANSWER:
#   1. Reduce alpha (transparency): alpha=0.3
#   2. Use jitter (stripplot) or swarmplot for categorical axes
#   3. Use 2D KDE contours for very dense data
#   4. Use smaller marker sizes

def q04_overlapping_points():
    """Three techniques to handle overplotting."""
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    # Technique 1: alpha
    sns.scatterplot(data=tips, x="total_bill", y="tip", alpha=0.3,
                    color="blue", ax=axes[0])
    axes[0].set_title("Alpha transparency")

    # Technique 2: jitter (stripplot)
    sns.stripplot(data=tips, x="day", y="total_bill", jitter=0.3,
                  alpha=0.5, ax=axes[1])
    axes[1].set_title("Jittered stripplot")

    # Technique 3: 2D KDE
    sns.kdeplot(data=tips, x="total_bill", y="tip", fill=True,
                cmap="Blues", levels=6, ax=axes[2])
    axes[2].set_title("2D KDE contours")

    plt.suptitle("Q4: Handling Overlapping Data Points", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q5: How do you customize Seaborn themes?
# =============================================================================
# ANSWER:
#   • sns.set_theme(style=, context=, palette=, font=, font_scale=)
#   • Styles: "white", "dark", "whitegrid", "darkgrid", "ticks"
#   • Contexts: "paper", "notebook", "talk", "poster"
#   • Use sns.set_style() / sns.set_context() individually
#   • sns.despine() removes spines

def q05_customize_themes():
    """Compare all 5 built-in styles."""
    styles = ["whitegrid", "darkgrid", "white", "dark", "ticks"]
    fig, axes = plt.subplots(1, 5, figsize=(20, 4))

    for ax, style in zip(axes, styles):
        with sns.axes_style(style):
            sns.barplot(data=tips, x="day", y="total_bill", palette="muted", ax=ax)
        ax.set_title(f'"{style}"', fontsize=10)
        ax.set_xlabel("")

    plt.suptitle("Q5: Seaborn Styles", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q6: What is FacetGrid and how do you use it?
# =============================================================================
# ANSWER:
#   FacetGrid creates a matrix of panels (facets), one per category level.
#   You map a plotting function onto each facet.
#   col= and row= define the facet variables.

def q06_facetgrid():
    """Demonstrate FacetGrid for multi-panel plotting."""
    g = sns.FacetGrid(tips, col="time", row="smoker",
                      margin_titles=True, height=3.5, aspect=1.2)
    g.map_dataframe(sns.scatterplot, x="total_bill", y="tip",
                    hue="day", palette="Set2")
    g.add_legend()
    g.figure.suptitle("Q6: FacetGrid — Panels by Time × Smoker", y=1.02)
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q7: How do you save a high-resolution plot?
# =============================================================================
# ANSWER:
#   fig.savefig("file.png", dpi=300, bbox_inches="tight")
#   Supported formats: .png, .jpg, .svg, .pdf, .eps
#   Use bbox_inches="tight" to avoid clipping labels.

def q07_save_high_res():
    """Demonstrate saving a figure in multiple formats."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=tips, x="total_bill", kde=True, color="coral", ax=ax)
    ax.set_title("Q7: High-Resolution Export")

    # Uncomment to actually save:
    # fig.savefig("q07_output.png", dpi=300, bbox_inches="tight")
    # fig.savefig("q07_output.svg", bbox_inches="tight")
    # fig.savefig("q07_output.pdf", bbox_inches="tight")
    print("Q7: Use fig.savefig('file.png', dpi=300, bbox_inches='tight')")
    plt.show()


# =============================================================================
# Q8: How to create a pair plot and customize it?
# =============================================================================
# ANSWER:
#   sns.pairplot() shows pairwise scatter plots with diagonal histograms/KDEs.
#   Customize with: hue, vars, diag_kind, kind, corner, markers, palette.

def q08_pair_plot():
    """Customized pair plot with corner layout."""
    g = sns.pairplot(
        iris, hue="species",
        vars=["sepal_length", "sepal_width", "petal_length"],
        diag_kind="kde", kind="scatter",
        corner=True, palette="husl",
        plot_kws={"alpha": 0.6, "s": 40}
    )
    g.figure.suptitle("Q8: Customized Pair Plot", y=1.02)
    plt.show()


# =============================================================================
# Q9: How to create grouped and stacked bar charts?
# =============================================================================
# ANSWER:
#   • Grouped: sns.barplot(hue="group") — default side-by-side
#   • Stacked: use pandas .plot(stacked=True) or histplot(multiple="stack")

def q09_grouped_stacked_bars():
    """Grouped vs stacked bar charts."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Grouped bar
    sns.barplot(data=tips, x="day", y="total_bill", hue="sex",
                palette="pastel", ax=axes[0])
    axes[0].set_title("Grouped Bar (Seaborn)")

    # Stacked bar via pandas crosstab
    ct = pd.crosstab(tips["day"], tips["time"])
    ct.plot(kind="bar", stacked=True, color=["#3498db", "#e74c3c"], ax=axes[1])
    axes[1].set_title("Stacked Bar (Pandas)")

    plt.suptitle("Q9: Grouped vs Stacked Bars", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q10: What are the different color palettes available?
# =============================================================================
# ANSWER:
#   Qualitative: "deep", "muted", "bright", "pastel", "dark", "colorblind",
#                "Set1", "Set2", "Set3", "Paired", "tab10"
#   Sequential:  "Blues", "Greens", "rocket", "mako", "flare", "crest",
#                "viridis", "plasma", "inferno", "magma"
#   Diverging:   "coolwarm", "vlag", "icefire", "RdBu", "Spectral"

def q10_color_palettes():
    """Display key palette categories."""
    palettes = {
        "Qualitative": ["deep", "Set2", "colorblind"],
        "Sequential": ["Blues", "rocket", "viridis"],
        "Diverging": ["coolwarm", "vlag", "icefire"],
    }

    fig, axes = plt.subplots(3, 3, figsize=(14, 6))
    for row, (category, pals) in enumerate(palettes.items()):
        for col, pal_name in enumerate(pals):
            colors = sns.color_palette(pal_name, n_colors=8)
            for i, c in enumerate(colors):
                axes[row, col].add_patch(plt.Rectangle((i, 0), 1, 1, color=c))
            axes[row, col].set_xlim(0, 8)
            axes[row, col].set_ylim(0, 1)
            axes[row, col].set_title(f"{category}: {pal_name}", fontsize=9)
            axes[row, col].set_xticks([])
            axes[row, col].set_yticks([])

    plt.suptitle("Q10: Color Palette Categories", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q11: How to add annotations to Seaborn plots?
# =============================================================================
# ANSWER:
#   Use Matplotlib's ax.text(), ax.annotate(), or ax.bar_label()
#   on the Axes returned or passed to a Seaborn function.

def q11_annotations():
    """Add value labels to a bar chart."""
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.barplot(data=tips, x="day", y="total_bill",
                estimator="mean", palette="viridis", ax=ax)

    # Add value labels on each bar
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f", fontsize=10, padding=3)

    ax.set_title("Q11: Bar Chart with Annotations")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q12: How to create subplots with Seaborn?
# =============================================================================
# ANSWER:
#   Use plt.subplots() to create a grid, then pass each Axes to
#   Seaborn's axes-level functions via the `ax=` parameter.

def q12_subplots():
    """Multiple Seaborn plots in a subplot grid."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    sns.histplot(data=tips, x="total_bill", kde=True, ax=axes[0, 0])
    axes[0, 0].set_title("Histogram")

    sns.boxplot(data=tips, x="day", y="total_bill", ax=axes[0, 1])
    axes[0, 1].set_title("Box Plot")

    sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", ax=axes[1, 0])
    axes[1, 0].set_title("Scatter Plot")

    sns.violinplot(data=tips, x="day", y="total_bill", ax=axes[1, 1])
    axes[1, 1].set_title("Violin Plot")

    plt.suptitle("Q12: Subplots with Seaborn", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q13: What is the difference between histplot, distplot, and displot?
# =============================================================================
# ANSWER:
#   • distplot() — DEPRECATED since v0.11. Do not use.
#   • histplot() — Axes-level: draws histogram on a single Axes.
#   • displot()  — Figure-level: creates its own figure, supports faceting.
#     displot(kind="hist") internally calls histplot.

def q13_histplot_vs_displot():
    """histplot (axes-level) vs displot (figure-level)."""
    # Axes-level
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(data=tips, x="total_bill", hue="time", kde=True, ax=ax)
    ax.set_title("Q13a: histplot (axes-level)")
    plt.tight_layout()
    plt.show()

    # Figure-level with facets
    g = sns.displot(data=tips, x="total_bill", col="time", kde=True, height=4)
    g.figure.suptitle("Q13b: displot (figure-level, faceted)", y=1.03)
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q14: How to rotate axis labels?
# =============================================================================
# ANSWER:
#   ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
#   Or: plt.xticks(rotation=45)

def q14_rotate_labels():
    """Rotate x-axis labels for readability."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=titanic, x="embarked", y="fare",
                hue="class", palette="muted", ax=ax)
    ax.set_xticklabels(["Cherbourg", "Queenstown", "Southampton"],
                       rotation=45, ha="right")
    ax.set_title("Q14: Rotated Axis Labels")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q15: How do you change figure size in Seaborn?
# =============================================================================
# ANSWER:
#   Axes-level:  fig, ax = plt.subplots(figsize=(w, h))
#   Figure-level: sns.relplot(..., height=h, aspect=w/h)

def q15_figure_size():
    """Two ways to control figure size."""
    # Method 1: Axes-level
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.lineplot(data=tips, x="size", y="tip", ax=ax)
    ax.set_title("Q15: figsize=(10, 4)")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q16: How to use the `hue`, `size`, and `style` parameters?
# =============================================================================
# ANSWER:
#   These encode additional variables visually:
#   • hue   → color differentiation
#   • size  → marker size differentiation
#   • style → marker shape / dash style differentiation

def q16_hue_size_style():
    """Encode three extra variables in a single scatter plot."""
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.scatterplot(
        data=tips, x="total_bill", y="tip",
        hue="day",      # color
        size="size",     # marker size
        style="smoker",  # marker shape
        palette="deep", sizes=(20, 200), ax=ax
    )
    ax.set_title("Q16: hue=day, size=size, style=smoker")
    ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q17: How to create a count plot with percentages?
# =============================================================================
# ANSWER:
#   Seaborn's countplot shows raw counts. To show percentages,
#   compute them manually and use barplot, or add percentage labels.

def q17_count_with_percent():
    """Count plot with percentage labels."""
    fig, ax = plt.subplots(figsize=(7, 5))
    total = len(titanic)
    sns.countplot(data=titanic, x="class", palette="pastel",
                  order=["First", "Second", "Third"], ax=ax)

    for p in ax.patches:
        pct = f"{100 * p.get_height() / total:.1f}%"
        ax.annotate(pct, (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha="center", va="bottom", fontsize=12, fontweight="bold")

    ax.set_title("Q17: Count Plot with Percentages")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q18: What is jointplot and when to use it?
# =============================================================================
# ANSWER:
#   jointplot shows the bivariate relationship AND the marginal distributions
#   of two variables simultaneously. Good for exploring correlation + shape.

def q18_jointplot():
    """Joint plot with different kinds."""
    g = sns.jointplot(data=tips, x="total_bill", y="tip",
                      kind="hex", color="teal", height=7)
    g.figure.suptitle("Q18: Joint Plot (hexbin)", y=1.02)
    plt.show()


# =============================================================================
# Q19: How to plot time series data with Seaborn?
# =============================================================================
# ANSWER:
#   Use sns.lineplot(). It automatically computes mean + CI for repeated
#   observations. Ensure your x-axis is sorted or datetime-typed.

def q19_time_series():
    """Line plot for time series data."""
    flights = sns.load_dataset("flights")
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=flights, x="year", y="passengers", hue="month",
                 palette="tab20", legend="brief", ax=ax)
    ax.set_title("Q19: Time Series — Airline Passengers")
    ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left", ncol=2)
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q20: How to combine box plot with strip/swarm plot?
# =============================================================================
# ANSWER:
#   Layer them on the same Axes. The box shows summary stats while
#   the strip/swarm shows individual data points.

def q20_box_plus_strip():
    """Overlay box + strip for richer visualization."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=tips, x="day", y="total_bill",
                palette="pastel", width=0.5, ax=ax)
    sns.stripplot(data=tips, x="day", y="total_bill",
                  color="0.25", size=3, jitter=True, alpha=0.4, ax=ax)
    ax.set_title("Q20: Box + Strip Overlay")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q21: How to use sns.despine() effectively?
# =============================================================================
# ANSWER:
#   sns.despine() removes spines (borders) from the plot.
#   Options: top, right, left, bottom (booleans), offset (int/dict).

def q21_despine():
    """Show effects of despine with different settings."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    for ax in axes:
        sns.histplot(data=tips, x="total_bill", color="skyblue", ax=ax)

    axes[0].set_title("No despine")
    sns.despine(ax=axes[1])
    axes[1].set_title("despine() — default (top+right)")
    sns.despine(ax=axes[2], left=True, bottom=True)
    axes[2].set_title("despine(left=True, bottom=True)")

    plt.suptitle("Q21: sns.despine() Variations", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q22: How to create a regression plot with polynomial fit?
# =============================================================================
# ANSWER:
#   Use sns.regplot(order=N) or sns.lmplot(order=N) where N is
#   the polynomial degree (1=linear, 2=quadratic, 3=cubic, etc.).

def q22_polynomial_regression():
    """Compare linear vs quadratic vs cubic regression fits."""
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    for ax, order in zip(axes, [1, 2, 3]):
        sns.regplot(data=tips, x="total_bill", y="tip",
                    order=order, ci=95,
                    scatter_kws={"alpha": 0.3}, ax=ax)
        ax.set_title(f"order={order} ({'Linear' if order == 1 else 'Poly'})")

    plt.suptitle("Q22: Polynomial Regression Fits", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q23: How to handle missing data in Seaborn?
# =============================================================================
# ANSWER:
#   Seaborn generally ignores NaN values automatically.
#   Best practices:
#   1. Check with df.isnull().sum() before plotting
#   2. Use df.dropna(subset=[...]) for specific columns
#   3. Use df.fillna() for imputation if appropriate

def q23_missing_data():
    """Visualize and handle missing data."""
    df = penguins.copy()
    # Reintroduce some NaNs for demonstration
    rng = np.random.default_rng(42)
    mask = rng.random(len(df)) < 0.1
    df.loc[mask, "body_mass_g"] = np.nan

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Heatmap of missing values
    missing = df.isnull().astype(int)
    sns.heatmap(missing, cbar=False, cmap="YlOrRd", ax=axes[0])
    axes[0].set_title("Missing Data Heatmap")

    # Seaborn automatically handles NaN
    sns.boxplot(data=df, x="species", y="body_mass_g", palette="Set2", ax=axes[1])
    axes[1].set_title("boxplot (NaN auto-excluded)")

    plt.suptitle("Q23: Handling Missing Data", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.show()


# =============================================================================
# Q24: How to create a clustermap?
# =============================================================================
# ANSWER:
#   sns.clustermap() creates a heatmap with hierarchical clustering on rows
#   and/or columns. Great for finding patterns in high-dimensional data.

def q24_clustermap():
    """Clustered heatmap of iris numeric features."""
    numeric = iris.select_dtypes(include="number")
    # Use a sample for readability
    sample = numeric.sample(30, random_state=42)

    g = sns.clustermap(
        sample, cmap="viridis", standard_scale=1,
        figsize=(8, 8), linewidths=0.5,
        row_cluster=True, col_cluster=True
    )
    g.figure.suptitle("Q24: Clustermap — Iris Features", y=1.02)
    plt.show()


# =============================================================================
# Q25: How to create publication-ready figures?
# =============================================================================
# ANSWER:
#   1. Use sns.set_theme(context="paper", style="ticks", font_scale=1.2)
#   2. Set explicit figure size
#   3. Use sns.despine()
#   4. Save with dpi=300, bbox_inches="tight"
#   5. Use vector format (SVG/PDF) for journals

def q25_publication_ready():
    """Create a publication-quality figure."""
    sns.set_theme(context="paper", style="ticks", font_scale=1.3,
                  rc={"font.family": "serif"})

    fig, ax = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=iris, x="sepal_length", y="petal_length",
                    hue="species", style="species",
                    palette="colorblind", s=60, ax=ax)
    ax.set_xlabel("Sepal Length (cm)")
    ax.set_ylabel("Petal Length (cm)")
    ax.set_title("Iris: Sepal vs Petal Length")
    sns.despine()
    ax.legend(title="Species", frameon=False)

    # Uncomment to save:
    # fig.savefig("publication_figure.pdf", dpi=300, bbox_inches="tight")
    plt.tight_layout()
    plt.show()

    # Reset theme
    sns.set_theme(style="whitegrid", context="notebook")


# =============================================================================
# MAIN — Run all questions
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  TOP 25 SEABORN INTERVIEW QUESTIONS")
    print("  Close each plot window to proceed to the next.")
    print("=" * 60)

    questions = [
        ("Q1:  Seaborn vs Matplotlib",           q01_seaborn_vs_matplotlib),
        ("Q2:  Correlation Heatmap",              q02_correlation_heatmap),
        ("Q3:  catplot vs barplot",               q03_catplot_vs_barplot),
        ("Q4:  Handling Overlapping Points",      q04_overlapping_points),
        ("Q5:  Customizing Themes",               q05_customize_themes),
        ("Q6:  FacetGrid",                        q06_facetgrid),
        ("Q7:  Saving High-Res Plots",            q07_save_high_res),
        ("Q8:  Pair Plot Customization",          q08_pair_plot),
        ("Q9:  Grouped & Stacked Bars",           q09_grouped_stacked_bars),
        ("Q10: Color Palettes",                   q10_color_palettes),
        ("Q11: Annotations",                      q11_annotations),
        ("Q12: Subplots with Seaborn",            q12_subplots),
        ("Q13: histplot vs displot",              q13_histplot_vs_displot),
        ("Q14: Rotating Labels",                  q14_rotate_labels),
        ("Q15: Figure Size Control",              q15_figure_size),
        ("Q16: hue, size, style",                 q16_hue_size_style),
        ("Q17: Count with Percentages",           q17_count_with_percent),
        ("Q18: Joint Plot",                       q18_jointplot),
        ("Q19: Time Series",                      q19_time_series),
        ("Q20: Box + Strip Combo",                q20_box_plus_strip),
        ("Q21: sns.despine()",                    q21_despine),
        ("Q22: Polynomial Regression",            q22_polynomial_regression),
        ("Q23: Missing Data Handling",            q23_missing_data),
        ("Q24: Clustermap",                       q24_clustermap),
        ("Q25: Publication-Ready Figures",        q25_publication_ready),
    ]

    for title, func in questions:
        print(f"\n>>> {title}")
        func()

    print("\n✅ All 25 interview questions complete!")
