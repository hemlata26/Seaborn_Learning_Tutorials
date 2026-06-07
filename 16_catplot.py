"""
Seaborn catplot() - The Unified Categorical Plotting API
=========================================================

This tutorial covers Seaborn's catplot() function, which serves as a single,
unified interface for ALL categorical plots. Instead of calling individual
functions like sns.boxplot(), sns.violinplot(), sns.barplot() etc., you can
use sns.catplot() with the 'kind' parameter to create any categorical plot.

catplot() also adds powerful faceting capabilities (splitting plots by
categories into rows and columns), which individual functions don't have
built-in.

Topics Covered:
    1. Introduction to catplot and the 'kind' parameter
    2. Strip plot via catplot (kind='strip')
    3. Swarm plot via catplot (kind='swarm')
    4. Box plot via catplot (kind='box')
    5. Violin plot via catplot (kind='violin')
    6. Boxen plot via catplot (kind='boxen')
    7. Point plot via catplot (kind='point')
    8. Bar plot via catplot (kind='bar')
    9. Count plot via catplot (kind='count')
    10. Faceting with col and row parameters
    11. Controlling height and aspect ratio
    12. Combining multiple features

Datasets Used:
    - tips: Restaurant tipping data (total_bill, tip, sex, smoker, day, time, size)
    - titanic: Titanic passenger data (survived, pclass, sex, age, fare, etc.)

Author: Seaborn Learning Series
"""

# ============================================================
# IMPORTS
# ============================================================

import seaborn as sns              # Seaborn for statistical visualization
import matplotlib.pyplot as plt    # Matplotlib for figure control
import warnings                    # To suppress unnecessary warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')


def catplot_introduction():
    """
    Explain what catplot is and why it's useful.
    """
    # ============================================================
    # SECTION 1: Understanding catplot() - The Unified API
    # ============================================================

    print("=" * 70)
    print("SECTION 1: Understanding catplot() - The Unified API")
    print("=" * 70)
    print()
    print("sns.catplot() is a FIGURE-LEVEL function that provides a unified")
    print("interface to create any categorical plot in Seaborn.")
    print()
    print("Instead of remembering 8 different functions, you just use:")
    print("  sns.catplot(data=df, x='col1', y='col2', kind='<type>')")
    print()
    print("The 'kind' parameter accepts these values:")
    print("  - 'strip'  : Strip plot (jittered scatter)")
    print("  - 'swarm'  : Swarm plot (non-overlapping scatter)")
    print("  - 'box'    : Box plot (quartiles + outliers)")
    print("  - 'violin' : Violin plot (KDE + box)")
    print("  - 'boxen'  : Boxen/Letter-value plot (enhanced box)")
    print("  - 'point'  : Point plot (mean + CI)")
    print("  - 'bar'    : Bar plot (mean + CI)")
    print("  - 'count'  : Count plot (frequency)")
    print()
    print("Key Advantage: catplot() returns a FacetGrid object, which means")
    print("you can easily split your plot across rows and columns using")
    print("the 'col' and 'row' parameters!")
    print()


