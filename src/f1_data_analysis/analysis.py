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
