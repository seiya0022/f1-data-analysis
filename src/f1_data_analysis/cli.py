from . import analysis, api_client, parsing, plotting


def main():
    season = 2026
    endpoint = "qualifying"
    constructor = "Ferrari"
    season, endpoint, constructor = api_client.sanitize_input(
        season, endpoint, constructor
    )
    api_client.validate_input(season, endpoint)
    data_pages = api_client.fetch_data(season, endpoint)

    if endpoint == "results":
        races = parsing.extract_races(data_pages)
        results = parsing.parse_race_results(races)

    elif endpoint == "qualifying":
        qualifying = parsing.extract_races(data_pages)
        results = parsing.parse_qualifying_results(qualifying)
    results_by_constructor = analysis.filter_by_constructor(results, constructor)

    plotting.plot_qualifying_position(results_by_constructor, season, constructor)


if __name__ == "__main__":
    main()
