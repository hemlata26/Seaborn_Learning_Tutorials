"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    SEABORN COMPREHENSIVE CHEAT SHEET                       ║
║                   Complete Quick-Reference Guide (v0.12+)                  ║
╚══════════════════════════════════════════════════════════════════════════════╝

This file is a runnable cheat sheet covering ALL major Seaborn functions,
organized by category. Use it as a quick-reference while coding or studying.

Author : Seaborn for Beginners
Python : 3.8+
Seaborn: 0.12+
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Load sample datasets used throughout
tips = sns.load_dataset("tips")
iris = sns.load_dataset("iris")
penguins = sns.load_dataset("penguins")
flights = sns.load_dataset("flights").pivot(index="month", columns="year", values="passengers")
titanic = sns.load_dataset("titanic")

# =============================================================================
# 1. FIGURE-LEVEL FUNCTIONS
# =============================================================================
# Figure-level functions create their own matplotlib Figure and manage the
# layout internally. They return a FacetGrid or similar object.
#
# Key advantages:
#   - Automatic faceting (col=, row=)
#   - Consistent API via `kind=` parameter
#   - Built-in legends
#
# Key limitation:
#   - Cannot be placed onto an existing Axes; they always create a new Figure.
# =============================================================================

def demo_relplot():
    """
    sns.relplot() — Relational plots (scatter + line).

    Parameters:
        data        : DataFrame
        x, y        : column names
        hue         : grouping variable (color)
        size        : grouping variable (marker size)
        style       : grouping variable (marker style)
        kind        : "scatter" (default) | "line"
        col, row    : faceting variables
        col_wrap    : wrap facet columns at this number
        height      : height of each facet (inches)
        aspect      : width = height * aspect
        palette     : color palette name or list
        legend      : "auto" | "brief" | "full" | False
    """
    g = sns.relplot(
        data=tips, x="total_bill", y="tip",
        hue="smoker", style="time", size="size",
        kind="scatter", col="day", col_wrap=2,
        height=3, aspect=1.2, palette="Set2"
    )
    g.set_titles("{col_name}")
    g.set_axis_labels("Total Bill ($)", "Tip ($)")
    g.figure.suptitle("relplot — Scatter with Facets", y=1.02, fontsize=14)
    plt.tight_layout()
    plt.show()


def demo_displot():
    """
    sns.displot() — Distribution plots.

    Parameters:
        data        : DataFrame
        x (or y)    : column name
        hue         : grouping variable
        kind        : "hist" (default) | "kde" | "ecdf"
        rug         : bool — add rug marks
        bins        : number of histogram bins
        stat        : "count" | "frequency" | "probability" | "percent" | "density"
        kde         : bool — overlay KDE on histogram
        fill        : bool — fill the KDE/hist area
        col, row    : faceting variables
        height      : height of each facet
        aspect      : aspect ratio
    """
    g = sns.displot(
        data=tips, x="total_bill", hue="time",
        kind="hist", kde=True, bins=20,
        fill=True, palette="muted",
        height=4, aspect=1.5
    )
    g.figure.suptitle("displot — Histogram + KDE", y=1.02)
    plt.show()


def demo_catplot():
    """
    sns.catplot() — Categorical plots.

    Parameters:
        data        : DataFrame
        x, y        : column names (one categorical, one numeric)
        hue         : grouping variable
        kind        : "strip" | "swarm" | "box" | "violin" | "boxen" |
                      "point" | "bar" | "count"
        order       : list — order for categorical axis
        col, row    : faceting variables
        height      : height of each facet
        aspect      : aspect ratio
        dodge       : bool — separate hue groups
        orient      : "v" | "h"
    """
    g = sns.catplot(
        data=tips, x="day", y="total_bill",
        hue="smoker", kind="box",
        order=["Thur", "Fri", "Sat", "Sun"],
        height=5, aspect=1.3, palette="pastel"
    )
    g.figure.suptitle("catplot — Box Plot by Day", y=1.02)
    plt.show()


def demo_lmplot():
    """
    sns.lmplot() — Linear model (regression) plot.

    Parameters:
        data        : DataFrame
        x, y        : column names
        hue         : grouping variable
        col, row    : faceting variables
        order       : polynomial order (1=linear, 2=quadratic, …)
        logistic    : bool — fit logistic regression
        robust      : bool — use robust regression
        ci          : confidence interval (0–100 or None)
        scatter_kws : dict of kwargs for scatter points
        line_kws    : dict of kwargs for regression line
        height      : height of each facet
        aspect      : aspect ratio
    """
    g = sns.lmplot(
        data=tips, x="total_bill", y="tip",
        hue="smoker", col="time",
        ci=95, height=4, aspect=1.2,
        scatter_kws={"alpha": 0.6}, line_kws={"lw": 2},
        palette="dark"
    )
    g.figure.suptitle("lmplot — Regression with Facets", y=1.02)
    plt.show()


