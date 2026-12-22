import time 
import math

bits = "0101101001001100" 
bit_time = 3

time.sleep(3)

for bit in bits:
    if bit == "1":
        end = time.time() + bit_time
        while time.time() < end:
            for i in range(1, 100000):
                math.sqrt(i)
    else:
        time.sleep(bit_time)
