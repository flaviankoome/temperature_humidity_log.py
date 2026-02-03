import random
import time
import matplotlib.pyplot as plt

# Lists to store readings
time_steps = []
temperatures = []
humidities = []

filename_csv = "env_data.csv"
filename_txt = "env_data.txt"

try:
    with open(filename_csv, "w") as csv_file, open(filename_txt, "w") as txt_file:
        csv_file.write("Time(s),Temperature(C),Humidity(%)\n")

        for t in range(1, 11):
            temp = 24 + random.uniform(-2, 2)
            humidity = 60 + random.uniform(-5, 5)

            time_steps.append(t)
            temperatures.append(temp)
            humidities.append(humidity)

            csv_file.write(f"{t},{temp:.2f},{humidity:.2f}\n")
            txt_file.write(f"Time: {t}s | Temp: {temp:.2f}C | Humidity: {humidity:.2f}%\n")

            time.sleep(0.5)

except IOError:
    print("Error: Unable to write to file.")

# Plot temperature and humidity
plt.plot(time_steps, temperatures, label="Temperature (C)")
plt.plot(time_steps, humidities, label="Humidity (%)")
plt.xlabel("Time (s)")
plt.ylabel("Sensor Values")
plt.title("Environmental Data Log")
plt.legend()
plt.grid(True)
plt.show()
