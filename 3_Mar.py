import pandas as pd
data = {
    "study_hours": [1, 2, 3, 4, 5],
    "marks": [40, 50, 60, 70, 80]
}
df = pd.DataFrame(data)
print("Dataset:")
print(df)
print("\nFeature: study_hours")
print("Label: marks")
print("\nAs study hours increase, marks also increase.")