import requests
from datetime import datetime, timezone
URL = "https://api.irail.be/v1/liveboard"
HEADERS = {"User-Agent": "belgian-rail-delays/0.1"}

def fetch_liveboard(station: str) -> dict:
    params = {"station": station, "format": "json"}
    resp = requests.get(URL, params=params, headers=HEADERS, timeout=10)
    resp.raise_for_status()
    return resp.json()

def parse_departures(data: dict) -> list[dict]:
    origin_station = data["station"]
    origin_station_id = data["stationinfo"]["@id"]
    fetched_at = datetime.fromtimestamp(int(data["timestamp"]), tz=timezone.utc)
    departures = []

    departures_raw = data.get("departures", {}).get("departure", [])
    for departure in departures_raw:
        destination_station = departure["station"]
        scheduled_time = datetime.fromtimestamp(int(departure["time"]), tz=timezone.utc)
        delay_seconds = int(departure["delay"])
        platform = departure["platform"]
        vehicle_name = departure["vehicleinfo"]["shortname"]
        vehicle_id = departure["vehicleinfo"]["@id"]
        canceled = bool(int(departure["canceled"]))
        departure_dict = {"origin_station" :origin_station, "origin_station_id": origin_station_id, "destination_station": destination_station, "scheduled_time": scheduled_time, "fetched_at": fetched_at, "delay_seconds": delay_seconds, "platform": platform, "vehicle_name": vehicle_name, "vehicle_id": vehicle_id, "canceled": canceled}
        departures.append(departure_dict)
    return departures    

if __name__ == "__main__":
    data = fetch_liveboard("Antwerpen-Centraal")
    for d in parse_departures(data):
        print(d)