from gpiozero import LED
from time import sleep

bulb1 = LED(18)
bulb2 = LED(23)

blink_count = 10

for i in range(blink_count):
        bulb1.on()
        bulb2.off()
        sleep(0.5)
        bulb1.off()
        bulb2.on()
        sleep(0.5)
