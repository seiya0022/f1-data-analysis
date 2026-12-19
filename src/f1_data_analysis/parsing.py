import pandas as pd

from . import api_client, config


def extract_races(data_pages: list[dict]) -> list[dict]:
    """Unpack list of pages into list of races.
    data_pages stores data from API as a list of dictionary. This function
    will unpack and extract the races section and return as list of races.
    """

    races = []
    for page in data_pages:
        races.extend(page["MRData"]["RaceTable"]["Races"])
    return races


def laptime_to_seconds(lap_time: str) -> float:
    """Convert the given lap_time into seconds float.
    Return NaN if the value is missing or empty."""

    if pd.isna(lap_time) or lap_time.strip() == "":
        return float("nan")
    minutes, seconds = lap_time.strip().split(":")
    time_in_sec = int(minutes) * 60 + float(seconds)
    return time_in_sec


def parse_race_results(races: list[dict]) -> pd.DataFrame:
    """Parse race results into a DataFrame."""

    raw_df = pd.json_normalize(
        data=races, record_path=["Results"], meta=["season", "round", "raceName"]
    )
    race_results = (
        raw_df[config.RACE_RESULTS_COLUMNS.keys()]
        .rename(columns=config.RACE_RESULTS_COLUMNS)
        .astype(config.DATATYPE_TABLE_RESULTS)
    )
    race_results["time_ms"] = pd.to_numeric(race_results["time_ms"])
    return race_results


def parse_qualifying_results(qualifying: list[dict]) -> pd.DataFrame:
    """Parse qualifying results into a DataFrame."""

    raw_df = pd.json_normalize(
        data=qualifying,
        record_path=["QualifyingResults"],
        meta=["season", "round", "raceName"],
    )
    qualifying_results = (
        raw_df[config.QUALIFYING_RESULTS_COLUMNS.keys()]
        .rename(columns=config.QUALIFYING_RESULTS_COLUMNS)
        .astype(config.DATATYPE_TABLE_QUALIFYING)
    )
    qualifying_results[["q1", "q2", "q3"]] = qualifying_results[["q1", "q2", "q3"]].map(
        laptime_to_seconds
    )
    return qualifying_results


def main():
    season = 2025
    endpoint = "qualifying"
    constructor = None
    season, endpoint, constructor = api_client.sanitize_input(
        season, endpoint, constructor
    )
    api_client.validate_input(season, endpoint, constructor)
    data_pages = api_client.fetch_data(season, endpoint, constructor=None)

    if endpoint == "results":
        races = extract_races(data_pages)
        results = parse_race_results(races)

    elif endpoint == "qualifying":
        qualifying = extract_races(data_pages)
        results = parse_qualifying_results(qualifying)

    results.info()


if __name__ == "__main__":
    main()
