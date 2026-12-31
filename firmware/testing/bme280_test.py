
from machine import Pin, I2C
from bme280_float import BME280
from time import sleep

i2cB = I2C(1, sda=Pin(6), scl=Pin(7))
BME = BME280(i2c=i2cB)
data = [0, 0, 0]

while True:
    data = BME.read_compensated_data(result=data)
    print(f"{data[0]} {data[1]} {data[2]}")
    sleep(1)