import network
import time
import gc


def connect_wifi(ssid, password, timeout_ms=15000):
    gc.collect()

    wlan = network.WLAN(network.STA_IF)

    wlan.active(False)
    time.sleep(1)
    wlan.active(True)

    if wlan.isconnected():
        print("Уже подключены:", wlan.ifconfig())
        return wlan

    print("Подключение к WiFi...")

    wlan.connect(ssid, password)

    start = time.ticks_ms()

    while not wlan.isconnected():
        if time.ticks_diff(time.ticks_ms(), start) > timeout_ms:
            print("WiFi не подключен (таймаут)")
            return None
        time.sleep(0.5)

    print("WiFi подключен.")
    print("IP:", wlan.ifconfig()[0])

    gc.collect()
    return wlan


if __name__ == "__main__":
    from config import WIFI_SSID, WIFI_PASSWORD
    connect_wifi(WIFI_SSID, WIFI_PASSWORD)
