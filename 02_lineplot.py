"""
02_lineplot.py — Line Plots with Seaborn
==========================================

What you'll learn in this file:
    1. Basic line plot with sns.lineplot().
    2. Plotting multiple lines on the same axes.
    3. Using hue, style, and size parameters to encode extra dimensions.
    4. Controlling confidence intervals (ci / errorbar).
    5. Adding markers and adjusting linewidth.
    6. Customizing colors and palettes.
    7. Working with time-series data (the 'flights' dataset).
    8. Using the 'fmri' dataset for grouped line plots.

Datasets used:
    - 'fmri'    : functional MRI signal data (event vs. stim, multiple subjects)
    - 'flights' : monthly airline passenger counts (1949–1960)
    - 'tips'    : restaurant tipping data (for a simple numeric example)

Prerequisites:
    pip install seaborn matplotlib pandas numpy

Author : Seaborn Learner
Date   : 2026
"""

# ============================================================
# Imports
# ============================================================
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Apply a clean theme for all plots in this file
sns.set_theme(style="whitegrid", palette="deep", font_scale=1.1, context="notebook")

# ============================================================
# Load Datasets
# ============================================================
fmri = sns.load_dataset("fmri")       # Functional MRI data
flights = sns.load_dataset("flights")  # Airline passengers
tips = sns.load_dataset("tips")        # Restaurant tips

print("=" * 60)
print("DATASETS LOADED")
print("=" * 60)
print(f"\nfmri   : {fmri.shape}  columns → {list(fmri.columns)}")
print(f"flights: {flights.shape}  columns → {list(flights.columns)}")
print(f"tips   : {tips.shape}  columns → {list(tips.columns)}")
print(fmri.head())


# ============================================================
# Plot 1 — Basic Line Plot
# ============================================================
# sns.lineplot() draws a line chart.  By default it aggregates
# multiple observations at each x-value and shows a 95% confidence
# interval (shaded band) around the mean.
#
# Here we use the 'fmri' dataset which has repeated measurements
# of brain signal at different timepoints.

print("\n" + "=" * 60)
print("PLOT 1: Basic Line Plot (fmri — all data aggregated)")
print("=" * 60)

plt.figure(figsize=(10, 5))
sns.lineplot(
    data=fmri,
    x="timepoint",   # X-axis: timepoint (0–18)
    y="signal"        # Y-axis: brain signal strength
)
plt.title("Basic Line Plot — fMRI Signal Over Time", fontsize=14, fontweight="bold")
plt.xlabel("Timepoint")
plt.ylabel("Signal")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 2 — Multiple Lines with hue
# ============================================================
# The 'hue' parameter splits the data by a categorical variable
# and draws a separate line (with its own color) for each category.
#
# In the fmri dataset, the 'event' column has two categories:
#   "stim" (stimulus) and "cue".

print("\n" + "=" * 60)
print("PLOT 2: Multiple Lines with hue (event type)")
print("=" * 60)

plt.figure(figsize=(10, 5))
sns.lineplot(
    data=fmri,
    x="timepoint",
    y="signal",
    hue="event"        # Draw one line per event type
)
plt.title("Line Plot — Signal by Event Type (hue)", fontsize=14, fontweight="bold")
plt.xlabel("Timepoint")
plt.ylabel("Signal")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 3 — hue + style (dashes vs. solid)
# ============================================================
# 'style' changes the line style (solid, dashed, dotted, …) for
# each category.  Using hue AND style on the SAME variable
# gives both color AND dash-pattern differentiation — great for
# black-and-white printing or colorblind accessibility.
#
# Using them on DIFFERENT variables encodes two dimensions at once.

print("\n" + "=" * 60)
print("PLOT 3: hue + style (event + region)")
print("=" * 60)

plt.figure(figsize=(10, 5))
sns.lineplot(
    data=fmri,
    x="timepoint",
    y="signal",
    hue="event",        # Color by event
    style="region"       # Dash pattern by brain region
)
plt.title("hue='event' + style='region'", fontsize=14, fontweight="bold")
plt.xlabel("Timepoint")
plt.ylabel("Signal")
plt.legend(title="Legend")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 4 — Markers, Linewidth, and Disabling CI
# ============================================================
# Key keyword arguments:
#   markers   : True → add a marker at each data point
#   dashes    : True/False or list of dash patterns
#   linewidth : thickness of the line (default ~1.5)
#   errorbar  : None to remove the confidence band
#               ("ci", 95) for 95% CI  |  ("sd", 1) for ±1 std dev
#               ("pi", 95) for 95% prediction interval
#   estimator : aggregation function (default "mean")

print("\n" + "=" * 60)
print("PLOT 4: Markers, Custom Linewidth, No CI")
print("=" * 60)

plt.figure(figsize=(10, 5))
sns.lineplot(
    data=fmri,
    x="timepoint",
    y="signal",
    hue="event",
    style="event",
    markers=True,       # Add circle/square markers at each point
    dashes=False,        # Don't vary dash patterns (solid lines only)
    linewidth=2.5,       # Thicker lines
    errorbar=None        # Remove the shaded confidence interval
)
plt.title("Markers ON, CI OFF, linewidth=2.5", fontsize=14, fontweight="bold")
plt.xlabel("Timepoint")
plt.ylabel("Signal")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 5 — Time-Series: Flights Dataset (Passengers per Month)
# ============================================================
# The 'flights' dataset records monthly airline passengers.
# We'll plot each year as a separate line using hue="year".
#
# This demonstrates how lineplot handles many categories and
# automatically assigns colors from a sequential palette.

