import math
import time

step_len = 5.0

time.sleep(step_len)  # 0: 5s idle

end = time.time() + step_len
while time.time() < end:  # 1: 5s busy
  for i in range(1, 100000):
    if time.time() >= end:
      break
    math.sqrt(i)

time.sleep(step_len)  # 0: 5s idle