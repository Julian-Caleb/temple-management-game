import random
import time

def dots():
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print()
