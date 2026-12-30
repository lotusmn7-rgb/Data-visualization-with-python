import matplotlib.pyplot as plt

years = [2019, 2020, 2021, 2022, 2023]

sales = [20, 30, 25, 40, 50]
profit = [10, 15, 20, 25, 30]

plt.stackplot(years, sales, profit,
              labels=["Sales", "Profit"])

plt.title("Sales and Profit Analysis")
plt.xlabel("Year")
plt.ylabel("Amount")

plt.legend()
plt.show()