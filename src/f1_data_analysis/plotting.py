import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_position(
    results: pd.DataFrame,
    season: int,
    session: str,
    constructors: str,
    quiet: bool,
) -> None:
    results = results.copy()
    results["race_label"] = results["round"].astype(str) + ": " + results["race_name"]
    fig, ax = plt.subplots(figsize=(12, 5))

    sns.lineplot(
        data=results,
        x="race_label",
        y="position",
        hue="driver_id",
        marker="o",
        ax=ax,
        legend=True,
    )

    ax.set_ylim((24, 0))
    sns.move_legend(
        ax, "upper left", bbox_to_anchor=(1.01, 1), title=None, frameon=False
    )
    ax.set_xlabel("")
    ax.set_yticks(range(1, 24))
    ax.grid(axis="y", linestyle="--")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    fig_name = f"{season}_position_{session}_{constructors}.png"
    ax.set_title(
        f"{session} position in {season} by {constructors}",
        fontsize=15,
        fontweight="bold",
    )
    plt.tight_layout()
    fig.savefig(fig_name, dpi=600)
    print(f"Figure saved: {fig_name}")
    if not quiet:
        plt.show()


def plot_position_gap(
    positions: pd.DataFrame,
    session: str,
    season: int,
    constructor: str,
    drivers: pd.Index,
    quiet: bool,
) -> None:
    positions = positions.copy().reset_index()
    positions["race_label"] = (
        positions["round"].astype(str) + ": " + positions["race_name"]
    )
    fig, ax = plt.subplots(figsize=(8, 8))
    colors = [
        "tab:blue" if position_gap < 0 else "tab:orange"
        for position_gap in positions["position_gap"]
    ]
    ax.barh(positions["race_label"], positions["position_gap"], color=colors)

    ax.set_xlabel(
        f"← {drivers[0]} ahead          {drivers[1]} ahead →", loc="center", fontsize=13
    )
    ax.set_ylim(len(positions), -1)
    limit = positions["position_gap"].abs().max() + 1
    ax.set_xlim(-limit, limit)
    ax.axvline(0, color="black", linewidth=1)
    ax.xaxis.set_major_formatter(lambda x, pos: f"{abs(x):.0f}")

    ax.set_title(
        f"{session} position gap in {season} by {constructor}",
        fontsize=15,
        fontweight="bold",
    )
    fig_name = f"{season}_positiongap_{session}_{constructor}.png"
    plt.tight_layout()
    fig.savefig(fig_name, dpi=600)
    print(f"Figure saved: {fig_name}")

    if not quiet:
        plt.show()
