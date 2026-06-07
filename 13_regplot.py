"""
=============================================================================
  SEABORN REGRESSION PLOTS (sns.regplot & sns.residplot)
  Complete Beginner's Guide
=============================================================================

Regression plots combine scatter plots with fitted regression models.
They're essential for exploring linear (and non-linear) relationships
between two numeric variables.

sns.regplot()  — Axes-level: draws on a specific matplotlib Axes
sns.residplot() — Shows the residuals (prediction errors) of a regression

Topics covered:
  1. Basic regression plot (linear fit)
  2. Confidence intervals and ci parameter
  3. Polynomial regression with 'order' parameter
  4. Logistic regression for binary outcomes
  5. Robust regression (resistant to outliers)
  6. Residual plots (sns.residplot)
  7. Customizing with scatter_kws and line_kws
  8. Using the Anscombe dataset

Datasets used: 'tips', 'anscombe'
=============================================================================
"""

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ====================================================================
#  SETUP: Configure Seaborn and Load Datasets
# ====================================================================

sns.set_theme(style="whitegrid", font_scale=1.0)

# Load the tips dataset — restaurant tipping data
# Columns: total_bill, tip, sex, smoker, day, time, size
tips = sns.load_dataset("tips")

# Load the Anscombe's Quartet — 4 datasets with identical summary statistics
# but very different distributions. Great for showing why visualization matters!
# Columns: dataset (I/II/III/IV), x, y
anscombe = sns.load_dataset("anscombe")

print("Tips dataset shape:", tips.shape)
print("Tips columns:", list(tips.columns))
print()
print("Anscombe dataset shape:", anscombe.shape)
print("Anscombe unique datasets:", list(anscombe["dataset"].unique()))
print()


def example_1_basic_regplot():
    """
    EXAMPLE 1: Basic Regression Plot (Linear Fit)
    ------------------------------------------------
    sns.regplot() draws:
      1. A scatter plot of x vs y
      2. A linear regression line (best fit)
      3. A shaded confidence interval around the line

    By default, it fits a simple linear regression (y = mx + b)
    using ordinary least squares (OLS).
    """
    print("=" * 60)
    print("EXAMPLE 1: Basic Regression Plot — Tips")
    print("=" * 60)
    print("Plotting total_bill vs tip with a linear regression line.")
    print("The shaded region shows the 95% confidence interval.")
    print("We expect: as total_bill ↑, tip ↑ (positive relationship).")
    print()

    plt.figure(figsize=(8, 6))

    # regplot automatically fits a linear regression line
    sns.regplot(
        data=tips,
        x="total_bill",    # Independent variable (horizontal axis)
        y="tip",           # Dependent variable (vertical axis)
    )

    plt.title("Total Bill vs Tip — Linear Regression", fontsize=14)
    plt.xlabel("Total Bill ($)")
    plt.ylabel("Tip ($)")
    plt.tight_layout()
    plt.show()


def example_2_confidence_intervals():
    """
    EXAMPLE 2: Confidence Intervals (ci parameter)
    -------------------------------------------------
    The 'ci' parameter controls the confidence interval:
      - ci=95 (default) — 95% confidence interval
      - ci=99          — 99% confidence interval (wider band)
      - ci=None        — no confidence band at all
      - ci=0           — same as None

    The CI is computed using bootstrapping (resampling the data
    many times and fitting the regression each time).
    """
    print("=" * 60)
    print("EXAMPLE 2: Different Confidence Intervals")
    print("=" * 60)
    print("Showing the same regression with different CI values.")
    print("Wider CI = more uncertainty about the true regression line.")
    print()

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # 95% CI (default)
    sns.regplot(data=tips, x="total_bill", y="tip", ci=95, ax=axes[0])
    axes[0].set_title("ci=95 (default)", fontsize=12)

    # 99% CI — wider band means more conservative estimate
    sns.regplot(data=tips, x="total_bill", y="tip", ci=99, ax=axes[1])
    axes[1].set_title("ci=99 (wider)", fontsize=12)

    # No CI — just the line
    sns.regplot(data=tips, x="total_bill", y="tip", ci=None, ax=axes[2])
    axes[2].set_title("ci=None (no band)", fontsize=12)

    plt.suptitle("Confidence Interval Comparison", fontsize=14, y=1.02)
    plt.tight_layout()
    plt.show()


