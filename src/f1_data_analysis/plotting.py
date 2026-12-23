import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_qualifying_position(
    results: pd.DataFrame, season: int, constructors: list[str] | None
) -> None:
    results = results.copy()
    results["race_label"] = results["round"].astype(str) + ": " + results["race_name"]
    count_constructors = results["constructor"].nunique()
    fig, ax = plt.subplots(figsize=(12, 5))
    if count_constructors == 1:
        sns.lineplot(
            data=results, x="race_label", y="position",
            hue="driver_id", marker="o", ax=ax, legend=True,
        )
    elif count_constructors >= 2:
        sns.lineplot(
            data=results, x="race_label", y="position",
            hue="constructor", style="driver_id",
            markers=True, ax=ax, legend=True, dashes=False,
        )
    ax.set_ylim((24, 0),)
    sns.move_legend(ax, "upper left", bbox_to_anchor=(1.01, 1),
                    title=None, frameon=False,
    )
    ax.set_yticks(range(1, 24))
    ax.grid(axis="y", linestyle="--")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    plt.tight_layout()
    if constructors is None:
        fig.savefig(f"{season}_all.png", dpi=600)
    else:
        filename_constructors = "_".join(constructors)
        fig.savefig(f"{season}_{filename_constructors}.png", dpi=600)
