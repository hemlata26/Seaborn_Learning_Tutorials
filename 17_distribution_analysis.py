"""
Seaborn Distribution Analysis - A Comprehensive Tutorial
==========================================================

This tutorial provides a deep dive into Seaborn's distribution plotting
capabilities. Understanding data distributions is one of the most fundamental
skills in data analysis and statistics.

Seaborn provides two main figure-level functions for distributions:
    1. displot()  - For univariate and bivariate distributions
    2. jointplot() - For bivariate distributions with marginal plots

And several axes-level functions that displot() wraps:
    - histplot()  - Histograms (count or density)
    - kdeplot()   - Kernel Density Estimation (smooth curves)
    - ecdfplot()  - Empirical Cumulative Distribution Function
    - rugplot()   - Rug plots (tick marks for each observation)

Topics Covered:
    1. histplot - Histograms with various options
    2. kdeplot - Smooth density curves
    3. ecdfplot - Cumulative distribution functions
    4. rugplot - Individual observation markers
    5. displot - Unified distribution API with faceting
    6. jointplot - Bivariate distributions with margins
    7. Comparing multiple distributions
    8. Combining distribution plot types

Datasets Used:
    - penguins: Palmer Penguins (species, island, bill/flipper measurements)
    - tips: Restaurant tipping data (total_bill, tip, sex, smoker, day)

Author: Seaborn Learning Series
"""

# ============================================================
# IMPORTS
# ============================================================

import seaborn as sns              # Seaborn for statistical visualization
import matplotlib.pyplot as plt    # Matplotlib for figure control
import numpy as np                 # NumPy for numerical operations
import warnings                    # To suppress unnecessary warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')


