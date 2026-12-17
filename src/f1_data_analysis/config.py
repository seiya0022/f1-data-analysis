BASE_URL = "https://api.jolpi.ca/ergast/f1/"

API_ENDPOINTS = ["seasons", "circuits", "races", "constructors", "drivers",
                 "results", "qualifying","pitstops", "laps", "driverstandings",
                 "constructorstandings", "status",]

LIMIT = 100
SLEEP_TIME = 0.3

RACE_RESULTS_COLUMNS = ["Driver.driverId", "Driver.code", "season", "round", "raceName","grid",
                        "position", "Constructor.constructorId", "status", "positionText", "Time.millis", "Time.time"]