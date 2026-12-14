import requests
from . import config



def build_url(season:int, endpoint:str, constructor:str | None = None) -> str: 

    validate_endpoint(endpoint=endpoint)
    url = f"{config.BASE_URL}{season}/{endpoint}/"
    
    if constructor:
        constructor = constructor.lower().strip()
        validate_constructor(season=season, constructor=constructor)
        url = f"{config.BASE_URL}{season}/constructors/{constructor}/{endpoint}/"
  
    return url


def validate_endpoint(endpoint:str):
    if endpoint not in config.API_ENDPOINTS:
        raise ValueError(f"unknown endpoint: {endpoint!r}")
    else:
        pass


def hit_api(url:str) -> dict:
    headers = {"user-agent": "f1-data-analysis-app/0.0.1"}
    params = {"limit": 100, "offset": 0,}
    res = requests.get(url=url, params=params, headers = headers, timeout=5, )
    res.raise_for_status()
    data = res.json()
    return data


def get_constructors(season:int) -> list:
    """get list of constructors according to the season user provided"""

    const_url = f"{config.BASE_URL}{season}/constructors/"
    data = hit_api(url=const_url)
    validate_data(data=data)
    const_table = data['MRData']['ConstructorTable']['Constructors'] # list of constructors dictionaries
    constructors = [constructor['constructorId'] for constructor in const_table]

    return constructors


def validate_constructor(season:int, constructor:str):
    constructors = get_constructors(season=season)
    if constructor not in constructors:
        raise ValueError(f"unknown constructor for the season: {constructor!r}")


def validate_data(data:dict):
    if data['MRData']['total'] == "0":
        raise ValueError(f"data not found. probably the season doesn't exist?")
    else:
        pass
    



def main():

    season = 2025
    endpoint = "qualifying"
    constructor = "Ferrari"
    url = build_url(season=season, endpoint=endpoint, constructor=constructor)
    data = hit_api(url=url)
    validate_data(data=data)
    print(data['MRData']['RaceTable']['Races'])

if __name__ == "__main__":
    main()