from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
X= [[90,1],[85,1],[50,0],[60,0],[95,1],[45,0]]
y=["Pass","Pass","Fail","Fail","Pass","Fail"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
tree=DecisionTreeClassifier()
tree.fit(X_train,y_train)
prediction=tree.predict(X_test)
print("Actual:", y_test)
print("Predicted:", prediction)
accuracy=accuracy_score(y_test,prediction)
print("accuracy=",accuracy)
from sklearn.tree import plot_tree
import matplotlib.pyplot as plt

plt.figure(figsize=(8,6))

plot_tree(
    tree,
    feature_names=["Attendance","Assignment"],
    class_names=["Fail","Pass"],
    filled=True
)

plt.show()