def demo_pairplot():
    """
    sns.pairplot() — Pairwise relationship matrix.

    Parameters:
        data        : DataFrame
        hue         : grouping variable
        vars        : list of column names to include
        diag_kind   : "auto" | "hist" | "kde" | None
        kind        : "scatter" | "kde" | "hist" | "reg"
        corner      : bool — show only lower triangle
        palette     : color palette
        plot_kws    : dict of kwargs for off-diagonal plots
        diag_kws    : dict of kwargs for diagonal plots
        markers     : list of marker styles per hue level
    """
    g = sns.pairplot(
        data=iris, hue="species",
        vars=["sepal_length", "sepal_width", "petal_length", "petal_width"],
        diag_kind="kde", corner=True,
        palette="husl", plot_kws={"alpha": 0.6}
    )
    g.figure.suptitle("pairplot — Iris Dataset", y=1.02)
    plt.show()


def demo_jointplot():
    """
    sns.jointplot() — Bivariate plot with marginal distributions.

    Parameters:
        data        : DataFrame
        x, y        : column names
        hue         : grouping variable
        kind        : "scatter" | "kde" | "hist" | "hex" | "reg" | "resid"
        height      : size of the figure (square)
        ratio       : ratio of joint to marginal axes sizes
        marginal_kws: dict of kwargs for marginal plots
    """
    g = sns.jointplot(
        data=tips, x="total_bill", y="tip",
        hue="time", kind="kde",
        height=6, palette="Set1"
    )
    g.figure.suptitle("jointplot — KDE", y=1.02)
    plt.show()


# =============================================================================
# 2. AXES-LEVEL FUNCTIONS — Relational
# =============================================================================
# Axes-level functions draw onto a specific matplotlib Axes.
# They can be embedded into any subplot layout.
# =============================================================================

def demo_scatterplot():
    """
    sns.scatterplot()

    Parameters:
        data, x, y, hue, size, style, palette, alpha, markers, legend, ax
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.scatterplot(
        data=tips, x="total_bill", y="tip",
        hue="day", size="size", style="time",
        palette="deep", alpha=0.7, ax=ax
    )
    ax.set_title("scatterplot — Tips Data")
    plt.tight_layout()
    plt.show()


def demo_lineplot():
    """
    sns.lineplot()

    Parameters:
        data, x, y, hue, size, style, palette, dashes, markers,
        estimator, ci/errorbar, sort, ax
    """
    fmri = sns.load_dataset("fmri")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.lineplot(
        data=fmri, x="timepoint", y="signal",
        hue="event", style="region",
        markers=True, dashes=False,
        errorbar="sd", ax=ax
    )
    ax.set_title("lineplot — fMRI Signals")
    plt.tight_layout()
    plt.show()


# =============================================================================
# 3. AXES-LEVEL FUNCTIONS — Categorical
# =============================================================================

def demo_barplot():
    """
    sns.barplot()

    Parameters:
        data, x, y, hue, order, hue_order, estimator (default=mean),
        errorbar, ci, orient, color, palette, saturation, dodge, ax
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.barplot(
        data=tips, x="day", y="total_bill",
        hue="sex", estimator="mean",
        errorbar="sd", palette="muted",
        order=["Thur", "Fri", "Sat", "Sun"], ax=ax
    )
    ax.set_title("barplot — Average Bill by Day")
    plt.tight_layout()
    plt.show()


def demo_countplot():
    """
    sns.countplot()

    Parameters:
        data, x (or y for horizontal), hue, order, palette, dodge, ax
    """
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(
        data=titanic, x="class", hue="survived",
        palette="pastel", ax=ax
    )
    ax.set_title("countplot — Titanic Survival by Class")
    plt.tight_layout()
    plt.show()