def strip_plot_example():
    """
    Demonstrate strip plot using catplot (kind='strip').
    Strip plots show individual data points with jitter.
    """
    # ============================================================
    # SECTION 2: Strip Plot via catplot (kind='strip')
    # ============================================================

    print("=" * 70)
    print("SECTION 2: Strip Plot via catplot (kind='strip')")
    print("=" * 70)
    print()
    print("Strip plots display every individual observation as a point.")
    print("'Jitter' adds random horizontal noise so points don't overlap.")
    print("This is the DEFAULT kind if you don't specify one.")
    print()

    # Load the tips dataset - restaurant data with bills, tips, etc.
    tips = sns.load_dataset('tips')

    # --- Example 2a: Basic strip plot ---
    # kind='strip' is actually the default, so these two are equivalent:
    #   sns.catplot(data=tips, x='day', y='total_bill')
    #   sns.catplot(data=tips, x='day', y='total_bill', kind='strip')
    print("Creating a basic strip plot of total bill by day...")
    g = sns.catplot(
        data=tips,              # The DataFrame to plot
        x='day',                # Categorical variable on x-axis
        y='total_bill',         # Numerical variable on y-axis
        kind='strip',           # Plot type: strip (jittered scatter)
        jitter=True,            # Add jitter (True by default)
        alpha=0.7,              # Transparency of points (0=invisible, 1=opaque)
        palette='Set2',         # Color palette
        height=5,               # Height of each facet in inches
        aspect=1.3              # Width = height * aspect
    )
    # Set titles and labels
    g.figure.suptitle('Strip Plot: Total Bill by Day of Week', y=1.02,
                      fontsize=14, fontweight='bold')
    g.set_axis_labels('Day of Week', 'Total Bill ($)')
    plt.tight_layout()
    plt.show()

    # --- Example 2b: Strip plot with hue for grouping ---
    # Adding 'hue' splits data points by another categorical variable
    print("Creating a strip plot with hue (sex) for color grouping...")
    g = sns.catplot(
        data=tips,
        x='day',
        y='total_bill',
        hue='sex',              # Color points by sex (Male/Female)
        kind='strip',
        dodge=True,             # Separate hue groups side by side
        alpha=0.7,
        palette='husl',
        height=5,
        aspect=1.3
    )
    g.figure.suptitle('Strip Plot: Total Bill by Day, Colored by Sex',
                      y=1.02, fontsize=14, fontweight='bold')
    g.set_axis_labels('Day of Week', 'Total Bill ($)')
    plt.tight_layout()
    plt.show()


def swarm_plot_example():
    """
    Demonstrate swarm plot using catplot (kind='swarm').
    Swarm plots arrange points so they don't overlap.
    """
    # ============================================================
    # SECTION 3: Swarm Plot via catplot (kind='swarm')
    # ============================================================

    print("=" * 70)
    print("SECTION 3: Swarm Plot via catplot (kind='swarm')")
    print("=" * 70)
    print()
    print("Swarm plots are like strip plots, but points are adjusted so")
    print("they NEVER overlap. This gives a better sense of the distribution.")
    print("Note: Swarm plots can be slow with very large datasets.")
    print()

    tips = sns.load_dataset('tips')

    print("Creating a swarm plot of tip amount by day and time...")
    g = sns.catplot(
        data=tips,
        x='day',
        y='tip',
        hue='time',             # Color by Lunch/Dinner
        kind='swarm',           # Swarm plot: non-overlapping points
        dodge=True,             # Separate Lunch and Dinner groups
        palette='coolwarm',     # Blue-to-red color palette
        size=4,                 # Size of each point
        height=5,
        aspect=1.4
    )
    g.figure.suptitle('Swarm Plot: Tip Amount by Day and Meal Time',
                      y=1.02, fontsize=14, fontweight='bold')
    g.set_axis_labels('Day of Week', 'Tip Amount ($)')
    plt.tight_layout()
    plt.show()


