import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():

    # 1. Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Create scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # 3. Create first line of best fit
    result = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    slope = result.slope
    intercept = result.intercept

    years = np.arange(
        df["Year"].min(),
        2051
    )

    sea_levels = slope * years + intercept

    ax.plot(
        years,
        sea_levels,
        color="red"
    )

    # 4. Create second line of best fit
    recent_df = df[df["Year"] >= 2000]

    recent_result = linregress(
        recent_df["Year"],
        recent_df["CSIRO Adjusted Sea Level"]
    )

    recent_slope = recent_result.slope
    recent_intercept = recent_result.intercept

    recent_years = np.arange(2000, 2051)

    recent_sea_levels = (
        recent_slope * recent_years
        + recent_intercept
    )

    ax.plot(
        recent_years,
        recent_sea_levels,
        color="green"
    )

    # 5. Add labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save plot and return figure
    plt.savefig("sea_level_plot.png")

    return plt.gca()