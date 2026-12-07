"""Data Visualization with Matplotlib & Seaborn — InternCircle Project 02.

Generates five publication-ready, colorblind-safe charts and a 2x2 summary
dashboard from the Seaborn `tips` dataset, along with printed summary metrics
and one-line takeaways for each visual.
"""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import seaborn as sns


PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "data" / "tips.csv"
OUTPUT_DIR = PROJECT_DIR / "outputs"

DAY_ORDER = ["Thur", "Fri", "Sat", "Sun"]
TIME_ORDER = ["Lunch", "Dinner"]

# Colorblind-safe Okabe-Ito-inspired custom palette (no red-green pairings)
PALETTE_TIME = {"Lunch": "#0072B2", "Dinner": "#E69F00"}
PALETTE_DAYS = ["#56B4E9", "#0072B2", "#E69F00", "#CC79A7"]
PRIMARY_BLUE = "#0072B2"
ACCENT_ORANGE = "#D55E00"


def configure_style() -> None:
    """Apply consistent theme, typography, and colorblind-safe defaults."""
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update(
        {
            "text.parse_math": False,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#CCCCCC",
            "axes.titleweight": "bold",
            "axes.titlesize": 12.5,
            "axes.labelsize": 10.5,
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "grid.color": "#E6E6E6",
            "grid.linestyle": "-",
            "grid.linewidth": 0.7,
            "legend.frameon": True,
            "legend.facecolor": "white",
            "legend.edgecolor": "#DDDDDD",
        }
    )


def load_tips_dataset() -> pd.DataFrame:
    """Load the `tips` dataset from local cache or Seaborn's online repository."""
    if DATA_PATH.exists():
        df = pd.read_csv(DATA_PATH)
    else:
        df = sns.load_dataset("tips")
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(DATA_PATH, index=False)

    df["day"] = pd.Categorical(df["day"], categories=DAY_ORDER, ordered=True)
    df["time"] = pd.Categorical(df["time"], categories=TIME_ORDER, ordered=True)
    return df


def plot_bill_histogram(df: pd.DataFrame, ax: plt.Axes) -> None:
    """Q1: Plot total bill distribution with a median reference line."""
    sns.histplot(
        data=df,
        x="total_bill",
        bins=20,
        kde=True,
        color=PRIMARY_BLUE,
        edgecolor="white",
        alpha=0.82,
        ax=ax,
    )
    median_bill = df["total_bill"].median()
    ax.axvline(
        median_bill,
        color=ACCENT_ORANGE,
        linestyle="--",
        linewidth=1.8,
        label=f"Median: ${median_bill:.2f}",
    )
    ax.set_xlim(0, df["total_bill"].max() * 1.06)
    ax.set_ylim(0, None)
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("${x:.0f}"))
    ax.set(
        title="Most bills fall under $25 (median $17.80)",
        xlabel="Total Bill (USD)",
        ylabel="Number of Meals",
    )
    ax.legend(loc="upper right")
    sns.despine(ax=ax)


def plot_tips_boxplot(df: pd.DataFrame, ax: plt.Axes) -> None:
    """Q2: Plot tip distribution by day of the week."""
    sns.boxplot(
        data=df,
        x="day",
        y="tip",
        hue="day",
        order=DAY_ORDER,
        palette=PALETTE_DAYS,
        width=0.55,
        legend=False,
        fliersize=4,
        ax=ax,
    )
    ax.set_ylim(0, df["tip"].max() * 1.1)
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:.0f}"))
    ax.set(
        title="Sunday meals earn the highest median tip ($3.15)",
        xlabel="Day of Week",
        ylabel="Tip Amount (USD)",
    )
    sns.despine(ax=ax)


def plot_avg_bill_barchart(df: pd.DataFrame, ax: plt.Axes) -> None:
    """Q3: Plot average total bill by day and meal time, anchored at zero."""
    sns.barplot(
        data=df,
        x="day",
        y="total_bill",
        hue="time",
        order=DAY_ORDER,
        hue_order=TIME_ORDER,
        palette=PALETTE_TIME,
        errorbar=None,
        edgecolor="white",
        ax=ax,
    )
    for container in ax.containers:
        labels = [
            f"${bar.get_height():.2f}" if bar.get_height() > 0 else ""
            for bar in container
        ]
        ax.bar_label(container, labels=labels, padding=3, fontsize=8.5)

    # Explicitly preserve the zero baseline on bar charts
    ax.set_ylim(0, 26)
    ax.axhline(0, color="#444444", linewidth=1.0)
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:.0f}"))
    ax.set(
        title="Weekend dinners bring the highest average bills ($20.44-$21.41)",
        xlabel="Day of Week",
        ylabel="Average Total Bill (USD)",
    )
    ax.legend(title="Meal Time", loc="upper left")
    sns.despine(ax=ax)


