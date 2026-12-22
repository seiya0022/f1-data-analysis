import pandas as pd
import pytest

from f1_data_analysis.analysis import filter_by_constructor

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

RESULTS_MCLAREN = {
    "position": [4],
    "driver_id": ["norris"],
    "constructor": ["mclaren"],
}


@pytest.mark.parametrize(
    "constructor, expected",
    [
        ("ferrari", RESULTS_FERRARI),
        ("mclaren", RESULTS_MCLAREN),
        ("mercedes", RESULTS_MERCEDES),
    ],
)
def test_filter_by_constructor_valid(constructor, expected):
    results = pd.DataFrame(RESULTS)
    df_expected = pd.DataFrame(expected).reset_index(drop=True)
    results_by_constructor = filter_by_constructor(
        results, constructor).reset_index(drop=True)
    pd.testing.assert_frame_equal(results_by_constructor, df_expected)


def test_filter_by_constructor_none():
    results = pd.DataFrame(RESULTS)
    constructor = None
    results_by_all = filter_by_constructor(results, constructor)
    pd.testing.assert_frame_equal(results_by_all, results)


@pytest.mark.parametrize("constructor", ["redbull", "", "maclaren"])
def test_filter_by_constructor_invalid_raises(constructor):
    results = pd.DataFrame(RESULTS)
    with pytest.raises(ValueError):
        filter_by_constructor(results, constructor)
