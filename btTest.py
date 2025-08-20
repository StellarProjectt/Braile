import RPi.GPIO as gpio
import time

bMode1 = 12
bMode2 = 16
bMode3 = 20
bMode4 = 21

gpio.setmode(gpio.BCM)
gpio.setup(bMode1,gpio.IN)
gpio.setup(bMode2,gpio.IN)
gpio.setup(bMode3,gpio.IN)
gpio.setup(bMode4,gpio.IN)


while True:
    mode1 = gpio.input(bMode1)
    mode2 = gpio.input(bMode2)
    mode3 = gpio.input(bMode3)
    mode4 = gpio.input(bMode4)
    print('Mode1 : ',mode1)
    print('Mode2 : ',mode2)
    print('Mode3 : ',mode3)
    print('Mode4 : ',mode4)
    print()
    time.sleep(0.5)
    