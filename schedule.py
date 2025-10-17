from datetime import date, timedelta
from pprint import pprint

flight_data = [
    {
        "departure": "skopje",
        "arrival": "venice_treviso",
        "dates": [
            date(2026, 6, 21),
            date(2026, 6, 24),
            date(2026, 6, 28),
            date(2026, 7, 1),
            date(2026, 7, 5),
            date(2026, 7, 8),
            date(2026, 7, 12),
            date(2026, 7, 15),
            date(2026, 7, 19),
            date(2026, 7, 22),
            date(2026, 7, 26),
            date(2026, 7, 29),
            date(2026, 8, 2),
            date(2026, 8, 5),
            date(2026, 8, 9),
            date(2026, 8, 12),
            date(2026, 8, 16),
            date(2026, 8, 19),
            date(2026, 8, 23),
            date(2026, 8, 26),
            date(2026, 8, 30),
            date(2026, 9, 2),
            date(2026, 9, 6),
            date(2026, 9, 9),
        ]
    },
    {
        "departure": "skopje",
        "arrival": "milan",
        "dates": [
            date(2026, 6, 20),
            date(2026, 6, 23),
            date(2026, 6, 25),
            date(2026, 6, 27),
            date(2026, 6, 30),
            date(2026, 7, 2),
            date(2026, 7, 4),
            date(2026, 7, 7),
            date(2026, 7, 9),
            date(2026, 7, 11),
            date(2026, 7, 14),
            date(2026, 7, 16),
            date(2026, 7, 18),
            date(2026, 7, 21),
            date(2026, 7, 23),
            date(2026, 7, 25),
            date(2026, 7, 28),
            date(2026, 7, 30),
            date(2026, 8, 1),
            date(2026, 8, 4),
            date(2026, 8, 6),
            date(2026, 8, 8),
            date(2026, 8, 11),
            date(2026, 8, 13),
            date(2026, 8, 15),
            date(2026, 8, 18),
            date(2026, 8, 20),
            date(2026, 8, 22),
            date(2026, 8, 25),
            date(2026, 8, 27),
            date(2026, 8, 29),
            date(2026, 9, 1),
            date(2026, 9, 3),
            date(2026, 9, 5),
            date(2026, 9, 8),
            date(2026, 9, 10),
            date(2026, 9, 12),
        ]
    },
    {
        "departure": "venice_treviso",
        "arrival": "skopje",
        "dates": [
            date(2026, 6, 24),
            date(2026, 6, 28),
            date(2026, 7, 1),
            date(2026, 7, 5),
            date(2026, 7, 8),
            date(2026, 7, 12),
            date(2026, 7, 15),
            date(2026, 7, 19),
            date(2026, 7, 22),
            date(2026, 7, 26),
            date(2026, 7, 29),
            date(2026, 8, 2),
            date(2026, 8, 5),
            date(2026, 8, 9),
            date(2026, 8, 12),
            date(2026, 8, 16),
            date(2026, 8, 19),
            date(2026, 8, 23),
            date(2026, 8, 26),
            date(2026, 8, 30),
            date(2026, 9, 2),
            date(2026, 9, 6),
            date(2026, 9, 9),
            date(2026, 9, 13),
            date(2026, 9, 16),
            date(2026, 9, 20),
        ]
    },
    {
        "departure": "milan",
        "arrival": "skopje",
        "dates": [
            date(2026, 6, 20),
            date(2026, 6, 23),
            date(2026, 6, 25),
            date(2026, 6, 27),
            date(2026, 6, 30),
            date(2026, 7, 2),
            date(2026, 7, 4),
            date(2026, 7, 7),
            date(2026, 7, 9),
            date(2026, 7, 11),
            date(2026, 7, 14),
            date(2026, 7, 16),
            date(2026, 7, 18),
            date(2026, 7, 21),
            date(2026, 7, 23),
            date(2026, 7, 25),
            date(2026, 7, 28),
            date(2026, 7, 30),
            date(2026, 8, 1),
            date(2026, 8, 4),
            date(2026, 8, 6),
            date(2026, 8, 8),
            date(2026, 8, 11),
            date(2026, 8, 13),
            date(2026, 8, 15),
            date(2026, 8, 18),
            date(2026, 8, 20),
            date(2026, 8, 22),
            date(2026, 8, 25),
            date(2026, 8, 27),
            date(2026, 8, 29),
            date(2026, 9, 1),
            date(2026, 9, 3),
            date(2026, 9, 5),
            date(2026, 9, 8),
            date(2026, 9, 10),
            date(2026, 9, 12),
            date(2026, 9, 15),
            date(2026, 9, 17),
            date(2026, 9, 19),
            date(2026, 9, 22),
        ]
    },
]


