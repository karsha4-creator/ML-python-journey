import math

# Training data
X = [[2], [4], [6], [8]]
y = ["No", "No", "Yes", "Yes"]

# New point
new_point = [5]
k=3
# Calculate distance
distances = []

for i in range(len(X)):
    distance = math.sqrt((X[i][0] - new_point[0]) ** 2)
    distances.append((distance, y[i]))

print(distances)
distances.sort()
print("after sorting")
print(distances)
neighbors=distances[:k]
print("nearest neighbors:")
print(neighbors)
count={}
for distance,label in neighbors:
    if label in count:
        count[label]+=1
    else:
        count[label]=1
print("vote count:",count)
prediction=max(count,key=count.get)
print("Prediction:",prediction)
