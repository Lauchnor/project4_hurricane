from fitting_functions import *
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = np.loadtxt("hurricane_tracks_1.csv", delimiter=",", dtype=str)
pressure = [float(p) for p in data[1:, 1]]
wind_speed = [float(w) for w in data[1:, 2]]

print("Pressure (mB):", pressure)
print("Wind Speed (kt):", wind_speed)

assert mb_to_pa(5) == 500
assert round(kt_to_mps(150)) == 77

pressure_pa = [mb_to_pa(float(p)) for p in data[1:, 1]]
wind_mps = [kt_to_mps(float(w)) for w in data[1:, 2]]
hurricane_labels = [i for i in data[1:, 3]]

N = len(pressure_pa)

hours = np.linspace(0, (N-1)*6, N)
print(hours)

plt.figure()
sns.scatterplot(x=hours, y=wind_mps, hue=hurricane_labels)
plt.plot(hours, wind_mps)
plt.xlabel("Time (hours)")
plt.ylabel("Wind speed (m/s)")
plt.title("Wind Speed vs Time")
plt.grid(True)

plt.figure()
sns.scatterplot(x=hours, y=pressure_pa, hue=hurricane_labels)
plt.plot(hours, pressure_pa)
plt.xlabel("Time (hours)")
plt.ylabel("Pressure (Pa)")
plt.title("Pressure vs Time")
plt.grid(True)

plt.show()
