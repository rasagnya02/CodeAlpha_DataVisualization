import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sentiment_Output.csv")

counts = df["Sentiment"].value_counts()

counts.plot(kind="bar")

plt.title("Sentiment Analysis Results")

plt.xlabel("Sentiment")

plt.ylabel("Count")

plt.show()