def example_3_polynomial_regression():
    """
    EXAMPLE 3: Polynomial Regression (order parameter)
    ----------------------------------------------------
    Linear regression fits a straight line (y = b0 + b1*x).
    But what if the relationship is curved?

    The 'order' parameter lets you fit a polynomial:
      - order=1 — linear   (y = b0 + b1*x)           [default]
      - order=2 — quadratic (y = b0 + b1*x + b2*x²)
      - order=3 — cubic    (y = b0 + b1*x + b2*x² + b3*x³)
      - etc.

    Higher orders capture more complex curves but risk overfitting.
    """
    print("=" * 60)
    print("EXAMPLE 3: Polynomial Regression")
    print("=" * 60)
    print("Comparing linear (order=1) vs quadratic (order=2) vs")
    print("cubic (order=3) fits on the tips data.")
    print()

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    orders = [1, 2, 3]
    labels = ["Linear (order=1)", "Quadratic (order=2)", "Cubic (order=3)"]

    for ax, order, label in zip(axes, orders, labels):
        sns.regplot(
            data=tips,
            x="total_bill",
            y="tip",
            order=order,     # Polynomial degree
            ax=ax,
        )
        ax.set_title(label, fontsize=12)
        ax.set_xlabel("Total Bill ($)")
        ax.set_ylabel("Tip ($)")

    plt.suptitle("Polynomial Regression — Different Orders", fontsize=14, y=1.02)
    plt.tight_layout()
    plt.show()


def example_4_logistic_regression():
    """
    EXAMPLE 4: Logistic Regression for Binary Outcomes
    -----------------------------------------------------
    When your y variable is binary (0 or 1), a linear regression line
    doesn't make sense — it can predict values outside [0, 1].

    Set logistic=True to fit a logistic regression, which outputs
    probabilities (always between 0 and 1) as an S-shaped curve.

    Example: predicting whether someone is a 'big tipper' (tip > $5)
    based on total_bill.
    """
    print("=" * 60)
    print("EXAMPLE 4: Logistic Regression")
    print("=" * 60)
    print("We create a binary variable 'big_tipper' (tip > $5).")
    print("Logistic regression fits an S-curve (sigmoid) to predict")
    print("the probability of being a big tipper given the bill size.")
    print()

    # Create a binary outcome variable
    tips_logistic = tips.copy()
    tips_logistic["big_tipper"] = (tips["tip"] > 5).astype(int)

    print(f"Big tippers: {tips_logistic['big_tipper'].sum()} out of {len(tips_logistic)}")
    print()

    plt.figure(figsize=(8, 6))
    sns.regplot(
        data=tips_logistic,
        x="total_bill",
        y="big_tipper",
        logistic=True,       # Fit logistic (sigmoid) regression
        ci=95,
        scatter_kws={"alpha": 0.3, "s": 30},  # Semi-transparent points
        line_kws={"color": "red", "linewidth": 2},
    )
    plt.title("Logistic Regression — P(Big Tipper) vs Total Bill", fontsize=14)
    plt.xlabel("Total Bill ($)")
    plt.ylabel("Probability of Being a Big Tipper")
    plt.tight_layout()
    plt.show()


