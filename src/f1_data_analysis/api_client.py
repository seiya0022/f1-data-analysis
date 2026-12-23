import time

import requests

from . import config


def build_url(season: int, endpoint: str) -> str:
    """build url for API request based on the f1 season user provided"""

    url = f"{config.BASE_URL}{season}/{endpoint}/"
    return url


def fetch_json(url: str, limit: int = config.LIMIT, offset: int = 0) -> dict:
    """send http request to api and get json data"""

    headers = {"user-agent": "f1-data-analysis-app/0.0.1"}
    params = {"limit": limit, "offset": offset}
    res = requests.get(url=url, params=params, headers=headers, timeout=5)
    res.raise_for_status()
    data = res.json()
    return data


def fetch_all_pages(url: str, limit: int = config.LIMIT) -> list[dict]:
    """fetch all pages by calling api and return list of dictionaries"""

    data = fetch_json(url, limit)
    total_data_count = int(data["MRData"]["total"])
    current_position = limit
    data_pages = [data]
    while total_data_count > current_position:
        time.sleep(config.SLEEP_TIME)  # pause for short time to avoid rate limitation
        page = fetch_json(url, limit, offset=current_position)
        data_pages.append(page)
        current_position += limit
    return data_pages


def get_seasons() -> list[int]:
    """Get list of seasons."""

    season_url = f"{config.BASE_URL}seasons/"
    data = fetch_json(url=season_url)
    validate_data(data)
    season_list = data["MRData"]["SeasonTable"]["Seasons"]  # list[dict]
    seasons = [int(season["season"]) for season in season_list]
    return seasons


def sanitize_input(
    endpoint: str, constructors: list[str] | None
) -> tuple[str, list[str] | None]:

    endpoint = endpoint.strip().lower()

    if constructors:
        constructors = [(constructor
                         .strip()
                         .lower()
                         .replace(" ", "_")
                         ) for constructor in constructors]
    return endpoint, constructors


def validate_input(season, endpoint: str) -> None:
    validate_season(season)
    validate_endpoint(endpoint)


def validate_season(season: int) -> None:
    seasons = get_seasons()
    if season not in seasons:
        raise ValueError(f"the season: {season} which user provided doesn't exist")


def validate_endpoint(endpoint: str) -> None:
    if endpoint not in config.API_ENDPOINTS:
        raise ValueError(f"unknown endpoint: {endpoint!r}")


def validate_data(data: dict) -> None:
    if data["MRData"]["total"] == "0":
        raise ValueError("data not found. probably the season doesn't exist?")


def fetch_data(season: int, endpoint: str) -> list[dict]:
    """This function fetch whole data through calling api."""

    url = build_url(season, endpoint)
    data_pages = fetch_all_pages(url)
    validate_data(data=data_pages[0])
    return data_pages