def box_and_violin_examples():
    """
    Demonstrate box plot and violin plot using catplot.
    """
    # ============================================================
    # SECTION 4: Box Plot via catplot (kind='box')
    # ============================================================

    print("=" * 70)
    print("SECTION 4: Box Plot via catplot (kind='box')")
    print("=" * 70)
    print()
    print("Box plots show the five-number summary:")
    print("  - Minimum (excluding outliers)")
    print("  - Q1 (25th percentile) - bottom of box")
    print("  - Median (50th percentile) - line inside box")
    print("  - Q3 (75th percentile) - top of box")
    print("  - Maximum (excluding outliers)")
    print("  - Outliers shown as individual diamonds/circles")
    print()

    tips = sns.load_dataset('tips')

    # Box plot with faceting by time (Lunch vs Dinner)
    print("Creating box plots of total bill by day, faceted by meal time...")
    g = sns.catplot(
        data=tips,
        x='day',
        y='total_bill',
        hue='sex',              # Separate boxes for Male/Female
        kind='box',             # Box plot
        col='time',             # Create separate columns for Lunch/Dinner
        palette='pastel',       # Soft pastel colors
        height=5,
        aspect=1.0,
        showfliers=True         # Show outlier points
    )
    g.figure.suptitle('Box Plot: Total Bill by Day, Sex, and Meal Time',
                      y=1.05, fontsize=14, fontweight='bold')
    g.set_axis_labels('Day of Week', 'Total Bill ($)')
    plt.tight_layout()
    plt.show()

    # ============================================================
    # SECTION 5: Violin Plot via catplot (kind='violin')
    # ============================================================

    print("=" * 70)
    print("SECTION 5: Violin Plot via catplot (kind='violin')")
    print("=" * 70)
    print()
    print("Violin plots combine a box plot with a KDE (smooth density curve).")
    print("The wider the violin, the more data points at that value.")
    print("They show the full distribution shape, not just summary stats.")
    print()

    # Violin plot with split option
    print("Creating split violin plot to compare smokers vs non-smokers...")
    g = sns.catplot(
        data=tips,
        x='day',
        y='total_bill',
        hue='smoker',           # Compare smokers vs non-smokers
        kind='violin',          # Violin plot
        split=True,             # Split violins: left=No, right=Yes
        inner='quartile',       # Show quartile lines inside violin
        palette='muted',        # Muted color palette
        height=6,
        aspect=1.3
    )
    g.figure.suptitle('Violin Plot: Bill Distribution by Day (Smoker vs Non-Smoker)',
                      y=1.02, fontsize=14, fontweight='bold')
    g.set_axis_labels('Day of Week', 'Total Bill ($)')
    g.add_legend(title='Smoker')
    plt.tight_layout()
    plt.show()


def boxen_plot_example():
    """
    Demonstrate boxen (letter-value) plot using catplot.
    """
    # ============================================================
    # SECTION 6: Boxen Plot via catplot (kind='boxen')
    # ============================================================

    print("=" * 70)
    print("SECTION 6: Boxen Plot via catplot (kind='boxen')")
    print("=" * 70)
    print()
    print("Boxen plots (also called letter-value plots) are an enhanced box plot.")
    print("They show more quantile information by drawing multiple nested boxes.")
    print("Each successive box represents a further subdivision of the data.")
    print("This is especially useful for larger datasets where box plots")
    print("might hide important distribution details.")
    print()

    # Load the titanic dataset for variety
    titanic = sns.load_dataset('titanic')

    print("Creating boxen plot of fare by passenger class...")
    g = sns.catplot(
        data=titanic,
        x='class',              # Passenger class: First, Second, Third
        y='fare',               # Ticket fare
        kind='boxen',           # Boxen/Letter-value plot
        palette='viridis',      # Viridis color palette (colorblind-friendly)
        height=6,
        aspect=1.2
    )
    g.figure.suptitle('Boxen Plot: Fare Distribution by Passenger Class (Titanic)',
                      y=1.02, fontsize=14, fontweight='bold')
    g.set_axis_labels('Passenger Class', 'Fare (£)')
    plt.tight_layout()
    plt.show()


def point_and_bar_examples():
    """
    Demonstrate point plot and bar plot using catplot.
    """
    # ============================================================
    # SECTION 7: Point Plot via catplot (kind='point')
    # ============================================================

    print("=" * 70)
    print("SECTION 7: Point Plot via catplot (kind='point')")
    print("=" * 70)
    print()
    print("Point plots show the MEAN of each category as a point,")
    print("with confidence interval (CI) error bars.")
    print("Connected points make it easy to see trends across categories.")
    print("Great for showing how a metric changes across groups.")
    print()

    tips = sns.load_dataset('tips')

    # Point plot showing mean total bill by day, grouped by sex
    print("Creating point plot of mean total bill by day and sex...")
    g = sns.catplot(
        data=tips,
        x='day',
        y='total_bill',
        hue='sex',
        kind='point',           # Point plot: shows mean + CI
        dodge=True,             # Slightly offset hue groups
        markers=['o', 's'],     # Circle for Male, square for Female
        linestyles=['-', '--'], # Solid for Male, dashed for Female
        palette='dark',
        capsize=0.1,            # Width of CI cap lines
        errorbar='ci',          # Show 95% confidence interval
        height=5,
        aspect=1.3
    )
    g.figure.suptitle('Point Plot: Mean Total Bill by Day and Sex',
                      y=1.02, fontsize=14, fontweight='bold')
    g.set_axis_labels('Day of Week', 'Mean Total Bill ($)')
    plt.tight_layout()
    plt.show()

    # ============================================================
    # SECTION 8: Bar Plot via catplot (kind='bar')
    # ============================================================

    print("=" * 70)
    print("SECTION 8: Bar Plot via catplot (kind='bar')")
    print("=" * 70)
    print()
    print("Bar plots show the MEAN as the height of a bar,")
    print("with confidence interval error bars on top.")
    print("They're one of the most common statistical plots.")
    print()

    titanic = sns.load_dataset('titanic')

    # Bar plot showing survival rate by class and sex
    print("Creating bar plot of survival rate by class and sex...")
    g = sns.catplot(
        data=titanic,
        x='class',
        y='survived',           # 0 or 1, so mean = survival rate
        hue='sex',
        kind='bar',             # Bar plot: shows mean + CI
        palette='rocket',       # Rocket color palette
        alpha=0.85,
        height=5,
        aspect=1.3,
        errorbar='ci'           # 95% confidence interval
    )
    g.figure.suptitle('Bar Plot: Survival Rate by Class and Sex (Titanic)',
                      y=1.02, fontsize=14, fontweight='bold')
    g.set_axis_labels('Passenger Class', 'Survival Rate')
    plt.tight_layout()
    plt.show()