def demo_boxplot():
    """
    sns.boxplot()

    Parameters:
        data, x, y, hue, order, orient, width, dodge, fliersize,
        whis, palette, linewidth, ax
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.boxplot(
        data=tips, x="day", y="total_bill",
        hue="time", palette="Set2",
        width=0.6, linewidth=1.2, ax=ax
    )
    ax.set_title("boxplot — Bill Distribution")
    plt.tight_layout()
    plt.show()


def demo_violinplot():
    """
    sns.violinplot()

    Parameters:
        data, x, y, hue, order, bw_method, cut, scale, inner,
        split, dodge, palette, ax
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.violinplot(
        data=tips, x="day", y="total_bill",
        hue="sex", split=True,
        inner="quart", palette="muted", ax=ax
    )
    ax.set_title("violinplot — Split by Sex")
    plt.tight_layout()
    plt.show()


def demo_stripplot():
    """
    sns.stripplot()

    Parameters:
        data, x, y, hue, order, jitter, dodge, orient, palette, size, alpha, ax
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        hue="smoker", dodge=True, jitter=True,
        alpha=0.5, palette="bright", ax=ax
    )
    ax.set_title("stripplot — Jittered Points")
    plt.tight_layout()
    plt.show()


def demo_swarmplot():
    """
    sns.swarmplot()

    Parameters:
        data, x, y, hue, order, dodge, orient, palette, size, ax
        NOTE: swarmplot can be slow with large datasets.
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.swarmplot(
        data=tips, x="day", y="total_bill",
        hue="time", dodge=True,
        palette="dark", size=4, ax=ax
    )
    ax.set_title("swarmplot — Non-overlapping Points")
    plt.tight_layout()
    plt.show()


# =============================================================================
# 4. AXES-LEVEL FUNCTIONS — Distribution
# =============================================================================

def demo_histplot():
    """
    sns.histplot()

    Parameters:
        data, x (or y), hue, bins, binwidth, stat, kde, element,
        multiple, shrink, fill, palette, ax
        stat options: "count", "frequency", "probability", "percent", "density"
        element options: "bars", "step", "poly"
        multiple options: "layer", "dodge", "stack", "fill"
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.histplot(
        data=tips, x="total_bill", hue="time",
        bins=25, kde=True, element="step",
        stat="density", palette="Set1", ax=ax
    )
    ax.set_title("histplot — Density with KDE")
    plt.tight_layout()
    plt.show()


def demo_kdeplot():
    """
    sns.kdeplot()

    Parameters:
        data, x (and optionally y for 2D), hue, bw_method, bw_adjust,
        fill, common_norm, common_grid, levels (2D), thresh (2D),
        palette, ax
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # 1D KDE
    sns.kdeplot(
        data=tips, x="total_bill", hue="time",
        fill=True, common_norm=False,
        palette="crest", ax=axes[0]
    )
    axes[0].set_title("kdeplot — 1D")

    # 2D KDE
    sns.kdeplot(
        data=tips, x="total_bill", y="tip",
        hue="time", fill=True, levels=5,
        palette="mako", ax=axes[1]
    )
    axes[1].set_title("kdeplot — 2D")
    plt.tight_layout()
    plt.show()


def demo_ecdfplot():
    """
    sns.ecdfplot()

    Parameters:
        data, x, hue, stat ("proportion" | "count"), complementary, palette, ax
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.ecdfplot(
        data=tips, x="total_bill", hue="time",
        stat="proportion", palette="dark", ax=ax
    )
    ax.set_title("ecdfplot — Empirical CDF")
    plt.tight_layout()
    plt.show()


def demo_rugplot():
    """
    sns.rugplot()

    Parameters:
        data, x (or y), hue, height, expand_margins, palette, ax
    """
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.kdeplot(data=tips, x="total_bill", fill=True, ax=ax)
    sns.rugplot(data=tips, x="total_bill", height=0.05, color="red", ax=ax)
    ax.set_title("rugplot — Rug Marks on KDE")
    plt.tight_layout()
    plt.show()


# =============================================================================
# 5. AXES-LEVEL FUNCTIONS — Regression & Matrix
# =============================================================================

def demo_regplot():
    """
    sns.regplot()

    Parameters:
        data, x, y, ci, order, logistic, robust, scatter, fit_reg,
        scatter_kws, line_kws, marker, color, ax
    """
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.regplot(
        data=tips, x="total_bill", y="tip",
        ci=95, scatter_kws={"alpha": 0.4},
        line_kws={"color": "red", "lw": 2}, ax=ax
    )
    ax.set_title("regplot — Linear Regression")
    plt.tight_layout()
    plt.show()


def demo_heatmap():
    """
    sns.heatmap()

    Parameters:
        data        : 2D array or DataFrame
        vmin, vmax  : colorbar range
        cmap        : colormap name
        annot       : bool or array — annotate cells
        fmt         : string format for annotations (e.g., ".1f", "d")
        linewidths  : width of cell dividers
        linecolor   : color of cell dividers
        square      : bool — force square cells
        cbar        : bool — show colorbar
        cbar_kws    : dict for colorbar customization
        mask        : bool array — mask certain cells
        xticklabels : bool or list
        yticklabels : bool or list
        ax          : matplotlib Axes
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(
        flights, annot=True, fmt="d",
        cmap="YlGnBu", linewidths=0.5,
        cbar_kws={"label": "Passengers"}, ax=ax
    )
    ax.set_title("heatmap — Airline Passengers")
    plt.tight_layout()
    plt.show()


