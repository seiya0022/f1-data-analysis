import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_qualifying_position(
    results: pd.DataFrame, season: int, constructor: str | None
) -> None:
    results["race_label"] = results["round"].astype(str) + ": " + results["race_name"]

    fig, ax = plt.subplots(figsize=(12, 5))
    sns.lineplot(
        data=results, x="race_label", y="position", hue="driver_id", marker="o", ax=ax
    )
    ax.set_ylim(
        (24, 0),
    )
    ax.set_yticks(range(1, 24))
    ax.grid(axis="y", linestyle="--")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    plt.tight_layout()
    fig.savefig(f"{season}_{constructor}.png", dpi=600)
