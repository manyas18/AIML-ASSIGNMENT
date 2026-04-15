data = {
    "name": ["Rahul", "Anita", "Vikram", "Priya", "Kunal"],
    "marks": [78, 92, 85, 88, 95]
}
top_marks = max(data["marks"])
for i in range(len(data["marks"])):
    if data["marks"][i] == top_marks:
        print("Topper:", data["name"][i], "-", top_marks)
average = sum(data["marks"]) / len(data["marks"])
print("Class Average:", average)
print("\nGrades:")
for i in range(len(data["name"])):
    marks = data["marks"][i]

    if marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    else:
        grade = "D"

    print(data["name"][i], ":", grade)