import matplotlib.pyplot as plt
import numpy as np
from parse_trace import get_watts

threshold = 2.405
start_idx, spb = 7, 3


def window_avgs(watts, start, step, n_bits=16):
  return [
      sum(watts[start + i * step : start + (i + 1) * step]) / step
      for i in range(n_bits)
  ]


run_quiet = window_avgs(get_watts("exp1_trace.txt"), start_idx, spb)
run_noisy = window_avgs(get_watts("exp3_noise_trace.txt"), start_idx, spb)

data = np.array([run_quiet, run_noisy])
decoded = [["1" if v >= threshold else "0" for v in row] for row in data]
labels = [
    [f"dec={d}\n{v:.1f}W" for d, v in zip(dec_row, row)]
    for dec_row, row in zip(decoded, data)
]

fig, ax = plt.subplots(figsize=(11, 3.2))
im = ax.imshow(data, cmap="YlOrRd", aspect="auto", vmin=0, vmax=10.0)

ax.set_yticks([0, 1])
ax.set_yticklabels(["Quiet (exp1)", "Noisy (exp3)"])
ax.set_xticks(range(16))
ax.set_xticklabels([f"b{i+1}" for i in range(16)])

for r in range(2):
  for c in range(16):
    txt_color = "white" if data[r, c] > 5.0 else "black"
    ax.text(
        c,
        r,
        labels[r][c],
        ha="center",
        va="center",
        fontsize=7.5,
        color=txt_color,
        fontweight="bold",
    )

cbar = plt.colorbar(im, ax=ax)
cbar.set_label("Avg Power (W)")
ax.set_title(
    f"Figure 3 — Decoded Bit & Window Power (Threshold = {threshold} W)"
)
plt.tight_layout()
plt.savefig("fig3_heatmap.png", dpi=300)
plt.show()