
#import libraries
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from gps import GPS_Module
from OSGridConverter import ll_to_os
from bme280_float import BME280
from time import sleep

def main(double_display=True):
    #setup display, bme and gps
    i2cA = I2C(0, sda=Pin(4), scl=Pin(5))
    i2cB = I2C(1, sda=Pin(6), scl=Pin(7))

    dis = SSD1306_I2C(128, 64, i2cA)
    GPS= GPS_Module(0, 12, 13)
    BME = BME280(i2c=i2cB)
    data = [0, 0, 0]

    if double_display:
        dis2 = SSD1306_I2C(128, 64, i2cB)

    while True:
        #clear display(s)
        dis.fill(0)
        if double_display:
            dis2.fill(0)
        
        #check if a fix is found
        if GPS.get_fix():
            dis.text(GPS.str_time(), 0, 0, 1)
            
            #get and format os grid reference from lat long
            g = ll_to_os(GPS.lat, GPS.long)
            str_g = f"{g[0]:.0f} {g[1]:.0f}"
            dis.text(str_g, 0, 16, 1)
            dis.text(f"{GPS.alt}m", 0, 32, 1)
            
        else:
            #show if no fix is found
            dis.text("No fix found", 0, 0, 1)

        data = BME.read_compensated_data(result=data)
            
        if double_display:
            dis.text(str(GPS.sat) + " satalites", 0, 48, 1)
            dis2.text(f"{data[0]:.1f}C {data[1]:.0f}hPa", 0, 0, 1)
            dis2.text(f"{data[2]:.1f}% humidity", 0, 16, 1)
            dis2.show()
        else:
            dis.text(f"{data[0]:.0f} {data[1]:.0f} {data[2]:.0f}", 0, 48, 1)
            
        dis.show()
        sleep(1)

if __name__ == "__main__":
    main()