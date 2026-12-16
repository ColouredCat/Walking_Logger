
#import libraries
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from gps import GPS_Module
from OSGridConverter import ll_to_os
from bme280_int import BME280
from time import sleep

def main(double_display=False):
    #setup display, bme and gps
    i2cA = I2C(0, sda=Pin(4), scl=Pin(5))
    i2cB = I2C(1, sda=Pin(6), scl=Pin(7))

    dis = SSD1306_I2C(128, 64, i2cA)
    GPS= GPS_Module(0, 12, 13)
    BME = BME280(i2c=i2cB)
    data = [0, 0, 0]

    if double_display:
        i2c = I2C(1, sda=Pin(2), scl=Pin(3))
        dis2 = SSD1306_I2C(128, 64, i2cC)

    while True:
        #check if a fix is found
        if GPS.get_fix():
            dis.fill(0)
            dis.text(GPS.str_time(), 0, 0, 1)
            
            #get and format os grid reference from lat long
            g = ll_to_os(GPS.lat, GPS.long)
            str_g = f"{g[0]:.0f} {g[1]:.0f}"
            dis.text(str_g, 0, 16, 1)
            dis.text(f"{GPS.alt}m", 0, 32, 1)
            
        else:
            #show if no fix is found
            dis.fill(0)
            dis.text("No fix found", 0, 0, 1)

        data = BME.read_compensated_data(result=data)
            
        if double_display:
            dis.text(str(GPS.sat) + " sat tracked", 0, 48, 1)
            dis2.text(f"{data[0]}C {data[1]}hPa", 0, 0, 1)
            dis2.text(f"{data[2]}% {BME.dew_point}", 0, 16, 1)
        else:
            dis.text(f"{data[0]:.0f} {data[1]:.0f} {data[2]:.0f}", 0, 48, 1)
            
        dis.show()
        sleep(1)

if __name__ == "__main__":
    main()