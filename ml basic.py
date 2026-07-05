from sklearn.tree import DecisionTreeClassifier

X = [
    [80, 1],
    [60, 0],
    [90, 1],
    [50, 0]
]

y = ["Pass", "Fail", "Pass", "Fail"]

model = DecisionTreeClassifier()
model.fit(X, y)

print(model.predict([[85, 1]]))