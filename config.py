HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "ru,en;q=0.9",
    "Referer": "https://moscowapp.mos.ru/",
    "Origin": "https://moscowapp.mos.ru",
    "Connection": "keep-alive",
    "Cache-Control": "no-cache",
}

STOPS_CONFIG = [
    {
        "api_name": "Ул. М. Голованова (Почта)",
        "id": "b5dc117c-7dd5-40a9-a7c8-de004e4d5f4a",
        "title": "ПЕРЕРВА",
    },
    {
        "api_name": "Ул. М. Голованова (Перерва)",
        "id": "87501d49-a336-4547-8441-c05f30df56b3",
        "title": "ГОЛОВАНОВА",
    },
    {
        "api_name": "Аптека",
        "id": "e1da91eb-a0ac-491b-a9ff-62af7cd54488",
        "title": "АПТЕКА",
    },
]


API_URL = f'https://moscowtransport.app/api/stop_v2/'

ROUTE_NUMBERS = ["751", "657", "957"]

WIFI_SSID = 'TEST2.4G'
WIFI_PASSWORD = '9184693388'