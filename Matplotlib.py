import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.figure(figsize=(8, 5))
plt.plot(x, y, marker="o")

plt.title("Introduction to Matplotlib")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.grid()
plt.show()