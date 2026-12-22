from parse_trace import get_watts

watts = get_watts("exp1_5s_trace.txt")
expected = "0101101001001100"
threshold = 2.405 # calculated from calibration.py
spb = 5 #1 #3 #5 #have to adjust based on sender

for start_idx in range(27): #how many time to iterate through the index of the power readings 0,1,2,3,4 ....
  bits = ""
  for i in range(len(expected)):
    window = watts[start_idx + i * spb : start_idx + (i + 1) * spb]
    if len(window) < spb:
      break
    avg = sum(window) / len(window)
    bits += "1" if avg >= threshold else "0"

  if len(bits) == len(expected):
    errors = sum(1 for a, b in zip(expected, bits) if a != b) # zip takes in 2 param a = 0, b = 1
    message = "".join(
        chr(int(bits[j : j + 8], 2)) if 32 <= int(bits[j : j + 8], 2) <= 126 else "?"
        for j in range(0, len(bits), 8)
    )
    print(
        f"idx={start_idx:2d}: {bits} | msg='{message}' | errors={errors}/16 | BER={errors/16:.4f}"
    )
    