hut_data = [
    {
        "hut_name": "rifugio_pederu",
        "start_offset": 2,
        "dates": [
            date(2026, 6, 20),
            date(2026, 6, 30),
            date(2026, 7, 1),
            date(2026, 7, 4),
            date(2026, 7, 18),
            date(2026, 7, 25),
            date(2026, 7, 29),
            date(2026, 8, 1),
            date(2026, 8, 4),
            date(2026, 8, 5),
            date(2026, 8, 11),
            date(2026, 8, 12),
            date(2026, 8, 13),
            date(2026, 8, 14),
            date(2026, 8, 15),
            date(2026, 8, 16),
            date(2026, 8, 17),
            date(2026, 8, 18),
            date(2026, 8, 19),
            date(2026, 8, 20),
            date(2026, 8, 22),
            date(2026, 8, 29),
            date(2026, 9, 1),
            date(2026, 9, 8),
            date(2026, 9, 15),
            date(2026, 9, 19),
        ]
    },
    {
        "hut_name": "rifugio_fanes",
        "start_offset": 2,
        "dates": [
            date(2026, 6, 19),
            date(2026, 6, 23),
            date(2026, 6, 25),
            date(2026, 6, 26),
            date(2026, 6, 27),
            date(2026, 6, 30),
            date(2026, 7, 1),
            date(2026, 7, 2),
            date(2026, 7, 3),
            date(2026, 7, 4),
            date(2026, 7, 11),
            date(2026, 7, 13),
            date(2026, 7, 17),
            date(2026, 7, 18),
            date(2026, 7, 20),
            date(2026, 7, 24),
            date(2026, 7, 28),
            date(2026, 7, 29),
            date(2026, 8, 1),
            date(2026, 8, 2),
            date(2026, 8, 3),
            date(2026, 8, 4),
            date(2026, 8, 6),
            date(2026, 8, 7),
            date(2026, 8, 8),
            date(2026, 8, 9),
            date(2026, 8, 10),
            date(2026, 8, 11),
            date(2026, 8, 12),
            date(2026, 8, 13),
            date(2026, 8, 14),
            date(2026, 8, 16),
            date(2026, 8, 18),
            date(2026, 8, 19),
            date(2026, 8, 20),
            date(2026, 8, 21),
            date(2026, 8, 22),
            date(2026, 8, 23),
            date(2026, 8, 29),
            date(2026, 8, 30),
            date(2026, 8, 31),
            date(2026, 9, 2),
            date(2026, 9, 5),
            date(2026, 9, 8),
            date(2026, 9, 9),
            date(2026, 9, 11),
            date(2026, 9, 12),
            date(2026, 9, 13),
            date(2026, 9, 14),
            date(2026, 9, 15),
            date(2026, 9, 16),
            date(2026, 9, 17),
        ]
    },
    {
        "hut_name": "rifugio_lagazuoi",
        "start_offset": 3,
        "dates": [
            date(2026, 6, 22),
            date(2026, 6, 23),
            date(2026, 6, 26),
            date(2026, 6, 27),
            date(2026, 6, 29),
            date(2026, 7, 4),
            date(2026, 7, 10),
            date(2026, 7, 11),
            date(2026, 7, 13),
            date(2026, 7, 15),
            date(2026, 7, 17),
            date(2026, 7, 19),
            date(2026, 7, 21),
            date(2026, 7, 22),
            date(2026, 7, 24),
            date(2026, 7, 25),
            date(2026, 7, 26),
            date(2026, 7, 28),
            date(2026, 7, 30),
            date(2026, 7, 31),
            date(2026, 8, 1),
            date(2026, 8, 3),
            date(2026, 8, 4),
            date(2026, 8, 5),
            date(2026, 8, 6),
            date(2026, 8, 7),
            date(2026, 8, 8),
            date(2026, 8, 9),
            date(2026, 8, 10),
            date(2026, 8, 11),
            date(2026, 8, 12),
            date(2026, 8, 13),
            date(2026, 8, 14),
            date(2026, 8, 15),
            date(2026, 8, 16),
            date(2026, 8, 17),
            date(2026, 8, 18),
            date(2026, 8, 19),
            date(2026, 8, 20),
            date(2026, 8, 21),
            date(2026, 8, 22),
            date(2026, 8, 23),
            date(2026, 8, 24),
            date(2026, 8, 25),
            date(2026, 8, 27),
            date(2026, 8, 28),
            date(2026, 8, 29),
            date(2026, 8, 31),
            date(2026, 9, 2),
            date(2026, 9, 5),
            date(2026, 9, 7),
            date(2026, 9, 11),
            date(2026, 9, 14),
            date(2026, 9, 15),
            date(2026, 9, 16),
            date(2026, 9, 17),
            date(2026, 9, 18),
        ]
    },
    {
        "hut_name": "rifugio_averau",
        "start_offset": 4,
        "dates": [
            date(2026, 6, 24),
            date(2026, 6, 25),
            date(2026, 6, 26),
            date(2026, 6, 27),
            date(2026, 7, 1),
            date(2026, 7, 14),
            date(2026, 7, 17),
            date(2026, 7, 18),
            date(2026, 7, 20),
            date(2026, 7, 23),
            date(2026, 7, 24),
            date(2026, 7, 26),
            date(2026, 7, 29),
            date(2026, 7, 31),
            date(2026, 8, 1),
            date(2026, 8, 2),
            date(2026, 8, 3),
            date(2026, 8, 5),
            date(2026, 8, 6),
            date(2026, 8, 7),
            date(2026, 8, 8),
            date(2026, 8, 9),
            date(2026, 8, 13),
            date(2026, 8, 14),
            date(2026, 8, 15),
            date(2026, 8, 16),
            date(2026, 8, 17),
            date(2026, 8, 22),
            date(2026, 8, 23),
            date(2026, 8, 25),
            date(2026, 8, 26),
            date(2026, 8, 27),
            date(2026, 8, 28),
            date(2026, 8, 29),
            date(2026, 8, 31),
            date(2026, 9, 1),
            date(2026, 9, 2),
            date(2026, 9, 11),
            date(2026, 9, 12),
            date(2026, 9, 13),
            date(2026, 9, 15),
            date(2026, 9, 16),
            date(2026, 9, 17),
            date(2026, 9, 18),
            date(2026, 9, 19),
            date(2026, 9, 20),
            date(2026, 9, 21),
            date(2026, 9, 22),
            date(2026, 9, 23),
            date(2026, 9, 24),
        ]
    },
    # {
    #     "hut_name": "rifugio_tissi",
    #     "start_offset": 6,
    #     "dates": [
    #     ]
    # },
]