def count_plot_example():
    """
    Demonstrate count plot using catplot (kind='count').
    """
    # ============================================================
    # SECTION 9: Count Plot via catplot (kind='count')
    # ============================================================

    print("=" * 70)
    print("SECTION 9: Count Plot via catplot (kind='count')")
    print("=" * 70)
    print()
    print("Count plots show the NUMBER of observations in each category.")
    print("Unlike bar plots, count plots don't need a y variable - they")
    print("simply count how many rows fall into each category.")
    print("Think of them as a categorical histogram.")
    print()

    titanic = sns.load_dataset('titanic')

    # Count plot showing passenger count by class, embarkation, and survival
    print("Creating count plot of passengers by class and embarkation town...")
    g = sns.catplot(
        data=titanic,
        x='class',
        hue='survived',         # Color by survival status
        col='embark_town',      # Facet by embarkation town
        kind='count',           # Count plot: shows frequency
        palette='Set1',
        height=4,
        aspect=0.9
    )
    g.figure.suptitle('Count Plot: Passengers by Class, Survival & Embarkation',
                      y=1.05, fontsize=14, fontweight='bold')
    g.set_axis_labels('Passenger Class', 'Number of Passengers')
    # Add value annotations on each bar
    for ax in g.axes.flat:
        for container in ax.containers:
            ax.bar_label(container, fontsize=8, padding=2)
    plt.tight_layout()
    plt.show()


