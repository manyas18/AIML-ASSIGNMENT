import matplotlib.pyplot as plt
subjects = ["Maths", "Science", "English", "CS"]
marks = [85, 90, 75, 95]

plt.figure()
plt.bar(subjects, marks)
plt.title("Marks in Subjects")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

plt.figure()
plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.title("Marks Distribution")
plt.show()

plt.figure()
plt.hist(marks)
plt.title("Marks Distribution Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()