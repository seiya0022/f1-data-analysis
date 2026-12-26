import pandas as pd


def filter_by_constructors(
    results: pd.DataFrame, constructors: list[str] | None
) -> pd.DataFrame:
    if constructors is None:
        return results
    all_constructors = set(results["constructor"])
    if not set(constructors) <= all_constructors:
        unmatch_constructors = sorted(set(constructors) - all_constructors)
        raise ValueError(
            f"constructor: {unmatch_constructors} doesn't exist. "
            f"choose constructor from {sorted(all_constructors)}"
        )

    results_by_constructors = results[results["constructor"].isin(constructors)]
    return results_by_constructors


def remove_unfinished_positions(race_results: pd.DataFrame) -> pd.DataFrame:
    status_to_keep = ["Finished", "Lapped"]
    race_results = race_results[race_results["status"].isin(status_to_keep)]
    return race_results


def summarize_positions(
    results: pd.DataFrame, session: str
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Index, list[str]]:
    positions = results.pivot(
        columns="driver_id", index=["round", "race_name"], values="position"
    )
    drivers = positions.count().nlargest(2).index
    sub_drivers = sorted(set(results["driver_id"]) - set(drivers))
    positions["position_gap"] = positions[drivers[0]] - positions[drivers[1]]
    mean_position = positions[drivers].mean()
    count_races = positions[drivers].count()
    driver0_win = (positions["position_gap"] < 0).sum()
    driver1_win = (positions["position_gap"] > 0).sum()
    win_count = pd.Series({drivers[0]: driver0_win, drivers[1]: driver1_win})
    summary = pd.DataFrame(
        {
            "ave_position": mean_position,
            "race_count": count_races,
            "win_count": win_count,
        }
    )
    results = results[results["driver_id"].isin(drivers)]

    if session == "race":
        results["gained_position"] = results["grid"] - results["position"]
        gained_position = results.groupby("driver_id")["gained_position"].mean()
        summary["ave_gained_position"] = gained_position
    return summary, positions, drivers, sub_drivers
