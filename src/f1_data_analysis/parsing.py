import pandas as pd

from . import api_client
from . import config


def extract_races(data_pages: list[dict]) -> list[dict]:
    """data_pages stores data from API as a list of dictionary. This function unpack pages into list."""
    
    races = []
    for race in data_pages:
        races.extend(race["MRData"]["RaceTable"]["Races"])
    return races


def parse_race_results(races: list[dict]) -> pd.DataFrame:
    """if user wants to parse races results from list of dictionaries into pandas dataframe, use this function"""

    raw_df = pd.json_normalize(data=races, record_path=["Results"], meta=["season","round" ,"raceName"])
    race_results = raw_df[config.RACE_RESULTS_COLUMNS.keys()].rename(columns=config.RACE_RESULTS_COLUMNS).astype(config.DATATYPE_TABLE_RESULTS)
    race_results["time_ms"] = pd.to_numeric(race_results["time_ms"])
    return race_results

 
def parse_qualifying_results(qualifying: list[dict]) -> pd.DataFrame:
    """If user wants to parse qualifying results from list of dictionaries into pandas dataframe, use this function"""

    raw_df = pd.json_normalize(data=qualifying, record_path=["QualifyingResults"], meta=["season","round" ,"raceName"])
    qualifying_results = raw_df[config.QUALIFYING_RESULTS_COLUMNS.keys()].rename(columns=config.QUALIFYING_RESULTS_COLUMNS).astype(config.DATATYPE_TABLE_QUALIFYING)
    return qualifying_results


def main():
    season = 2025
    endpoint = "results"
    constructor = None
    season, endpoint, constructor = api_client.sanitize_input(season, endpoint, constructor)
    api_client.validate_input(season, endpoint, constructor)
    data_pages = api_client.fetch_data(season, endpoint, constructor=None)
    
    if endpoint == "results":
        races = extract_races(data_pages)
        results = parse_race_results(races)
    
    elif endpoint == "qualifying":
        qualifying = extract_races(data_pages)
        results = parse_qualifying_results(qualifying)

    results.info()
    results.sample(20)

if __name__ == "__main__":
    main()