# =============================================================================
# 6. STYLING & THEMES
# =============================================================================
#
# set_theme()   — One-stop shop: sets style + context + palette + font.
# set_style()   — Visual style: "white", "dark", "whitegrid", "darkgrid", "ticks"
# set_palette() — Default color cycle: any named palette or list of colors.
# set_context() — Scaling: "paper", "notebook" (default), "talk", "poster"
# despine()     — Remove top/right (or any) spines.
#
# Example:
#   sns.set_theme(style="whitegrid", context="talk", palette="muted",
#                 font="Arial", font_scale=1.1)
# =============================================================================

def demo_styling():
    """Demonstrate different styles and contexts."""
    styles = ["white", "dark", "whitegrid", "darkgrid", "ticks"]

    fig, axes = plt.subplots(1, 5, figsize=(20, 4))
    for ax, style in zip(axes, styles):
        sns.set_style(style)
        sns.barplot(data=tips, x="day", y="total_bill", ax=ax, palette="pastel")
        ax.set_title(f'style="{style}"', fontsize=10)
    plt.suptitle("Seaborn Styles Comparison", fontsize=14)
    plt.tight_layout()
    plt.show()

    # Reset to default
    sns.set_theme()


def demo_contexts():
    """Demonstrate different contexts (scaling)."""
    contexts = ["paper", "notebook", "talk", "poster"]

    for ctx in contexts:
        sns.set_context(ctx)
        fig, ax = plt.subplots(figsize=(5, 3))
        sns.lineplot(data=tips, x="size", y="tip", ax=ax)
        ax.set_title(f'context="{ctx}"')
        plt.tight_layout()
        plt.show()

    # Reset
    sns.set_context("notebook")


# =============================================================================
# 7. COLOR PALETTES — Quick Reference
# =============================================================================
#
# QUALITATIVE (categorical data):
#   "deep", "muted", "bright", "pastel", "dark", "colorblind"
#   "Set1", "Set2", "Set3", "Paired", "tab10", "tab20"
#
# SEQUENTIAL (ordered data, light → dark):
#   "Blues", "Greens", "Reds", "Purples", "Oranges"
#   "viridis", "plasma", "inferno", "magma", "cividis"
#   "rocket", "mako", "flare", "crest"
#
# DIVERGING (data with meaningful center):
#   "vlag", "icefire", "coolwarm", "RdBu", "RdYlGn", "Spectral"
#
# CUSTOM:
#   sns.color_palette("husl", n_colors=8)
#   sns.color_palette("hls", n_colors=8)
#   sns.color_palette(["#e74c3c", "#3498db", "#2ecc71"])
#   sns.light_palette("seagreen", n_colors=6)
#   sns.dark_palette("purple", n_colors=6)
#   sns.blend_palette(["red", "blue"], n_colors=6)
#   sns.diverging_palette(220, 20, as_cmap=True)
# =============================================================================

def demo_palettes():
    """Display a gallery of common palettes."""
    palette_names = [
        "deep", "muted", "bright", "pastel", "dark", "colorblind",
        "Set2", "husl", "rocket", "mako", "flare", "crest",
        "vlag", "icefire", "coolwarm", "viridis"
    ]

    fig, axes = plt.subplots(4, 4, figsize=(14, 8))
    for ax, name in zip(axes.flat, palette_names):
        pal = sns.color_palette(name, n_colors=8)
        sns.palplot(pal)  # Note: palplot creates its own figure
        ax.set_title(name, fontsize=9)
        for i, color in enumerate(pal):
            ax.add_patch(plt.Rectangle((i, 0), 1, 1, color=color))
        ax.set_xlim(0, 8)
        ax.set_ylim(0, 1)
        ax.set_xticks([])
        ax.set_yticks([])
    plt.suptitle("Seaborn Color Palettes", fontsize=14)
    plt.tight_layout()
    plt.show()


