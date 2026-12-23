BASE_URL = "https://api.jolpi.ca/ergast/f1/"

API_ENDPOINTS = [
    "seasons",
    "circuits",
    "races",
    "constructors",
    "drivers",
    "results",
    "qualifying",
    "pitstops",
    "laps",
    "driverstandings",
    "constructorstandings",
    "status",
]

SESSION_TO_ENDPOINT = {"race": "results", "qualifying": "qualifying"}

LIMIT = 100
SLEEP_TIME = 0.3

RACE_RESULTS_COLUMNS = {
    "Driver.driverId": "driver_id",
    "Driver.code": "driver_code",
    "season": "season",
    "round": "round",
    "raceName": "race_name",
    "grid": "grid",
    "position": "position",
    "Constructor.constructorId": "constructor",
    "status": "status",
    "Time.time": "time_str",
    "Time.millis": "time_ms",
}

QUALIFYING_RESULTS_COLUMNS = {
    "position": "position",
    "Q1": "q1",
    "Q2": "q2",
    "Q3": "q3",
    "Driver.driverId": "driver_id",
    "Driver.code": "driver_code",
    "Constructor.constructorId": "constructor",
    "season": "season",
    "round": "round",
    "raceName": "race_name",
}

DATATYPE_TABLE_RESULTS = {"position": int, "season": int, "round": int, "grid": int}

DATATYPE_TABLE_QUALIFYING = {"position": int, "season": int, "round": int}

LAPTIME_MINUTES_MIN = 0
LAPTIME_MINUTES_MAX = 5
LAPTIME_SECONDS_MIN = 0
LAPTIME_SECONDS_MAX = 60
