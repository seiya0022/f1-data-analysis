import pandas as pd


def filter_by_constructor(
    results: pd.DataFrame, constructor: str | None
) -> pd.DataFrame:
    if constructor is None:
        return results
    constructors = sorted(results["constructor"].unique())
    if constructor not in constructors:
        raise ValueError(
            f"constructor: {constructor} doesn't exist. "
            f"choose constructor from {constructors}"
        )

    results_by_constructor = results[results["constructor"] == constructor]
    return results_by_constructor
