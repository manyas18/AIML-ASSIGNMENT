from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

messages = [
    "Get cash reward instantly",
    "Limited time discount offer",
    "Are you coming to class today",
    "Project meeting scheduled",
    "You have won a lottery",
    "Submit your assignment on time"
]

labels = ["spam", "spam", "ham", "ham", "spam", "ham"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, labels)

new_message = input("Enter a message: ")

new_data = vectorizer.transform([new_message])
prediction = model.predict(new_data)
print("Prediction:", prediction[0])