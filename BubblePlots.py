import matplotlib.pyplot as plt

hours = [2, 3, 4, 5, 6]
marks = [50, 60, 70, 80, 90]
attendance = [100, 200, 300, 400, 500]

plt.scatter(hours, marks, s=attendance, alpha=0.5)

plt.title("Study Hours, Marks and Attendance")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()