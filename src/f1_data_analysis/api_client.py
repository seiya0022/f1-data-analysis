import requests
import time
from . import config



def build_url(season:int, endpoint:str, constructor:str | None = None) -> str: 
    """build url for API request based on the f1 season and constructor user provided"""
    if constructor:
        url = f"{config.BASE_URL}{season}/constructors/{constructor}/{endpoint}/"
    else:
        url = f"{config.BASE_URL}{season}/{endpoint}/"
    return url


def fetch_json(url:str, limit:int=config.LIMIT, offset:int=0) -> dict:
    """send http request to api and get json data"""
    
    headers = {"user-agent": "f1-data-analysis-app/0.0.1"}
    params = {"limit": limit, "offset": offset}
    res = requests.get(url=url, params=params, headers = headers, timeout=5, )
    res.raise_for_status()
    data = res.json()
    return data



def fetch_all_pages(url:str, limit:int=config.LIMIT) -> list[dict]:
    """fetch all pages by calling api and return list of dictionaries"""

    data = fetch_json(url=url, limit=limit)
    total_data_count = int(data['MRData']['total'])
    current_position = limit
    data_book = [data]
    while total_data_count > current_position:
        time.sleep(config.SLEEP_TIME) # pause for short time to avoid rate limitation
        page = fetch_json(url=url, limit=limit, offset=current_position)
        data_book.append(page)
        current_position += limit
    return data_book


    
########### get constructors and seasons through calling api ###################

def get_constructors(season:int) -> list:    
    """get list of constructors according to the season user provided"""

    const_url = f"{config.BASE_URL}{season}/constructors/"
    data = fetch_json(url=const_url, limit=100)
    validate_data(data=data)
    const_list = data['MRData']['ConstructorTable']['Constructors'] # list of constructors dictionaries
    constructors = [constructor['constructorId'] for constructor in const_list]

    return constructors


def get_seasons() -> list:
    """get list of seasons"""

    season_url = f"{config.BASE_URL}seasons/"
    data = fetch_json(url=season_url, limit=100)
    validate_data(data=data)
    season_list = data["MRData"]["SeasonTable"]["Seasons"] # list[dict]
    seasons = [int(season["season"]) for season in season_list]
    return seasons


############## validations section ####################

def sanitize_input(season:int, endpoint:str, constructor:str|None)-> tuple[int, str, str|None]:
    if isinstance(season, str):
        season = season.strip()
        season = int(season)

    endpoint = endpoint.strip().lower()
    
    if constructor:
        constructor = constructor.strip().lower()
    return season, endpoint, constructor


def validate_user_input(season, endpoint:str, constructor:str|None,):
    validate_season(season=season)
    validate_endpoint(endpoint=endpoint)
    if constructor:
        validate_constructor(season=season, constructor=constructor)


def validate_season(season:int):
    seasons = get_seasons()
    if season not in seasons:
        raise ValueError(f"the season: {season} which user provided doesn't exist")


def validate_constructor(season:int, constructor:str):
    constructors = get_constructors(season=season)
    if constructor not in constructors:
        raise ValueError(f"unknown constructor for the season: {constructor!r}")


def validate_endpoint(endpoint:str):
    if endpoint not in config.API_ENDPOINTS:
        raise ValueError(f"unknown endpoint: {endpoint!r}")


def validate_data(data:dict):
    if data['MRData']['total'] == "0":
        raise ValueError(f"data not found. probably the season doesn't exist?")
    else:
        print(f"data count: {data['MRData']['total']}")



def main():

    season = 2023
    endpoint = "qualifying"
    constructor = None

    season, endpoint, constructor = sanitize_input(season=season, endpoint=endpoint, constructor=constructor)
    validate_user_input(season=season, endpoint=endpoint, constructor=constructor)
    url = build_url(season=season, endpoint=endpoint, constructor=constructor)
    data_book = fetch_all_pages(url=url)
    validate_data(data=data_book[0])
    print(data_book)
    print(f"count of data_book pages: {len(data_book)}")
    

if __name__ == "__main__":
    main()