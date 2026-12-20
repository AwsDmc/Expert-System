import sys
import math
import time
import random

if len(sys.argv) != 2:
    print("Please enter a season")
    sys.exit(1)

seasons = {
    "winter" : (10.2, 4.3),
    "spring" : (17.3, 5.6),
    "summer" : (25.3, 5.8),
    "autumn" : (20.5, 5.35)
}

season = sys.argv[1].lower()
if season not in seasons:
    print("Please enter a season")
    sys.exit(1)

average, amplitude = seasons[season]
try:
    while True:
        shift = random.uniform(-3,3)
        for i in range(48):
            angle = (i - 18) / 48 
            temp = shift + average + amplitude * math.sin(angle * (2 * math.pi))
            print(round(temp, 2))
            time.sleep(1)
except KeyboardInterrupt:
    sys.exit(0)