def plot_bill_vs_tip_scatter(df: pd.DataFrame, ax: plt.Axes) -> None:
    """Q4: Plot total bill vs. tip colored by meal time with trend line."""
    sns.scatterplot(
        data=df,
        x="total_bill",
        y="tip",
        hue="time",
        hue_order=TIME_ORDER,
        palette=PALETTE_TIME,
        alpha=0.82,
        s=55,
        edgecolor="white",
        linewidth=0.5,
        ax=ax,
    )
    sns.regplot(
        data=df,
        x="total_bill",
        y="tip",
        scatter=False,
        ci=None,
        color="#333333",
        line_kws={"linestyle": "--", "linewidth": 1.6, "label": "Overall trend"},
        ax=ax,
    )
    ax.set_xlim(0, df["total_bill"].max() * 1.06)
    ax.set_ylim(0, df["tip"].max() * 1.1)
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("${x:.0f}"))
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:.0f}"))
    ax.set(
        title="Larger bills bring higher tips across both Lunch and Dinner",
        xlabel="Total Bill (USD)",
        ylabel="Tip Amount (USD)",
    )
    ax.legend(title="Meal Time", loc="upper left")
    sns.despine(ax=ax)


def plot_correlation_heatmap(df: pd.DataFrame, ax: plt.Axes) -> pd.DataFrame:
    """Q5: Compute and plot annotated correlation matrix for numeric columns."""
    corr = df.select_dtypes("number").corr()
    pretty_labels = {
        "total_bill": "Total Bill (USD)",
        "tip": "Tip (USD)",
        "size": "Party Size",
    }
    corr_display = corr.rename(index=pretty_labels, columns=pretty_labels)

    sns.heatmap(
        corr_display,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        vmin=0,
        vmax=1,
        square=True,
        linewidths=0.8,
        linecolor="white",
        cbar_kws={"shrink": 0.82, "label": "Pearson r"},
        ax=ax,
    )
    ax.set_title("Total bill and tip share the strongest correlation (r = 0.68)")
    ax.tick_params(axis="x", rotation=15)
    ax.tick_params(axis="y", rotation=0)
    return corr


def save_individual_charts(df: pd.DataFrame) -> pd.DataFrame:
    """Generate and save each of the five individual charts at 150 dpi."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    charts = [
        ("01_bill_distribution_histogram.png", (8, 5), plot_bill_histogram),
        ("02_tips_by_day_boxplot.png", (8, 5), plot_tips_boxplot),
        ("03_avg_bill_by_day_time_barchart.png", (8.5, 5.2), plot_avg_bill_barchart),
        ("04_bill_vs_tip_scatterplot.png", (8.5, 5.2), plot_bill_vs_tip_scatter),
    ]
    for filename, figsize, plot_fn in charts:
        fig, ax = plt.subplots(figsize=figsize)
        plot_fn(df, ax)
        plt.tight_layout()
        fig.savefig(OUTPUT_DIR / filename, dpi=150)
        plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5.5))
    corr = plot_correlation_heatmap(df, ax)
    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / "05_correlation_heatmap.png", dpi=150)
    plt.close(fig)
    return corr


def save_dashboard(df: pd.DataFrame) -> None:
    """Create the 2x2 summary dashboard figure and save it at 150 dpi."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    plot_bill_histogram(df, axes[0, 0])
    plot_tips_boxplot(df, axes[0, 1])
    plot_bill_vs_tip_scatter(df, axes[1, 0])
    plot_correlation_heatmap(df, axes[1, 1])

    fig.suptitle(
        "Restaurant Tips Overview: Bills, Days, Meal Times, and Correlations (n = 244)",
        fontsize=15,
        fontweight="bold",
        y=0.99,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(OUTPUT_DIR / "tips_dashboard.png", dpi=150)
    plt.close(fig)


def main() -> None:
    configure_style()
    df = load_tips_dataset()
    corr = save_individual_charts(df)
    save_dashboard(df)

    # Identify strongest off-diagonal correlation
    corr_unstacked = corr.where(~np.eye(len(corr), dtype=bool)).unstack().dropna()
    strongest_pair = corr_unstacked.abs().idxmax()
    strongest_val = corr_unstacked.loc[strongest_pair]

    print(f"Loaded tips dataset: {df.shape[0]} rows, {df.shape[1]} columns")
    print("Saved 5 individual charts and 2x2 dashboard to:", OUTPUT_DIR)
    print(f"Strongest numeric relationship: {strongest_pair[0]} & {strongest_pair[1]} (r = {strongest_val:.2f})")


if __name__ == "__main__":
    main()
