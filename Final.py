from gpiozero import PWMLED
from time import sleep
import random

bulb1 = PWMLED(18)
bulb2 = PWMLED(23)

def sunrise(duration=5):
    print("Starting Sunrise Effect...")
    steps = 100
    delay = duration / steps
    for i in range(steps + 1):
        brightness = i / 100
        bulb1.value = brightness
        bulb2.value = brightness
        sleep(delay)

def breathing(duration=10):
    print("Starting Breathing Effect...")
    end_time = time.time() + duration
    while time.time() < end_time:
        for i in range(0, 101):
            bulb1.value = i / 100
            bulb2.value = i / 100
            sleep(0.02)
        for i in range(100, -1, -1):
            bulb1.value = i / 100
            bulb2.value = i / 100
            sleep(0.02)

def alternating_fade(duration=10):
    print("Starting Alternating Fade...")
    end_time = time.time() + duration
    while time.time() < end_time:
        for i in range(0, 101):
            bulb1.value = i / 100
            bulb2.value = 1 - (i / 100)
            sleep(0.02)

def sos(duration=10):
    print("Starting SOS Morse Code...")
    end_time = time.time() + duration
    def dot():
        bulb1.value = 1; bulb2.value = 1
        sleep(0.2)
        bulb1.value = 0; bulb2.value = 0
        sleep(0.2)
    def dash():
        bulb1.value = 1; bulb2.value = 1
        sleep(0.6)
        bulb1.value = 0; bulb2.value = 0
        sleep(0.2)
    while time.time() < end_time:
        for _ in range(3): dot()
        for _ in range(3): dash()
        for _ in range(3): dot()
        sleep(1)

def disco(duration=10):
    print("Starting Disco Mode...")
    end_time = time.time() + duration
    while time.time() < end_time:
        bulb1.value = random.random()
        bulb2.value = random.random()
        sleep(random.uniform(0.1, 0.5))

def candle(duration=10):
    print("Starting Candle Flicker...")
    end_time = time.time() + duration
    while time.time() < end_time:
        bulb1.value = random.uniform(0.5, 1.0)
        bulb2.value = random.uniform(0.5, 1.0)
        sleep(random.uniform(0.05, 0.2))

def menu():
    print("\nChoose an effect:")
    print("1. Sunrise")
    print("2. Breathing")
    print("3. Alternating Fade")
    print("4. SOS Morse Code")
    print("5. Disco Mode")
    print("6. Candle Flicker")
    print("7. Exit")

def main():
    while True:
        menu()
        choice = input("Enter your choice (1-7): ")
        if choice == "1":
            sunrise()
        elif choice == "2":
            breathing()
        elif choice == "3":
            alternating_fade()
        elif choice == "4":
            sos()
        elif choice == "5":
            disco()
        elif choice == "6":
            candle()
        elif choice == "7":
            print("Exiting program.")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    import time
    main()