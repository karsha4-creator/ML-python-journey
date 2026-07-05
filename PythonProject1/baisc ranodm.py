from sklearn.ensemble import RandomForestClassifier

X = [
    [90,1],
    [85,1],
    [50,0],
    [60,0],
    [95,1],
    [45,0]
]

y = [
    "Pass",
    "Pass",
    "Fail",
    "Fail",
    "Pass",
    "Fail"
]

forest = RandomForestClassifier(n_estimators=200)

forest.fit(X,y)

print(forest.predict([[80,1]]))
from sklearn.model_selection import train_test_split
X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
)
from sklearn.metrics import accuracy_score

forest.fit(X_train,y_train)

prediction = forest.predict(X_test)

accuracy = accuracy_score(
    y_test,
    prediction
)

print(accuracy)
result = forest.predict(
    [[90,1]]
)

print(result)