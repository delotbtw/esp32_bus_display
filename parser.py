import gc
import urequests
from config import HEADERS, API_URL, ROUTE_NUMBERS

def get_times(stops_config):
    data = {}

    for stop in stops_config:
        url = API_URL + stop["id"]
        name = stop["api_name"]

        try:
            response = urequests.get(url, headers=HEADERS, timeout=10)
            r = response.json()
            response.close()
        except Exception as e:
            data[name] = {"error": str(e)}
            gc.collect()
            continue

        routes_time = {}

        for route in r.get("routePath", []):
            route_num = route.get("number")
            if route_num not in ROUTE_NUMBERS:
                continue

            times = []
            for forecast in route.get("externalForecast", []):
                try:
                    t = forecast.get("time")
                    if t is not None:
                        times.append(t // 60)
                except:
                    pass

            if not times:
                continue

            times.sort()

            # берём максимум два ближайших
            routes_time[route_num] = times[:2]

        data[name] = routes_time
        gc.collect()

    gc.collect()
    return data
