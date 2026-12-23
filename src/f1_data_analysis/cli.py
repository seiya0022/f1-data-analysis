from . import analysis, api_client, parsing, plotting


def main():
    season = 2026
    endpoint = "qualifying"
    constructors = ["ferrari", "red_bull"]
    season, endpoint, constructors = api_client.sanitize_input(
        season, endpoint, constructors
    )
    api_client.validate_input(season, endpoint)
    data_pages = api_client.fetch_data(season, endpoint)

    if endpoint == "results":
        races = parsing.extract_races(data_pages)
        results = parsing.parse_race_results(races)

    elif endpoint == "qualifying":
        qualifying = parsing.extract_races(data_pages)
        results = parsing.parse_qualifying_results(qualifying)
    results_by_constructor = analysis.filter_by_constructors(results, constructors)

    plotting.plot_qualifying_position(results_by_constructor, season, constructors)


if __name__ == "__main__":
    main()