# =============================================================================
# 8. COMMON PARAMETER PATTERNS
# =============================================================================
#
#   PARAMETER       DESCRIPTION                          EXAMPLE
#   ──────────────  ──────────────────────────────────   ──────────────────
#   data            DataFrame                            data=df
#   x, y            Column names (strings)               x="col_a", y="col_b"
#   hue             Color-encoding variable              hue="category"
#   size            Size-encoding variable               size="value"
#   style           Marker/dash style variable           style="group"
#   palette         Color palette                        palette="Set2"
#   order           Category order (list)                order=["A","B","C"]
#   orient          Orientation ("v" | "h")              orient="h"
#   ax              Matplotlib Axes object               ax=my_ax
#   legend          Legend display ("auto" | False)       legend=False
#   ci / errorbar   Confidence interval                  errorbar="sd"
#   estimator       Aggregation function                 estimator="mean"
#   col, row        Facet variables                      col="sex"
#   col_wrap        Facet column wrap                    col_wrap=3
#   height          Facet height in inches               height=4
#   aspect          Facet width = height × aspect        aspect=1.2
# =============================================================================


# =============================================================================
# 9. USEFUL SNIPPETS
# =============================================================================

def snippet_correlation_heatmap():
    """Quick correlation heatmap with mask for upper triangle."""
    df = sns.load_dataset("penguins").select_dtypes(include="number")
    corr = df.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))

    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(
        corr, mask=mask, annot=True, fmt=".2f",
        cmap="coolwarm", center=0,
        square=True, linewidths=1, ax=ax
    )
    ax.set_title("Correlation Heatmap (Lower Triangle)")
    plt.tight_layout()
    plt.show()


def snippet_combined_plot():
    """Overlay a boxplot with a stripplot for richer context."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(
        data=tips, x="day", y="total_bill",
        palette="pastel", width=0.5, ax=ax
    )
    sns.stripplot(
        data=tips, x="day", y="total_bill",
        color="0.3", size=3, jitter=True, alpha=0.5, ax=ax
    )
    ax.set_title("Box + Strip Combination Plot")
    plt.tight_layout()
    plt.show()


def snippet_save_high_res():
    """Save a publication-quality figure."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=tips, x="total_bill", kde=True, ax=ax)
    ax.set_title("High-Resolution Export Example")

    # Save in multiple formats
    fig.savefig("output_300dpi.png", dpi=300, bbox_inches="tight")
    fig.savefig("output_vector.svg", format="svg", bbox_inches="tight")
    fig.savefig("output_vector.pdf", format="pdf", bbox_inches="tight")
    print("Saved: output_300dpi.png, output_vector.svg, output_vector.pdf")
    plt.show()


# =============================================================================
# MAIN — Run all demos
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  SEABORN CHEAT SHEET — Interactive Demo")
    print("  Close each plot window to proceed to the next.")
    print("=" * 60)

    # Reset theme for clean start
    sns.set_theme(style="whitegrid", context="notebook", palette="deep")

    demos = [
        ("Figure-level: relplot",        demo_relplot),
        ("Figure-level: displot",        demo_displot),
        ("Figure-level: catplot",        demo_catplot),
        ("Figure-level: lmplot",         demo_lmplot),
        ("Figure-level: pairplot",       demo_pairplot),
        ("Figure-level: jointplot",      demo_jointplot),
        ("Axes-level: scatterplot",      demo_scatterplot),
        ("Axes-level: lineplot",         demo_lineplot),
        ("Axes-level: barplot",          demo_barplot),
        ("Axes-level: countplot",        demo_countplot),
        ("Axes-level: boxplot",          demo_boxplot),
        ("Axes-level: violinplot",       demo_violinplot),
        ("Axes-level: stripplot",        demo_stripplot),
        ("Axes-level: swarmplot",        demo_swarmplot),
        ("Axes-level: histplot",         demo_histplot),
        ("Axes-level: kdeplot",          demo_kdeplot),
        ("Axes-level: ecdfplot",         demo_ecdfplot),
        ("Axes-level: rugplot",          demo_rugplot),
        ("Axes-level: regplot",          demo_regplot),
        ("Axes-level: heatmap",          demo_heatmap),
        ("Styling comparison",           demo_styling),
        ("Palette gallery",             demo_palettes),
        ("Snippet: correlation heatmap", snippet_correlation_heatmap),
        ("Snippet: box + strip combo",   snippet_combined_plot),
    ]

    for name, func in demos:
        print(f"\n>>> {name}")
        func()

    print("\n✅ Cheat sheet complete!")
