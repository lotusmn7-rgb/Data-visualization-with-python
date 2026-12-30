import matplotlib.pyplot as plt

students = ["Ram", "Sita", "Hari", "Gita"]
marks = [80, 90, 70, 95]

plt.plot(students, marks, marker="o", label="Marks")

plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.legend()
plt.show()