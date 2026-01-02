from gpiozero import PWMLED
from time import sleep
import random

bulb1 = PWMLED(18)
bulb2 = PWMLED(23)

while True:
        bulb1.value = random.uniform(0.5, 1.0)
        bulb2.value = random.uniform(0.5, 1.0)
        sleep(random.uniform(0.05, 0.2))