print("\n" + "=" * 60)
print("PLOT 5: Time-Series — Airline Passengers (flights)")
print("=" * 60)
print(flights.head())

plt.figure(figsize=(12, 6))
sns.lineplot(
    data=flights,
    x="month",          # Categorical month names
    y="passengers",     # Number of passengers
    hue="year",         # One line per year
    palette="viridis",  # Sequential palette — light to dark over years
    linewidth=2,
    legend="full"        # Show all year labels in legend
)
plt.title("Airline Passengers per Month (1949–1960)", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Passengers (thousands)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ============================================================
# Plot 6 — Confidence Intervals: sd vs ci vs None
# ============================================================
# Comparing different errorbar modes side by side.
# This is VERY useful for scientific / research plots.
#
# errorbar options:
#   ("ci", 95)  — 95% confidence interval (bootstrap) — DEFAULT
#   ("sd", 1)   — ±1 standard deviation
#   ("pi", 95)  — 95% percentile interval
#   ("se", 1)   — ±1 standard error
#   None        — no error band

print("\n" + "=" * 60)
print("PLOT 6: Comparing Error Band Styles")
print("=" * 60)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 6a — Default 95% CI
sns.lineplot(data=fmri, x="timepoint", y="signal", hue="event",
             errorbar=("ci", 95), ax=axes[0, 0])
axes[0, 0].set_title('errorbar=("ci", 95)  [default]', fontweight="bold")

# 6b — Standard Deviation
sns.lineplot(data=fmri, x="timepoint", y="signal", hue="event",
             errorbar=("sd", 1), ax=axes[0, 1])
axes[0, 1].set_title('errorbar=("sd", 1)', fontweight="bold")

# 6c — Standard Error
sns.lineplot(data=fmri, x="timepoint", y="signal", hue="event",
             errorbar=("se", 1), ax=axes[1, 0])
axes[1, 0].set_title('errorbar=("se", 1)', fontweight="bold")

# 6d — No error band
sns.lineplot(data=fmri, x="timepoint", y="signal", hue="event",
             errorbar=None, ax=axes[1, 1])
axes[1, 1].set_title("errorbar=None", fontweight="bold")

fig.suptitle("Error Band Comparison — fMRI Signal",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 7 — Custom Colors & Sorted Data
# ============================================================
# You can pass explicit colors via the 'palette' parameter using:
#   • A named palette string:   "Set2", "husl", "coolwarm"
#   • A list of hex colors:     ["#e74c3c", "#3498db"]
#   • A dict mapping hue→color: {"stim": "red", "cue": "blue"}

print("\n" + "=" * 60)
print("PLOT 7: Custom Colors with a Dict Palette")
print("=" * 60)

custom_colors = {
    "stim": "#e74c3c",   # Red for stimulus
    "cue":  "#2ecc71"    # Green for cue
}

plt.figure(figsize=(10, 5))
sns.lineplot(
    data=fmri,
    x="timepoint",
    y="signal",
    hue="event",
    palette=custom_colors,   # Apply our custom mapping
    linewidth=2.5,
    markers=True,
    style="event"
)
plt.title("Custom Color Palette (Dict Mapping)", fontsize=14, fontweight="bold")
plt.xlabel("Timepoint")
plt.ylabel("Signal")
plt.tight_layout()
plt.show()


# ============================================================
# Plot 8 — Using size= to Encode a Third Variable
# ============================================================
# The 'size' parameter varies the LINE THICKNESS based on a variable.
# This is useful when you want to encode a numeric or categorical
# third dimension without adding more lines.

print("\n" + "=" * 60)
print("PLOT 8: Using size= for Line Thickness")
print("=" * 60)

# Create a small aggregated dataset for clarity
flights_agg = flights.copy()
# Add a 'decade' column
flights_agg["decade"] = flights_agg["year"].apply(
    lambda y: "1949-1954" if y <= 1954 else "1955-1960"
)

plt.figure(figsize=(12, 6))
sns.lineplot(
    data=flights_agg,
    x="month",
    y="passengers",
    hue="decade",
    size="decade",           # Vary line thickness by decade
    sizes=(1.5, 3.5),        # Min and max line widths
    palette=["#3498db", "#e74c3c"]
)
plt.title("Line Thickness by Decade (size parameter)", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Passengers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ============================================================
# Summary
# ============================================================
print("\n" + "=" * 60)
print("SUMMARY — Key sns.lineplot() Parameters")
print("=" * 60)
print("""
  data       : DataFrame containing your data
  x, y       : Column names for x-axis and y-axis
  hue        : Column to split into multiple colored lines
  style      : Column to vary dash/marker style
  size       : Column to vary line thickness
  markers    : True/False — add markers at data points
  dashes     : True/False — vary dash patterns
  linewidth  : Float — base line thickness
  errorbar   : ("ci",95) | ("sd",1) | ("se",1) | ("pi",95) | None
  estimator  : "mean" | "median" | custom function
  palette    : Color palette name, list, or dict
  legend     : "auto" | "brief" | "full" | False
""")

print("🎉 Done! Move on to 03_barplot.py to learn about bar plots.")


# ============================================================
# Main Guard
# ============================================================
if __name__ == "__main__":
    pass
