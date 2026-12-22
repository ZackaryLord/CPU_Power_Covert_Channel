from parse_trace import get_watts

watts = get_watts("cal_trace.txt")

# Clean idle windows (before burst and after wind-down)
zero_value = watts[0:6] + watts[13:24]

# Main high-CPU burst window
one_value = watts[6:11]

avg_zero = sum(zero_value) / len(zero_value) if zero_value else 0.0
avg_one = sum(one_value) / len(one_value) if one_value else 0.0
threshold = (avg_zero + avg_one) / 2

print(f"0 samples ({len(zero_value)}): min={min(zero_value):.3f} W, max={max(zero_value):.3f} W, avg={avg_zero:.3f} W")
print(f"1 samples ({len(one_value)}): min={min(one_value):.3f} W, max={max(one_value):.3f} W, avg={avg_one:.3f} W")
print(f"Threshold: {threshold:.3f} W")