# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()

# boot.py
import gc
import time
import network

gc.enable()

from wifi_connection import connect_wifi
from config import WIFI_SSID, WIFI_PASSWORD

connect_wifi(WIFI_SSID, WIFI_PASSWORD)

