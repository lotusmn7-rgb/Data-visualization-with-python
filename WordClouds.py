import matplotlib.pyplot as plt
from wordcloud import WordCloud

text = """
Python data science machine learning
data analysis Python programming
machine learning artificial intelligence
Python visualization data science
"""

wordcloud = WordCloud(
    width=800,
    height=400,
    background_color="white"
).generate(text)

plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")

plt.title("Data Science Word Cloud")
plt.show()