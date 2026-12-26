import pandas as pd
import pytest

from f1_data_analysis.analysis import (
    filter_by_constructors,
    remove_unfinished_positions,
    summarize_positions,
)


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

RACE_RESULTS = {
    "driver_id": [
        "russell",
        "leclerc",
        "norris",
        "max_verstappen",
        "gasly",
        "sainz",
        "hulkenberg",
        "alonso",
    ],
    "driver_code": ["RUS", "LEC", "NOR", "VER", "GAS", "SAI", "HUL", "ALO"],
    "round": [1, 2, 3, 4, 5, 6, 7, 8],
    "grid": [1, 2, 3, 4, 5, 6, 7, 8],
    "position": [1, 2, 3, 4, 5, 6, 7, 8],
    "season": [2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019],
    "constructor": [
        "mercedes",
        "ferrari",
        "mclaren",
        "red_bull",
        "alpine",
        "williams",
        "audi",
        "aston_martin",
    ],
    "status": [
        "Finished",
        "Lapped",
        "Retired",
        "Did not start",
        "Disqualified",
        "Accident",
        "Undertray",
        "Withdrew",
    ],
}

RACE_RESULTS_EXPECTED = {
    "driver_id": ["russell", "leclerc"],
    "driver_code": ["RUS", "LEC"],
    "round": [1, 2],
    "grid": [1, 2],
    "position": [1, 2],
    "season": [2026, 2025],
    "constructor": ["mercedes", "ferrari"],
    "status": ["Finished", "Lapped"],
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
    results_by_constructors = filter_by_constructors(results, constructors).reset_index(
        drop=True
    )
    pd.testing.assert_frame_equal(results_by_constructors, df_expected)


def test_filter_by_constructors_none():
    results = pd.DataFrame(RESULTS)
    constructor = None
    results_by_all = filter_by_constructors(results, constructor)
    pd.testing.assert_frame_equal(results_by_all, results)


@pytest.mark.parametrize(
    "constructors",
    [["redbull"], [""], ["maclaren"], ["ferrari", ""], ["maclaren", "ferrarrii"]],
)
def test_filter_by_constructors_invalid_raises(constructors):
    results = pd.DataFrame(RESULTS)
    with pytest.raises(ValueError):
        filter_by_constructors(results, constructors)


def test_remove_unfinished_positions():
    race_results = pd.DataFrame(RACE_RESULTS)
    expected = pd.DataFrame(RACE_RESULTS_EXPECTED)
    race_results_removed = remove_unfinished_positions(race_results).reset_index(
        drop=True
    )
    pd.testing.assert_frame_equal(race_results_removed, expected)

RESULTS_TO_SUMMARIZE_QUALIFYING = {
    "round": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
    "race_name": ["r1", "r1", "r2", "r2", "r3", "r3", "r4", "r4", "r5", "r5"],
    "driver_id": ["b", "c", "b", "c", "b", "c", "b", "c", "a", "c"],
    "constructor": ["ferrari"] * 10,
    "position": [3, 4, float("nan"), 4, 5, 6, 7, 8, 15, 13],
}

QUALIFYING_SUMMARY_EXPECTED = {
    "ave_position": [7.0, 5.0],
    "race_count": [5, 3],
    "win_count": [0, 3],
}

SUMMARY_INDEX_EXPECTED = ["c", "b"]

RESULTS_TO_SUMMARIZE_RACE = {
    "round": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
    "race_name": ["r1", "r1", "r2", "r2", "r3", "r3", "r4", "r4", "r5", "r5"],
    "driver_id": ["b", "c", "b", "c", "b", "c", "b", "c", "a", "c"],
    "constructor": ["ferrari"] * 10,
    "position": [3, 4, float("nan"), 4, 5, 6, 7, 8, 15, 13],
    "grid":     [2, 3, 4, 5, 6, 7, 7, 19, 10, 11],
}

RACE_SUMMARY_EXPECTED = {
    "ave_position": [7.0, 5.0],
    "race_count": [5, 3],
    "win_count": [0, 3],
    "ave_gained_position": [2.0 , 0.0],
}

def test_summarize_positions_qualifying():
    results = pd.DataFrame(RESULTS_TO_SUMMARIZE_QUALIFYING)
    summary_expected = pd.DataFrame(data=QUALIFYING_SUMMARY_EXPECTED,
                                    index=SUMMARY_INDEX_EXPECTED)
    summary, _, _, _ = summarize_positions(results, session="qualifying")
    pd.testing.assert_frame_equal(summary, summary_expected)


def test_summarize_positions_race():
    results = pd.DataFrame(RESULTS_TO_SUMMARIZE_RACE)
    summary_expected = pd.DataFrame(data=RACE_SUMMARY_EXPECTED,
                                    index=SUMMARY_INDEX_EXPECTED)
    summary, _, _, _ = summarize_positions(results, session="race")
    pd.testing.assert_frame_equal(summary, summary_expected)
