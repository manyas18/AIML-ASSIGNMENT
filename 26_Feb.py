import pandas as pd
data = {
    "name": ["Rahul", "Anita", "Rahul", "Vikram", None],
    "age": [20, 21, 20, None, 22],
    "city": ["hyderabad", "HYDERABAD", "Hyderabad", "delhi", "DELHI"]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)
df["name"].fillna("Unknown", inplace=True)
df["age"].fillna(df["age"].mean(), inplace=True)
df = df.drop_duplicates()
df["city"] = df["city"].str.lower()
print("\nCleaned Data:")
print(df)