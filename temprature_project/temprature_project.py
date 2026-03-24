import random
import matplotlib.pyplot as plt

temperatures = []

for i in range(20):
    temperature = random.randint(20, 30)
    temperatures.append(temperature)

times = list(range(1,21))

plt.plot(times, temperatures)
plt.title("Room Temperatures")
plt.xlabel("Time")
plt.ylabel("Temperature (C)")
plt.show()