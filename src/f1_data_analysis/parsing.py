import pandas as pd

from . import api_client
from . import config


def get_races(data_book: list[dict]) -> list[dict]:

    races = []
    for page in data_book:
        races_in_page = page["MRData"]["RaceTable"]["Races"]
        races.extend(races_in_page)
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