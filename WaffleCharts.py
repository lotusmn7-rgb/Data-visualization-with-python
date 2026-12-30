import matplotlib.pyplot as plt
from pywaffle import Waffle

data = {
    "Python": 40,
    "Java": 30,
    "C++": 20,
    "Other": 10
}

fig = plt.figure(
    FigureClass=Waffle,
    rows=10,
    values=data,
    title={"label": "Programming Language Popularity"}
)

plt.show()