def example_5_robust_regression():
    """
    EXAMPLE 5: Robust Regression
    -------------------------------
    Standard OLS regression is sensitive to outliers — a single extreme
    point can dramatically shift the regression line.

    Set robust=True to use RANSAC or Huber regression, which downweights
    outliers and produces a fit that better represents the majority of
    the data.

    NOTE: robust=True uses statsmodels' RLM (Robust Linear Model).
    It's slower than OLS but much more resistant to outliers.
    """
    print("=" * 60)
    print("EXAMPLE 5: Robust Regression vs Standard OLS")
    print("=" * 60)
    print("We add artificial outliers and compare standard vs robust fits.")
    print("Robust regression is less influenced by extreme values.")
    print()

    # Create data with outliers
    tips_with_outliers = tips.copy()
    # Add a few artificial outliers: huge bills with tiny tips
    outliers = pd.DataFrame({
        "total_bill": [45, 48, 50],
        "tip": [1, 0.5, 1.5],
        "sex": ["Male", "Male", "Male"],
        "smoker": ["No", "No", "No"],
        "day": ["Sun", "Sun", "Sun"],
        "time": ["Dinner", "Dinner", "Dinner"],
        "size": [2, 2, 2],
    })
    tips_with_outliers = pd.concat([tips_with_outliers, outliers], ignore_index=True)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Standard OLS (pulled by outliers)
    sns.regplot(
        data=tips_with_outliers, x="total_bill", y="tip",
        robust=False, ax=axes[0],
    )
    axes[0].set_title("Standard OLS (affected by outliers)", fontsize=12)

    # Robust regression (resistant to outliers)
    sns.regplot(
        data=tips_with_outliers, x="total_bill", y="tip",
        robust=True, ax=axes[1],
    )
    axes[1].set_title("Robust Regression (resists outliers)", fontsize=12)

    plt.suptitle("Robust vs Standard Regression", fontsize=14, y=1.02)
    plt.tight_layout()
    plt.show()


def example_6_residual_plots():
    """
    EXAMPLE 6: Residual Plots (sns.residplot)
    --------------------------------------------
    A residual plot shows the ERRORS of a regression model:
      residual = actual_y - predicted_y

    If the model is a good fit, residuals should:
      ✓ Be randomly scattered around 0
      ✓ Show no obvious pattern

    If you see patterns (curves, fans, clusters), the model is
    missing something — perhaps the relationship is non-linear.
    """
    print("=" * 60)
    print("EXAMPLE 6: Residual Plots")
    print("=" * 60)
    print("Residuals = actual - predicted.")
    print("A good model shows random residuals (no pattern).")
    print("Patterns in residuals suggest the model is wrong.")
    print()

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Left: Basic residual plot (default: linear regression residuals)
    sns.residplot(
        data=tips,
        x="total_bill",
        y="tip",
        ax=axes[0],
    )
    axes[0].set_title("Residuals — Linear Fit", fontsize=12)
    axes[0].set_xlabel("Total Bill ($)")
    axes[0].set_ylabel("Residual (Actual - Predicted)")
    axes[0].axhline(y=0, color="red", linestyle="--", alpha=0.5)

    # Right: Residual plot with lowess smoothing to highlight patterns
    # lowess=True adds a smooth curve through the residuals
    sns.residplot(
        data=tips,
        x="total_bill",
        y="tip",
        lowess=True,         # Add a LOWESS smoother (locally weighted)
        ax=axes[1],
        scatter_kws={"alpha": 0.5},
        line_kws={"color": "red", "linewidth": 2},
    )
    axes[1].set_title("Residuals with LOWESS Smoother", fontsize=12)
    axes[1].set_xlabel("Total Bill ($)")
    axes[1].set_ylabel("Residual")
    axes[1].axhline(y=0, color="gray", linestyle="--", alpha=0.5)

    plt.suptitle("Residual Analysis", fontsize=14, y=1.02)
    plt.tight_layout()
    plt.show()


