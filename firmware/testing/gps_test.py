
from gps import GPS_Module
from time import sleep

GPS= GPS_Module(0, 12, 13)

while True:
    GPS.get_fix()
    sleep(1)