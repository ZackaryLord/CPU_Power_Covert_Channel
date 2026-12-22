def get_watts(filename):
  watts = []
  with open(filename, "r") as file:
    for line in file:
      if "CPU Power:" in line:
        # Grab the number before mW and turn it into Watts
        mw = float(line.split(":")[1].replace("mW", "").strip())
        watts.append(mw / 1000.0)
    return watts


if __name__ == "__main__":
  data = get_watts("cal_trace.txt")
  print("Samples:", len(data))
  print("First few:", data[:5])