def example_7_scatter_line_kws():
    """
    EXAMPLE 7: Customizing with scatter_kws and line_kws
    -------------------------------------------------------
    scatter_kws: dict of kwargs passed to plt.scatter()
      - color, alpha, s, edgecolor, marker, etc.

    line_kws: dict of kwargs passed to plt.plot() for the reg line
      - color, linewidth, linestyle, label, etc.

    These give you full control over the plot's appearance.
    """
    print("=" * 60)
    print("EXAMPLE 7: Custom Scatter and Line Styling")
    print("=" * 60)
    print("We make the scatter points teal with white edges,")
    print("and the regression line dark red and dashed.")
    print()

    plt.figure(figsize=(9, 6))

    sns.regplot(
        data=tips,
        x="total_bill",
        y="tip",
        scatter_kws={
            "color": "teal",          # Point color
            "alpha": 0.6,             # Transparency
            "s": 60,                  # Marker size
            "edgecolor": "white",     # White border on points
            "linewidth": 0.8,         # Border thickness
        },
        line_kws={
            "color": "darkred",       # Regression line color
            "linewidth": 2.5,         # Line thickness
            "linestyle": "--",        # Dashed line
            "label": "OLS Fit",       # Label for legend
        },
        ci=95,
    )
    plt.legend(fontsize=11)
    plt.title("Customized Regression Plot", fontsize=14)
    plt.xlabel("Total Bill ($)")
    plt.ylabel("Tip ($)")
    plt.tight_layout()
    plt.show()


def example_8_anscombe_quartet():
    """
    EXAMPLE 8: Anscombe's Quartet
    --------------------------------
    Anscombe's Quartet is a famous set of 4 datasets that have
    IDENTICAL summary statistics (mean, variance, correlation, regression)
    but look completely different when plotted.

    This is THE classic example of why visualization matters —
    statistics alone can be misleading!

    All four datasets have:
      - Same mean of x and y
      - Same variance of x and y
      - Same correlation coefficient
      - Same regression line (y = 3 + 0.5x)
    """
    print("=" * 60)
    print("EXAMPLE 8: Anscombe's Quartet")
    print("=" * 60)
    print("4 datasets with identical statistics but very different shapes!")
    print("This demonstrates why you should ALWAYS visualize your data.")
    print()

    # Print the statistics to prove they're (almost) identical
    for name, group in anscombe.groupby("dataset"):
        print(f"  Dataset {name}: mean_x={group['x'].mean():.1f}, "
              f"mean_y={group['y'].mean():.2f}, "
              f"corr={group['x'].corr(group['y']):.3f}")
    print()

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    axes = axes.flatten()

    datasets = ["I", "II", "III", "IV"]

    for ax, dataset_name in zip(axes, datasets):
        # Filter for this specific dataset
        subset = anscombe[anscombe["dataset"] == dataset_name]

        sns.regplot(
            data=subset,
            x="x",
            y="y",
            ci=None,             # No confidence band for clarity
            ax=ax,
            scatter_kws={"s": 50, "alpha": 0.8},
            line_kws={"color": "red", "linewidth": 2},
        )
        ax.set_title(f"Dataset {dataset_name}", fontsize=13)
        ax.set_xlim(2, 20)
        ax.set_ylim(2, 14)

    plt.suptitle(
        "Anscombe's Quartet — Same Statistics, Different Data!",
        fontsize=15, y=1.02
    )
    plt.tight_layout()
    plt.show()


# ====================================================================
#  MAIN EXECUTION BLOCK
# ====================================================================

if __name__ == "__main__":
    print()
    print("*" * 60)
    print("  SEABORN REGRESSION PLOTS — Complete Tutorial")
    print("  Running 8 examples with detailed explanations")
    print("*" * 60)
    print()

    example_1_basic_regplot()
    example_2_confidence_intervals()
    example_3_polynomial_regression()
    example_4_logistic_regression()
    example_5_robust_regression()
    example_6_residual_plots()
    example_7_scatter_line_kws()
    example_8_anscombe_quartet()

    print()
    print("=" * 60)
    print("  ALL REGRESSION PLOT EXAMPLES COMPLETE!")
    print("=" * 60)
    print()
    print("KEY TAKEAWAYS:")
    print("  1. sns.regplot() = scatter plot + regression line")
    print("  2. 'ci' controls confidence interval (95, 99, or None)")
    print("  3. 'order' fits polynomial curves (2=quadratic, 3=cubic)")
    print("  4. 'logistic=True' for binary outcomes (S-curve)")
    print("  5. 'robust=True' resists outliers")
    print("  6. sns.residplot() checks if your model fits well")
    print("  7. scatter_kws/line_kws customize every visual detail")
    print("  8. ALWAYS visualize! (Anscombe's Quartet lesson)")
    print()
