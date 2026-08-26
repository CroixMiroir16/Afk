import random
import time
from pynput.keyboard import Key, Controller

keyboard = Controller()

keys = ['z', 'q', 's', 'd', Key.space]

print("Anti afk dans 3sec")
time.sleep(3)

try:
    while True:
        key = random.choice(keys)
	
        keyboard.press(key)

        press_time = random.uniform(0.02, 0.2)
        time.sleep(press_time)

        keyboard.release(key)

except KeyboardInterrupt:
    print("\nStop")