def get_departure_flights(flight_data):
    departures = [flight for flight in flight_data if flight["departure"] == "skopje"]
    return departures

def get_arrival_flights(flight_data):
    arrivals = [flight for flight in flight_data if flight["arrival"] == "skopje"]
    return arrivals


departures = get_departure_flights(flight_data)
arrivals = get_arrival_flights(flight_data)


from datetime import timedelta
from pprint import pprint


def find_possible_trips(flight_data, hut_data):
    # get all departures from skopje
    departures = [f for f in flight_data if f["departure"] == "skopje"]
    # get all arrivals to skopje
    arrivals = [f for f in flight_data if f["arrival"] == "skopje"]

    results = []

    # group huts by start_offset
    huts_by_offset = {}
    for hut in hut_data:
        huts_by_offset.setdefault(hut["start_offset"], []).append(hut)

    # iterate over all departure routes (skopje -> venice, skopje -> milan)
    for dep in departures:
        for dep_date in dep["dates"]:
            huts_ok = True
            hut_schedule = []

            # check offsets one by one
            for offset, huts in huts_by_offset.items():
                hut_date = dep_date + timedelta(days=offset)

                # at least one hut must be available for this offset
                valid_hut = None
                for hut in huts:
                    if hut_date in hut["dates"]:
                        valid_hut = (hut["hut_name"], hut_date)
                        break

                if not valid_hut:
                    huts_ok = False
                    break
                else:
                    hut_schedule.append(valid_hut)

            if not huts_ok:
                continue

            # return date is fixed at offset 10 from departure
            return_date_target = dep_date + timedelta(days=10)

            # check if a return flight exists on that date
            valid_return = None
            for arr in arrivals:
                if return_date_target in arr["dates"]:
                    valid_return = (arr["departure"], return_date_target)
                    break

            if valid_return:
                results.append({
                    "departure_city": dep["arrival"],
                    "departure_date": dep_date,
                    "hut_schedule": hut_schedule,
                    "return_city": valid_return[0],
                    "return_date": valid_return[1],
                })

    return results


trips = find_possible_trips(flight_data, hut_data)
pprint(trips)
