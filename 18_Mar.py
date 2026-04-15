import pandas as pd
from sklearn.cluster import KMeans

data = {
    "income": [20, 25, 30, 80, 85, 90],
    "spending": [30, 35, 40, 70, 75, 80]
}

df = pd.DataFrame(data)
kmeans = KMeans(n_clusters=2)
df["cluster"] = kmeans.fit_predict(df)

print(df)


'''Group 1:
Low income
Low spending
Budget customers

Group 2:
High income
High spending
Premium customers'''