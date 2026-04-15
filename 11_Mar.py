import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = {
    "income": [15, 16, 17, 18, 19, 60, 62, 65, 70, 72],
    "spending": [39, 40, 42, 38, 41, 80, 85, 78, 90, 88]
}
df = pd.DataFrame(data)

kmeans = KMeans(n_clusters=2)
df["cluster"] = kmeans.fit_predict(df)

plt.scatter(df["income"], df["spending"], c=df["cluster"])
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()

print(df)