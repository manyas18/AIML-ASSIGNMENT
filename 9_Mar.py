import pandas as pd
from sklearn.linear_model import LinearRegression
data = {
    "area": [500, 800, 1000, 1200, 1500],
    "bedrooms": [1, 2, 2, 3, 3],
    "price": [1000000, 1500000, 2000000, 2500000, 3000000]
}
df = pd.DataFrame(data)
X = df[["area", "bedrooms"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[1100, 2]])
print("Predicted House Price:", prediction[0])