from . import api_client





def main():
    season = 2003
    endpoint = "qualifying"
    constructor = "Ferrari"

    data_book = api_client.fetch_data(season, endpoint, constructor)
    print(data_book)


if __name__ == "__main__":
    main()