def faceting_examples():
    """
    Demonstrate the power of faceting with col and row parameters.
    """
    # ============================================================
    # SECTION 10: Advanced Faceting with col and row
    # ============================================================

    print("=" * 70)
    print("SECTION 10: Advanced Faceting with col and row")
    print("=" * 70)
    print()
    print("One of catplot's BIGGEST advantages over individual plot functions")
    print("is the ability to 'facet' - split your plot into a grid of")
    print("subplots based on categorical variables.")
    print()
    print("Parameters for faceting:")
    print("  col='variable'   -> Create columns for each category")
    print("  row='variable'   -> Create rows for each category")
    print("  col_wrap=N       -> Wrap columns after N plots")
    print("  height=N         -> Height of each facet (inches)")
    print("  aspect=N         -> Width = height * aspect")
    print()

    tips = sns.load_dataset('tips')

    # --- Example 10a: Faceting by both row and col ---
    print("Creating a 2D grid: rows=smoker, cols=time...")
    g = sns.catplot(
        data=tips,
        x='day',
        y='total_bill',
        hue='sex',
        kind='box',
        row='smoker',           # Rows: Yes/No smoker
        col='time',             # Columns: Lunch/Dinner
        palette='Set3',
        height=4,
        aspect=1.2
    )
    g.figure.suptitle('Faceted Box Plots: Row=Smoker, Col=Time',
                      y=1.03, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    # --- Example 10b: Using col_wrap to control layout ---
    print("Creating faceted strip plots with col_wrap=2...")
    g = sns.catplot(
        data=tips,
        x='sex',
        y='tip',
        kind='violin',
        col='day',              # One column per day
        col_wrap=2,             # Wrap after 2 columns (creates 2x2 grid)
        inner='stick',          # Show individual observations as sticks
        palette='magma',
        height=4,
        aspect=1.1
    )
    g.figure.suptitle('Violin Plots: Tip by Sex, Faceted by Day (col_wrap=2)',
                      y=1.03, fontsize=14, fontweight='bold')
    g.set_axis_labels('Sex', 'Tip Amount ($)')
    plt.tight_layout()
    plt.show()


def height_aspect_and_comparison():
    """
    Show height/aspect control and a side-by-side comparison of all kinds.
    """
    # ============================================================
    # SECTION 11: Height, Aspect & Comparison of All Kinds
    # ============================================================

    print("=" * 70)
    print("SECTION 11: Height, Aspect & Comparison of All Kinds")
    print("=" * 70)
    print()
    print("catplot's height and aspect parameters control figure size:")
    print("  height = height of each facet in inches")
    print("  aspect = width/height ratio")
    print("  actual width = height * aspect")
    print()
    print("Let's create a comparison showing multiple catplot kinds")
    print("on the same data so you can see the differences!")
    print()

    tips = sns.load_dataset('tips')

    # Create a comparison figure using matplotlib subplots
    # (catplot creates its own figure, so we'll use axes-level functions
    # for the comparison and explain the difference)
    fig, axes = plt.subplots(2, 4, figsize=(20, 10))
    fig.suptitle('Comparison of All 8 Categorical Plot Types',
                 fontsize=16, fontweight='bold', y=1.02)

    # Define all 8 categorical plot types with their axes-level equivalents
    # catplot kind -> axes-level function mapping:
    #   'strip'  -> sns.stripplot()
    #   'swarm'  -> sns.swarmplot()
    #   'box'    -> sns.boxplot()
    #   'violin' -> sns.violinplot()
    #   'boxen'  -> sns.boxenplot()
    #   'point'  -> sns.pointplot()
    #   'bar'    -> sns.barplot()
    #   'count'  -> sns.countplot()

    plot_funcs = [
        (sns.stripplot,  'Strip Plot\n(kind="strip")'),
        (sns.swarmplot,  'Swarm Plot\n(kind="swarm")'),
        (sns.boxplot,    'Box Plot\n(kind="box")'),
        (sns.violinplot, 'Violin Plot\n(kind="violin")'),
        (sns.boxenplot,  'Boxen Plot\n(kind="boxen")'),
        (sns.pointplot,  'Point Plot\n(kind="point")'),
        (sns.barplot,    'Bar Plot\n(kind="bar")'),
    ]

    palettes = ['Set2', 'husl', 'pastel', 'muted', 'viridis',
                'dark', 'rocket']

    for idx, (func, title) in enumerate(plot_funcs):
        row, col = divmod(idx, 4)
        ax = axes[row][col]
        func(data=tips, x='day', y='total_bill', ax=ax,
             palette=palettes[idx])
        ax.set_title(title, fontsize=10, fontweight='bold')
        ax.set_xlabel('')
        ax.set_ylabel('')

    # Count plot (no y variable)
    ax = axes[1][3]
    sns.countplot(data=tips, x='day', ax=ax, palette='Set1')
    ax.set_title('Count Plot\n(kind="count")', fontsize=10, fontweight='bold')
    ax.set_xlabel('')
    ax.set_ylabel('')

    plt.tight_layout()
    plt.show()

    print()
    print("Summary of when to use each kind:")
    print("  strip/swarm : See individual data points")
    print("  box/boxen   : See summary statistics & outliers")
    print("  violin      : See full distribution shape")
    print("  point/bar   : Compare means across groups")
    print("  count       : Compare frequencies/counts")
    print()


def catplot_vs_individual():
    """
    Show how catplot replaces individual categorical plot functions.
    """
    # ============================================================
    # SECTION 12: catplot() vs Individual Plot Functions
    # ============================================================

    print("=" * 70)
    print("SECTION 12: catplot() vs Individual Plot Functions")
    print("=" * 70)
    print()
    print("Here's a quick reference showing how catplot replaces")
    print("individual functions:")
    print()
    print("  INDIVIDUAL FUNCTION          CATPLOT EQUIVALENT")
    print("  ─────────────────────        ──────────────────────────")
    print("  sns.stripplot(...)           sns.catplot(..., kind='strip')")
    print("  sns.swarmplot(...)           sns.catplot(..., kind='swarm')")
    print("  sns.boxplot(...)             sns.catplot(..., kind='box')")
    print("  sns.violinplot(...)          sns.catplot(..., kind='violin')")
    print("  sns.boxenplot(...)           sns.catplot(..., kind='boxen')")
    print("  sns.pointplot(...)           sns.catplot(..., kind='point')")
    print("  sns.barplot(...)             sns.catplot(..., kind='bar')")
    print("  sns.countplot(...)           sns.catplot(..., kind='count')")
    print()
    print("Key differences:")
    print("  1. Individual functions are AXES-LEVEL (draw on a matplotlib Axes)")
    print("  2. catplot() is FIGURE-LEVEL (creates its own Figure)")
    print("  3. catplot() supports col/row faceting natively")
    print("  4. catplot() returns a FacetGrid, not an Axes")
    print("  5. Use individual functions when combining with other plot types")
    print("  6. Use catplot() when you need faceting or standalone figures")
    print()

    tips = sns.load_dataset('tips')

    # Demonstrate: same plot done both ways
    print("Demonstrating the same plot done two ways...")

    # Way 1: Using catplot (figure-level)
    g = sns.catplot(
        data=tips,
        x='day',
        y='total_bill',
        hue='smoker',
        col='time',
        kind='bar',
        palette='coolwarm',
        height=4,
        aspect=1.1,
        errorbar='ci'
    )
    g.figure.suptitle('Using catplot() - Has Built-in Faceting!',
                      y=1.05, fontsize=14, fontweight='bold')
    g.set_axis_labels('Day', 'Mean Total Bill ($)')
    plt.tight_layout()
    plt.show()

    # Way 2: Using individual function with manual subplots
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
    fig.suptitle('Using barplot() + Manual Subplots - Same Result!',
                 fontsize=14, fontweight='bold')

    for idx, meal_time in enumerate(['Lunch', 'Dinner']):
        subset = tips[tips['time'] == meal_time]
        sns.barplot(
            data=subset,
            x='day',
            y='total_bill',
            hue='smoker',
            ax=axes[idx],
            palette='coolwarm',
            errorbar='ci'
        )
        axes[idx].set_title(f'time = {meal_time}')
        axes[idx].set_xlabel('Day')
        axes[idx].set_ylabel('Mean Total Bill ($)' if idx == 0 else '')
        if idx == 1:
            axes[idx].legend(title='smoker')
        else:
            axes[idx].get_legend().remove()

    plt.tight_layout()
    plt.show()

    print("Both approaches produce similar results, but catplot() is")
    print("more concise and handles the faceting automatically!")
    print()


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == '__main__':
    # Set a clean style for all plots
    sns.set_theme(style='whitegrid', font_scale=1.0)

    print("╔══════════════════════════════════════════════════════════════╗")
    print("║   Seaborn catplot() - The Unified Categorical Plotting API  ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()

    # Run all sections in order
    catplot_introduction()
    strip_plot_example()
    swarm_plot_example()
    box_and_violin_examples()
    boxen_plot_example()
    point_and_bar_examples()
    count_plot_example()
    faceting_examples()
    height_aspect_and_comparison()
    catplot_vs_individual()

    print("=" * 70)
    print("TUTORIAL COMPLETE!")
    print("=" * 70)
    print()
    print("Key Takeaways:")
    print("  1. catplot() is a single function for ALL categorical plots")
    print("  2. Use 'kind' to switch between 8 plot types")
    print("  3. col/row enable powerful faceting without manual subplots")
    print("  4. height/aspect control the size of each facet")
    print("  5. catplot() is figure-level; individual functions are axes-level")
    print("  6. Use catplot() for standalone figures with faceting")
    print("  7. Use axes-level functions when combining plot types")
