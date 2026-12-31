
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from time import sleep

i2cA = I2C(1, sda=Pin(6), scl=Pin(7))
print(i2cA.scan())
dis = SSD1306_I2C(128, 64, i2cA)
dis.fill(1)
dis.show()
sleep(5)
dis.fill(0)
dis.show()