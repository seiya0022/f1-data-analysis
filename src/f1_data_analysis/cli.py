import argparse

from . import analysis, api_client, config, parsing, plotting


def parse_args():
    parser = argparse.ArgumentParser(description="F1 data analyzer")
    parser.add_argument("season", type=int, help="season to show, e.g. 2026")
    parser.add_argument(
        "--session",
        default="qualifying",
        type=str.lower,
        help="choose what type of session user wants to see",
        choices=config.SESSION_TO_ENDPOINT.keys(),
    )
    parser.add_argument(
        "--constructors", nargs="+", help="one or more constructors to show"
    )
    parser.add_argument(
        "--quiet", action="store_true", help="do not open the figure window"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    print(f"Fetching {args.season} {args.session} data...")
    season = args.season
    session = args.session
    endpoint = config.SESSION_TO_ENDPOINT[args.session]
    constructors = args.constructors
    endpoint, constructors = api_client.sanitize_input(endpoint, constructors)
    api_client.validate_input(season, endpoint)
    data_pages = api_client.fetch_data(season, endpoint)

    if session == "race":
        races = parsing.extract_races(data_pages)
        results = parsing.parse_race_results(races)

    elif session == "qualifying":
        qualifying = parsing.extract_races(data_pages)
        results = parsing.parse_qualifying_results(qualifying)

    results_by_constructors = analysis.filter_by_constructors(results, constructors)
    plotting.plot_position(
        results_by_constructors, season, session, constructors, args.quiet
    )

    print("Success!")


if __name__ == "__main__":
    main()
