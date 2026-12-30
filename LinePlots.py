import matplotlib.pyplot as plt

years = [2019, 2020, 2021, 2022, 2023]
temperature = [20, 22, 25, 23, 28]

plt.plot(years, temperature, marker="o")

plt.title("Yearly Temperature")
plt.xlabel("Year")
plt.ylabel("Temperature")

plt.grid()
plt.show()