def histplot_examples():
    """
    Demonstrate histplot - the modern histogram function in Seaborn.
    """
    # ============================================================
    # SECTION 1: Histograms with histplot()
    # ============================================================

    print("=" * 70)
    print("SECTION 1: Histograms with histplot()")
    print("=" * 70)
    print()
    print("histplot() creates histograms - bar charts showing the frequency")
    print("(count) or density of values in different ranges (bins).")
    print("It replaced the old distplot() function (deprecated in v0.11).")
    print()

    # Load the penguins dataset
    penguins = sns.load_dataset('penguins').dropna()

    # --- Example 1a: Basic histogram ---
    print("Creating a basic histogram of penguin bill length...")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(
        data=penguins,
        x='bill_length_mm',     # Variable to plot
        bins=30,                # Number of bins (bars)
        color='steelblue',      # Bar color
        edgecolor='white',      # Edge color for each bar
        alpha=0.8,              # Transparency
        ax=ax
    )
    ax.set_title('Histogram: Penguin Bill Length Distribution',
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Bill Length (mm)', fontsize=12)
    ax.set_ylabel('Count', fontsize=12)
    plt.tight_layout()
    plt.show()

    # --- Example 1b: Histogram with KDE overlay ---
    # Adding kde=True overlays a smooth density curve on top of the histogram
    print("Creating histogram with KDE overlay, grouped by species...")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(
        data=penguins,
        x='bill_length_mm',
        hue='species',          # Color by species (Adelie, Chinstrap, Gentoo)
        kde=True,               # Add KDE curve on top of histogram
        bins=25,
        alpha=0.5,              # Semi-transparent so overlaps are visible
        palette='viridis',
        ax=ax
    )
    ax.set_title('Histogram + KDE: Bill Length by Species',
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Bill Length (mm)', fontsize=12)
    ax.set_ylabel('Count', fontsize=12)
    plt.tight_layout()
    plt.show()

    # --- Example 1c: Different stat options ---
    # stat can be: 'count', 'density', 'probability', 'frequency', 'percent'
    print("Creating histograms with different stat options...")
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle('Histogram stat Options Compared', fontsize=14,
                 fontweight='bold')

    stats = ['count', 'density', 'probability']
    descriptions = [
        'Count: Raw frequency\n(how many in each bin)',
        'Density: Normalized so\narea under curve = 1',
        'Probability: Normalized\nso bar heights sum to 1'
    ]

    for idx, (stat, desc) in enumerate(zip(stats, descriptions)):
        sns.histplot(
            data=penguins,
            x='bill_length_mm',
            stat=stat,              # Different normalization
            bins=20,
            color=['steelblue', 'coral', 'seagreen'][idx],
            edgecolor='white',
            ax=axes[idx]
        )
        axes[idx].set_title(desc, fontsize=11)
        axes[idx].set_xlabel('Bill Length (mm)')
        axes[idx].set_ylabel(stat.capitalize())

    plt.tight_layout()
    plt.show()

    # --- Example 1d: 2D histogram (bivariate) ---
    print("Creating a 2D histogram (heatmap-style)...")
    fig, ax = plt.subplots(figsize=(10, 7))
    sns.histplot(
        data=penguins,
        x='bill_length_mm',
        y='bill_depth_mm',      # Two variables = 2D histogram
        bins=20,
        cmap='YlOrRd',          # Color map for the heatmap
        cbar=True,              # Show color bar
        ax=ax
    )
    ax.set_title('2D Histogram: Bill Length vs Bill Depth',
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Bill Length (mm)', fontsize=12)
    ax.set_ylabel('Bill Depth (mm)', fontsize=12)
    plt.tight_layout()
    plt.show()


def kdeplot_examples():
    """
    Demonstrate kdeplot - Kernel Density Estimation.
    """
    # ============================================================
    # SECTION 2: KDE Plots with kdeplot()
    # ============================================================

    print("=" * 70)
    print("SECTION 2: KDE Plots with kdeplot()")
    print("=" * 70)
    print()
    print("KDE (Kernel Density Estimation) creates a smooth curve that")
    print("estimates the probability density function of a variable.")
    print("Think of it as a smoothed histogram - instead of discrete bars,")
    print("you get a continuous curve showing where data is concentrated.")
    print()
    print("The 'bandwidth' (bw_adjust) controls smoothness:")
    print("  - Lower values = more detailed, may show noise")
    print("  - Higher values = smoother, may hide features")
    print()

    penguins = sns.load_dataset('penguins').dropna()

    # --- Example 2a: Basic KDE with bandwidth comparison ---
    print("Comparing different bandwidth values...")
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle('KDE Bandwidth Comparison', fontsize=14, fontweight='bold')

    bandwidths = [0.3, 1.0, 2.0]
    for idx, bw in enumerate(bandwidths):
        sns.kdeplot(
            data=penguins,
            x='flipper_length_mm',
            bw_adjust=bw,           # Bandwidth multiplier
            fill=True,              # Fill area under the curve
            color='mediumpurple',
            alpha=0.5,
            ax=axes[idx]
        )
        axes[idx].set_title(f'bw_adjust = {bw}', fontsize=12)
        axes[idx].set_xlabel('Flipper Length (mm)')
        axes[idx].set_ylabel('Density')

    plt.tight_layout()
    plt.show()

    # --- Example 2b: Multi-group KDE ---
    print("Creating multi-group KDE for species comparison...")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.kdeplot(
        data=penguins,
        x='flipper_length_mm',
        hue='species',              # Separate curve per species
        fill=True,                  # Fill area under each curve
        common_norm=False,          # Normalize each group independently
        alpha=0.4,                  # Transparency for overlapping areas
        palette='bright',
        linewidth=2,
        ax=ax
    )
    ax.set_title('KDE: Flipper Length Distribution by Species',
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Flipper Length (mm)', fontsize=12)
    ax.set_ylabel('Density', fontsize=12)
    plt.tight_layout()
    plt.show()

    # --- Example 2c: 2D KDE (contour plot) ---
    print("Creating a 2D KDE contour plot...")
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('2D KDE: Contour Lines vs Filled Contours',
                 fontsize=14, fontweight='bold')

    # Contour lines only
    sns.kdeplot(
        data=penguins,
        x='bill_length_mm',
        y='bill_depth_mm',
        hue='species',
        levels=5,                   # Number of contour levels
        ax=axes[0]
    )
    axes[0].set_title('Contour Lines', fontsize=12)

    # Filled contours (single group for clarity)
    sns.kdeplot(
        data=penguins,
        x='bill_length_mm',
        y='bill_depth_mm',
        fill=True,                  # Fill contours with color
        cmap='Blues',               # Color map
        levels=10,
        thresh=0.05,                # Don't draw very low-density contours
        ax=axes[1]
    )
    axes[1].set_title('Filled Contours', fontsize=12)

    for ax in axes:
        ax.set_xlabel('Bill Length (mm)')
        ax.set_ylabel('Bill Depth (mm)')

    plt.tight_layout()
    plt.show()


def ecdfplot_examples():
    """
    Demonstrate ecdfplot - Empirical Cumulative Distribution Function.
    """
    # ============================================================
    # SECTION 3: ECDF Plots with ecdfplot()
    # ============================================================

    print("=" * 70)
    print("SECTION 3: ECDF Plots with ecdfplot()")
    print("=" * 70)
    print()
    print("ECDF (Empirical Cumulative Distribution Function) shows the")
    print("proportion of observations that fall below each value.")
    print()
    print("How to read an ECDF:")
    print("  - X-axis: data values")
    print("  - Y-axis: proportion of data ≤ that x value (0 to 1)")
    print("  - Steep sections = many data points in that range")
    print("  - Flat sections = few data points in that range")
    print()
    print("ECDF advantages over histograms:")
    print("  - No binning required (no bin size decisions)")
    print("  - Easy to read exact percentiles")
    print("  - Easy to compare multiple distributions")
    print()

    tips = sns.load_dataset('tips')

    # ECDF of total bill, grouped by time
    print("Creating ECDF plot of total bill by meal time...")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.ecdfplot(
        data=tips,
        x='total_bill',
        hue='time',                 # Separate curves for Lunch/Dinner
        palette='Set1',
        linewidth=2,
        ax=ax
    )
    # Add reference lines for median
    ax.axhline(y=0.5, color='gray', linestyle='--', alpha=0.5,
               label='Median (50th percentile)')
    ax.set_title('ECDF: Total Bill Distribution by Meal Time',
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Total Bill ($)', fontsize=12)
    ax.set_ylabel('Proportion', fontsize=12)
    ax.legend()
    plt.tight_layout()
    plt.show()

    print("Reading the ECDF: At any point on the x-axis, the y-value tells")
    print("you what fraction of bills are at or below that amount.")
    print("For example, if the curve crosses y=0.5 at x=$17, that means")
    print("50% of bills are $17 or less (i.e., $17 is the median).")
    print()


def rugplot_examples():
    """
    Demonstrate rugplot - tick marks showing individual observations.
    """
    # ============================================================
    # SECTION 4: Rug Plots with rugplot()
    # ============================================================

    print("=" * 70)
    print("SECTION 4: Rug Plots with rugplot()")
    print("=" * 70)
    print()
    print("Rug plots draw a small tick mark for each observation along")
    print("an axis. They're rarely used alone - instead, they're combined")
    print("with other plots (like KDE or histograms) to show the actual")
    print("data points alongside the estimated distribution.")
    print()

    tips = sns.load_dataset('tips')

    # Combine KDE with rug plot
    print("Creating KDE + Rug plot combination...")
    fig, ax = plt.subplots(figsize=(10, 6))

    # Draw the KDE
    sns.kdeplot(
        data=tips,
        x='total_bill',
        hue='time',
        fill=True,
        alpha=0.3,
        palette='Set2',
        ax=ax
    )

    # Add rug plot on top
    sns.rugplot(
        data=tips,
        x='total_bill',
        hue='time',
        height=0.05,                # Height of rug ticks (fraction of axes)
        palette='Set2',
        alpha=0.5,
        ax=ax
    )

    ax.set_title('KDE + Rug Plot: Total Bill by Meal Time',
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Total Bill ($)', fontsize=12)
    ax.set_ylabel('Density', fontsize=12)
    plt.tight_layout()
    plt.show()

    print("The rug marks at the bottom show exactly where each data point")
    print("falls. Notice how the KDE curve is higher where rug marks are")
    print("dense (many observations) and lower where they are sparse.")
    print()


def displot_examples():
    """
    Demonstrate displot - the unified distribution plotting API.
    """
    # ============================================================
    # SECTION 5: displot() - Unified Distribution API
    # ============================================================

    print("=" * 70)
    print("SECTION 5: displot() - Unified Distribution API")
    print("=" * 70)
    print()
    print("displot() is the figure-level function for distributions,")
    print("similar to how catplot() works for categorical plots.")
    print()
    print("The 'kind' parameter controls the plot type:")
    print("  kind='hist'  -> histplot (default)")
    print("  kind='kde'   -> kdeplot")
    print("  kind='ecdf'  -> ecdfplot")
    print()
    print("Like catplot(), displot() supports col/row faceting!")
    print()

    penguins = sns.load_dataset('penguins').dropna()

    # --- Example 5a: displot with faceting ---
    print("Creating faceted histograms with displot...")
    g = sns.displot(
        data=penguins,
        x='flipper_length_mm',
        col='species',              # One column per species
        kind='hist',                # Histogram
        bins=15,
        kde=True,                   # Add KDE overlay
        color='teal',
        height=4,
        aspect=1.1
    )
    g.figure.suptitle('displot: Flipper Length by Species (Faceted)',
                      y=1.03, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    # --- Example 5b: displot with KDE kind ---
    print("Creating faceted KDE plots with displot...")
    g = sns.displot(
        data=penguins,
        x='body_mass_g',
        hue='sex',                  # Color by sex
        col='species',              # Facet by species
        kind='kde',                 # KDE plot
        fill=True,
        alpha=0.4,
        palette='husl',
        height=4,
        aspect=1.1
    )
    g.figure.suptitle('displot (KDE): Body Mass by Sex and Species',
                      y=1.03, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    # --- Example 5c: displot with ECDF kind ---
    print("Creating faceted ECDF plots with displot...")
    g = sns.displot(
        data=penguins,
        x='bill_depth_mm',
        hue='species',
        kind='ecdf',                # ECDF plot
        palette='dark',
        height=5,
        aspect=1.3
    )
    g.figure.suptitle('displot (ECDF): Bill Depth Distribution by Species',
                      y=1.03, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()


def jointplot_examples():
    """
    Demonstrate jointplot - bivariate distributions with marginal plots.
    """
    # ============================================================
    # SECTION 6: jointplot() - Bivariate with Marginals
    # ============================================================

    print("=" * 70)
    print("SECTION 6: jointplot() - Bivariate with Marginals")
    print("=" * 70)
    print()
    print("jointplot() creates a multi-panel figure showing:")
    print("  - Center: Bivariate plot (relationship between two variables)")
    print("  - Top margin: Distribution of x variable")
    print("  - Right margin: Distribution of y variable")
    print()
    print("The 'kind' parameter options:")
    print("  'scatter' : Scatter plot (default)")
    print("  'kde'     : 2D KDE contour plot")
    print("  'hex'     : Hexagonal bin plot (good for large data)")
    print("  'reg'     : Scatter + regression line")
    print("  'resid'   : Residual plot")
    print()

    penguins = sns.load_dataset('penguins').dropna()
    tips = sns.load_dataset('tips')

    # --- Example 6a: Scatter joint plot ---
    print("Creating scatter joint plot...")
    g = sns.jointplot(
        data=penguins,
        x='bill_length_mm',
        y='bill_depth_mm',
        hue='species',              # Color by species
        kind='scatter',             # Scatter plot in center
        palette='bright',
        height=7,
        alpha=0.7
    )
    g.figure.suptitle('Joint Plot (Scatter): Bill Length vs Depth',
                      y=1.02, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    # --- Example 6b: KDE joint plot ---
    print("Creating KDE joint plot...")
    g = sns.jointplot(
        data=penguins,
        x='flipper_length_mm',
        y='body_mass_g',
        kind='kde',                 # 2D KDE in center
        cmap='Purples',
        fill=True,
        height=7,
        thresh=0.05
    )
    g.figure.suptitle('Joint Plot (KDE): Flipper Length vs Body Mass',
                      y=1.02, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    # --- Example 6c: Hex joint plot ---
    print("Creating hexbin joint plot (great for large datasets)...")
    g = sns.jointplot(
        data=tips,
        x='total_bill',
        y='tip',
        kind='hex',                 # Hexagonal binning
        color='darkgreen',
        height=7,
        gridsize=20                 # Number of hexagons
    )
    g.figure.suptitle('Joint Plot (Hex): Total Bill vs Tip',
                      y=1.02, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    # --- Example 6d: Regression joint plot ---
    print("Creating regression joint plot...")
    g = sns.jointplot(
        data=tips,
        x='total_bill',
        y='tip',
        kind='reg',                 # Regression line in center
        color='coral',
        height=7,
        scatter_kws={'alpha': 0.5}, # Make scatter points semi-transparent
        line_kws={'color': 'red'}   # Red regression line
    )
    g.figure.suptitle('Joint Plot (Reg): Total Bill vs Tip with Regression',
                      y=1.02, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    # --- Example 6e: Residual joint plot ---
    print("Creating residual joint plot...")
    g = sns.jointplot(
        data=tips,
        x='total_bill',
        y='tip',
        kind='resid',               # Residuals from regression
        color='indianred',
        height=7
    )
    g.figure.suptitle('Joint Plot (Resid): Regression Residuals',
                      y=1.02, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    print("Residual plot shows the ERRORS from the regression line.")
    print("If residuals are randomly scattered around 0, the linear model")
    print("is a good fit. Patterns in residuals suggest nonlinearity.")
    print()


def comparing_distributions():
    """
    Show techniques for comparing multiple distributions side by side.
    """
    # ============================================================
    # SECTION 7: Comparing Multiple Distributions
    # ============================================================

    print("=" * 70)
    print("SECTION 7: Comparing Multiple Distributions")
    print("=" * 70)
    print()
    print("Comparing distributions across groups is a core data analysis task.")
    print("Here we show multiple techniques for effective comparison.")
    print()

    penguins = sns.load_dataset('penguins').dropna()

    # Create a comprehensive comparison figure
    fig, axes = plt.subplots(2, 3, figsize=(18, 11))
    fig.suptitle('6 Ways to Compare Distributions Across Groups',
                 fontsize=16, fontweight='bold')

    # Method 1: Overlapping histograms
    sns.histplot(
        data=penguins, x='body_mass_g', hue='species',
        bins=20, alpha=0.4, palette='deep', ax=axes[0, 0]
    )
    axes[0, 0].set_title('1. Overlapping Histograms', fontweight='bold')

    # Method 2: Stacked histograms
    sns.histplot(
        data=penguins, x='body_mass_g', hue='species',
        bins=20, multiple='stack', palette='deep', ax=axes[0, 1]
    )
    axes[0, 1].set_title('2. Stacked Histograms', fontweight='bold')

    # Method 3: KDE overlay
    sns.kdeplot(
        data=penguins, x='body_mass_g', hue='species',
        fill=True, alpha=0.3, common_norm=False, palette='deep',
        ax=axes[0, 2]
    )
    axes[0, 2].set_title('3. KDE Overlay', fontweight='bold')

    # Method 4: ECDF comparison
    sns.ecdfplot(
        data=penguins, x='body_mass_g', hue='species',
        palette='deep', linewidth=2, ax=axes[1, 0]
    )
    axes[1, 0].set_title('4. ECDF Comparison', fontweight='bold')

    # Method 5: Box plot
    sns.boxplot(
        data=penguins, x='species', y='body_mass_g',
        palette='deep', ax=axes[1, 1]
    )
    axes[1, 1].set_title('5. Box Plot', fontweight='bold')

    # Method 6: Violin plot
    sns.violinplot(
        data=penguins, x='species', y='body_mass_g',
        palette='deep', inner='quartile', ax=axes[1, 2]
    )
    axes[1, 2].set_title('6. Violin Plot', fontweight='bold')

    # Improve all axes labels
    for ax in axes.flat:
        ax.set_xlabel('Body Mass (g)')

    plt.tight_layout()
    plt.show()

    print("Each method has strengths:")
    print("  1. Overlapping histograms: See raw counts, but can be cluttered")
    print("  2. Stacked histograms: See total and parts, harder to compare shapes")
    print("  3. KDE: Smooth comparison, but hides individual points")
    print("  4. ECDF: Precise percentile comparison, but less intuitive")
    print("  5. Box plot: Great summary statistics, hides distribution shape")
    print("  6. Violin: Shows full shape + summary, uses more space")
    print()


def combined_distribution_analysis():
    """
    Put it all together: a comprehensive distribution analysis workflow.
    """
    # ============================================================
    # SECTION 8: Combined Distribution Analysis Workflow
    # ============================================================

    print("=" * 70)
    print("SECTION 8: Combined Distribution Analysis Workflow")
    print("=" * 70)
    print()
    print("In practice, you'll combine multiple distribution techniques")
    print("to build a complete picture of your data. Here's how.")
    print()

    tips = sns.load_dataset('tips')

    # --- Comprehensive analysis of the 'tip' variable ---
    print("Performing comprehensive distribution analysis of tip amounts...")

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Comprehensive Distribution Analysis: Tip Amounts',
                 fontsize=16, fontweight='bold')

    # Top-left: Histogram + KDE + Rug
    sns.histplot(
        data=tips, x='tip', bins=20, kde=True,
        color='steelblue', edgecolor='white', alpha=0.7, ax=axes[0, 0]
    )
    sns.rugplot(
        data=tips, x='tip', color='steelblue', alpha=0.3,
        height=0.03, ax=axes[0, 0]
    )
    axes[0, 0].set_title('Histogram + KDE + Rug', fontweight='bold')

    # Top-right: KDE by day
    sns.kdeplot(
        data=tips, x='tip', hue='day', fill=True, alpha=0.3,
        common_norm=False, palette='tab10', ax=axes[0, 1]
    )
    axes[0, 1].set_title('KDE by Day of Week', fontweight='bold')

    # Bottom-left: ECDF by smoker status
    sns.ecdfplot(
        data=tips, x='tip', hue='smoker',
        palette='Set1', linewidth=2, ax=axes[1, 0]
    )
    axes[1, 0].axhline(y=0.5, color='gray', linestyle='--', alpha=0.5)
    axes[1, 0].set_title('ECDF: Smoker vs Non-Smoker', fontweight='bold')

    # Bottom-right: Violin + strip overlay
    sns.violinplot(
        data=tips, x='time', y='tip', hue='sex',
        split=True, inner='quartile', palette='pastel', ax=axes[1, 1]
    )
    axes[1, 1].set_title('Violin: Tips by Time & Sex', fontweight='bold')

    plt.tight_layout()
    plt.show()

    # --- Print summary statistics ---
    print()
    print("Summary Statistics for Tip Amount:")
    print(f"  Mean:     ${tips['tip'].mean():.2f}")
    print(f"  Median:   ${tips['tip'].median():.2f}")
    print(f"  Std Dev:  ${tips['tip'].std():.2f}")
    print(f"  Min:      ${tips['tip'].min():.2f}")
    print(f"  Max:      ${tips['tip'].max():.2f}")
    print(f"  Skewness: {tips['tip'].skew():.2f}")
    print(f"  Kurtosis: {tips['tip'].kurtosis():.2f}")
    print()
    print("Positive skewness indicates the distribution has a right tail")
    print("(some customers leave unusually large tips).")
    print()


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == '__main__':
    # Set a clean style for all plots
    sns.set_theme(style='whitegrid', font_scale=1.0)

    print("╔══════════════════════════════════════════════════════════════╗")
    print("║   Seaborn Distribution Analysis - Comprehensive Tutorial    ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()

    # Run all sections in order
    histplot_examples()
    kdeplot_examples()
    ecdfplot_examples()
    rugplot_examples()
    displot_examples()
    jointplot_examples()
    comparing_distributions()
    combined_distribution_analysis()

    print("=" * 70)
    print("TUTORIAL COMPLETE!")
    print("=" * 70)
    print()
    print("Key Takeaways:")
    print("  1. histplot() is the go-to for basic distribution visualization")
    print("  2. kdeplot() provides smooth density estimates")
    print("  3. ecdfplot() gives precise percentile information")
    print("  4. rugplot() shows individual observations")
    print("  5. displot() is the unified API with faceting support")
    print("  6. jointplot() shows bivariate relationships with margins")
    print("  7. Combine multiple techniques for comprehensive analysis")
    print("  8. Always consider: histogram vs KDE vs ECDF for your use case")
