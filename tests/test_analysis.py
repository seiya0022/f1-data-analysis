import pandas as pd
import pytest

from f1_data_analysis.analysis import filter_by_constructors

RESULTS = {
    "position": [1, 2, 3, 4, 5],
    "driver_id": ["russel", "antonelli", "leclerc", "norris", "perez"],
    "constructor": ["mercedes", "mercedes", "ferrari", "mclaren", "audi"],
}

RESULTS_FERRARI = {
    "position": [3],
    "driver_id": ["leclerc"],
    "constructor": ["ferrari"],
}

RESULTS_MERCEDES = {
    "position": [1, 2],
    "driver_id": ["russel", "antonelli"],
    "constructor": ["mercedes", "mercedes"],
}

RESULTS_FERRARI_MCLAREN = {
    "position": [3, 4],
    "driver_id": ["leclerc", "norris"],
    "constructor": ["ferrari", "mclaren"],
}


@pytest.mark.parametrize(
    "constructors, expected",
    [
        (["ferrari"], RESULTS_FERRARI),
        (["mercedes"], RESULTS_MERCEDES),
        (["ferrari", "mclaren"], RESULTS_FERRARI_MCLAREN),
    ],
)
def test_filter_by_constructors_valid(constructors, expected):
    results = pd.DataFrame(RESULTS)
    df_expected = pd.DataFrame(expected).reset_index(drop=True)
    results_by_constructors = filter_by_constructors(
        results, constructors).reset_index(drop=True)
    pd.testing.assert_frame_equal(results_by_constructors, df_expected)


def test_filter_by_constructors_none():
    results = pd.DataFrame(RESULTS)
    constructor = None
    results_by_all = filter_by_constructors(results, constructor)
    pd.testing.assert_frame_equal(results_by_all, results)


@pytest.mark.parametrize("constructors", [["redbull"],
                                          [""],
                                          ["maclaren"],
                                          ["ferrari", ""],
                                          ["maclaren", "ferrarrii"]])
def test_filter_by_constructors_invalid_raises(constructors):
    results = pd.DataFrame(RESULTS)
    with pytest.raises(ValueError):
        filter_by_constructors(results, constructors)
