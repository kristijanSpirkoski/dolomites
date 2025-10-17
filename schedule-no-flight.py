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
    {
        "hut_name": "rifugio_scoiattoli",
        "start_offset": 4,
        "dates": [
            date(2026, 6, 23),
            date(2026, 6, 24),
            date(2026, 7, 8),
            date(2026, 7, 10),
            date(2026, 7, 15),
            date(2026, 7, 24),
            date(2026, 7, 27),
            date(2026, 7, 28),
            date(2026, 7, 29),
            date(2026, 7, 30),
            date(2026, 7, 31),
            date(2026, 8, 1),
            date(2026, 8, 3),
            date(2026, 8, 4),
            date(2026, 8, 5),
            date(2026, 8, 6),
            date(2026, 8, 7),
            date(2026, 8, 8),
            date(2026, 8, 10),
            date(2026, 8, 12),
            date(2026, 8, 14),
            date(2026, 8, 15),
            date(2026, 8, 17),
            date(2026, 8, 18),
            date(2026, 8, 19),
            date(2026, 8, 20),
            date(2026, 8, 21),
            date(2026, 8, 22),
            date(2026, 8, 24),
            date(2026, 8, 25),
            date(2026, 8, 26),
            date(2026, 8, 31),
            date(2026, 9, 1),
            date(2026, 9, 2),
            date(2026, 9, 3),
            date(2026, 9, 11),
            date(2026, 9, 14),
            date(2026, 9, 15),
            date(2026, 9, 16),
            date(2026, 9, 18),
            date(2026, 9, 19),
        ]
    }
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


def find_possible_trips_by_huts(hut_data):
    results = []

    # group huts by start_offset
    huts_by_offset = {}
    for hut in hut_data:
        huts_by_offset.setdefault(hut["start_offset"], []).append(hut)

    # we need to check possible start dates based on hut availability
    # collect all candidate start dates from hut_data
    candidate_start_dates = set()
    for hut in hut_data:
        for hut_date in hut["dates"]:
            candidate_start_dates.add(hut_date - timedelta(days=hut["start_offset"]))

    for start_date in sorted(candidate_start_dates):
        huts_ok = True
        hut_schedule = []

        # check offsets one by one
        for offset, huts in huts_by_offset.items():
            hut_date = start_date + timedelta(days=offset)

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

        # must also be able to return at offset 10
        return_date = start_date + timedelta(days=10)

        if huts_ok:
            results.append({
                "departure_date": start_date,
                "hut_schedule": hut_schedule,
                "return_date": return_date,
            })

    return results


trips = find_possible_trips_by_huts(hut_data)
pprint(trips)
