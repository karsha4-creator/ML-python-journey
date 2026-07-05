from sklearn.tree import DecisionTreeClassifier
X=[[90,5,1],[85,4,1],[50,1,0],[60,2,0]]
Y=["PASS","PASS","FAIL","FAIL"]
tree=DecisionTreeClassifier()
tree.fit(X,Y)
print(tree.feature_importances_)
