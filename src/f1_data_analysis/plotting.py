import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_position(
    results: pd.DataFrame,
    season: int,
    session: str,
    constructors: list[str] | None,
    quiet: bool,
) -> None:
    results = results.copy()
    results["race_label"] = results["round"].astype(str) + ": " + results["race_name"]
    count_constructors = results["constructor"].nunique()
    fig, ax = plt.subplots(figsize=(12, 5))
    if count_constructors == 1:
        sns.lineplot(
            data=results,
            x="race_label",
            y="position",
            hue="driver_id",
            marker="o",
            ax=ax,
            legend=True,
        )
    elif count_constructors >= 2:
        sns.lineplot(
            data=results,
            x="race_label",
            y="position",
            hue="constructor",
            style="driver_id",
            markers=True,
            ax=ax,
            legend=True,
            dashes=False,
        )
    ax.set_ylim(
        (24, 0),
    )
    sns.move_legend(
        ax,
        "upper left",
        bbox_to_anchor=(1.01, 1),
        title=None,
        frameon=False,
    )

    ax.set_xlabel("")
    ax.set_yticks(range(1, 24))
    ax.grid(axis="y", linestyle="--")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")

    if constructors is None:
        teams = "all"
        fig_name = f"{season}_{session}_position_all.png"
    else:
        teams = " and ".join(constructors)
        filename_constructors = "_".join(constructors)
        fig_name = f"{season}_{session}_position_{filename_constructors}.png"

    ax.set_title(
        f"{session} position in {season} by {teams}", fontsize=15, fontweight="bold"
    )
    plt.tight_layout()
    fig.savefig(fig_name, dpi=600)
    print(f"Figure saved: {fig_name}")
    if not quiet:
        plt.show()
