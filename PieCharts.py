import matplotlib.pyplot as plt

subjects = ["Python", "Math", "Science", "English"]
marks = [30, 25, 20, 25]

plt.pie(marks, labels=subjects,
        autopct="%1.1f%%",
        startangle=90)

plt.title("Subject-wise Marks Distribution")
plt.show()