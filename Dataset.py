import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Year": [2010, 2011, 2012, 2013, 2014],
    "India": [30000, 35000, 40000, 45000, 50000],
    "China": [25000, 28000, 30000, 32000, 35000]
}

df = pd.DataFrame(data)

print(df)

plt.plot(df["Year"], df["India"], marker="o", label="India")
plt.plot(df["Year"], df["China"], marker="o", label="China")

plt.title("Immigration to Canada")
plt.xlabel("Year")
plt.ylabel("Number of Immigrants")

plt.legend()
plt.show()