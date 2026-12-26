import argparse

import pandas as pd

from . import analysis, api_client, config, parsing, plotting


def parse_args():
    parser = argparse.ArgumentParser(description="F1 data analyzer")
    parser.add_argument("season", type=int, help="season to show, e.g. 2026")
    parser.add_argument(
        "constructor", type=normalize_constructor, help="team to analyze, e.g. ferrari"
    )
    parser.add_argument(
        "--session",
        default="qualifying",
        type=str.lower,
        choices=config.SESSION_TO_ENDPOINT.keys(),
        help="choose what type of session user wants to see",
    )
    parser.add_argument(
        "--quiet", action="store_true", help="do not open the figure window"
    )
    return parser.parse_args()


def normalize_constructor(constructor: str) -> str:
    constructor = constructor.strip().lower().replace(" ", "_").replace("-", "_")
    return constructor


def print_summary(
    summary: pd.DataFrame,
    season: int,
    session: str,
    constructor: str,
    sub_drivers: list[str],
) -> None:
    a, b = summary.index
    print("\n")
    print(f"{constructor} {session} teammate battle summary in {season}")
    print("============================================================")
    print(
        f"Head-to-head: "
        f"{a} {summary.loc[a, 'win_count']} - {summary.loc[b, 'win_count']} {b}"
    )
    print("============================================================")
    summary = summary.drop(columns="win_count").round(2)
    print(summary.to_string())
    print("============================================================")
    if sub_drivers:
        print(f"Not compared: {', '.join(sub_drivers)}")


def main():
    args = parse_args()
    print(f"Fetching {args.season} {args.session} data...")
    season = args.season
    session = args.session
    endpoint = config.SESSION_TO_ENDPOINT[args.session]
    constructor = args.constructor
    api_client.validate_input(season, endpoint)
    data_pages = api_client.fetch_data(season, endpoint)
    races = parsing.extract_races(data_pages)

    if session == "race":
        results = parsing.parse_race_results(races)
        results["gained_position"] = results["grid"] - results["position"]
        results = analysis.remove_unfinished_positions(results)

    elif session == "qualifying":
        results = parsing.parse_qualifying_results(races)

    results = analysis.filter_by_constructors(results, [constructor])
    summary, positions, drivers, sub_drivers = analysis.summarize_positions(results)
    plotting.plot_position(results, season, session, constructor, args.quiet)
    plotting.plot_position_gap(
        positions, session, season, constructor, drivers, args.quiet
    )
    print_summary(summary, season, session, constructor, sub_drivers)
    print("Analysis End")


if __name__ == "__main__":
    main()
