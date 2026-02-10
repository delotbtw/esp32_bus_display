import time
import gc

from parser import get_times
from config import STOPS_CONFIG

from ui import (
    draw_layout,
    draw_stop,
    update_stop,
    update_clock,
)

# порядок остановок строго по конфигу
STOPS = STOPS_CONFIG

UPDATE_INTERVAL = 30  # секунд


def main():
    draw_layout()

    # первичная отрисовка заголовков остановок
    for i, stop in enumerate(STOPS):
        draw_stop(i, stop["title"], [])

    last_update = 0

    while True:
        now = time.time()

        # обновление данных раз в 30 секунд
        if now - last_update >= UPDATE_INTERVAL:
            try:
                data = get_times(STOPS)
            except Exception:
                data = {}

            for i, stop in enumerate(STOPS):
                stop_data = data.get(stop["api_name"])

                # нет данных или ошибка
                if not stop_data or "error" in stop_data:
                    update_stop(i, [])
                    continue

                # stop_data: {"292": [5, 12], "45": [7]}
                routes = list(stop_data.items())

                # сортируем по ближайшему автобусу
                routes.sort(key=lambda x: x[1][0])

                # максимум 2 маршрута на остановку
                update_stop(i, routes[:2])

            last_update = now
            gc.collect()

        # обновление часов (раз в минуту внутри ui)
        update_clock()

        time.sleep(1)


main()

