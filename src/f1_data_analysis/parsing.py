import pandas as pd

from . import api_client
from . import config


def extract_races(data_pages: list[dict]) -> list[dict]:
    """data_pages stores data from API as a list of dictionary. This function unpack pages into list
    """
    
    races = []
    for race in data_pages:
        races.extend(race["MRData"]["RaceTable"]["Races"])
    return races


def parse_race_results(races:list[dict]) ->pd.DataFrame:
    results_table = pd.json_normalize(data=races, record_path=["Results"], meta=["season","round" ,"raceName"])
   # print(results_table.columns)
    results_table = results_table[config.RACE_RESULTS_COLUMNS]
    return results_table


def main():
    season = 2025
    endpoint = "results"
    constructor = None
    season, endpoint, constructor = api_client.sanitize_input(season, endpoint, constructor)
    api_client.validate_input(season, endpoint, constructor)

    data_book = api_client.fetch_data(season, endpoint, constructor=None)
    races = get_races(data_book)
    results_table = parse_race_results(races)
    print(results_table)
    print(results_table[results_table["Constructor.constructorId"] == constructor])
    

if __name__ == "__main__":
    main()