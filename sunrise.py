from gpiozero import PWMLED
from time import sleep

bulb1 = PWMLED(18)
bulb2 = PWMLED(23)


for i in range(0, 101):
        brightness = i/100
        bulb1.value = brightness
        bulb2.value = brightness
        sleep(0.1)