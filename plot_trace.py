import matplotlib.pyplot as plt
from parse_trace import get_watts

watts = get_watts("exp1_5s_trace.txt")
threshold = 2.405
spb = 5 #1 , 3 , 5
start_idx = 15

bits = []
for i in range(16):
  window = watts[start_idx + i * spb : start_idx + (i + 1) * spb]
  avg = sum(window) / len(window)
  bits.append("1" if avg >= threshold else "0")

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(range(len(watts)), watts, label="CPU Power (W)")
ax.axhline(threshold, linestyle="--", label=f"Threshold ({threshold} W)")

# Clean axis lines with arrows like the sketch
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["bottom"].set_position(("data", 0))
ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False)
ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False)

# Row of decoded bits below the time axis
for i, bit in enumerate(bits):
  x_pos = start_idx + i * spb + (spb - 1) / 2
  ax.text(x_pos, -0.65, bit, ha="center", va="top", fontsize=11)

ax.text(len(watts) + 0.5, 0, "time", va="center", fontsize=11)
ax.set_ylabel("Measurement (W)")
ax.set_title("Figure 2 — Measured Trace")
ax.set_ylim(-1.1, max(watts) + 0.5)
ax.set_xlim(0, len(watts))
ax.legend(loc="upper right")

plt.tight_layout()
plt.savefig("fig2_measured_trace.png", dpi=300)
plt.show()