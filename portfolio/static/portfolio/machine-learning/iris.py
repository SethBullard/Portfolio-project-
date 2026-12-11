# The Iris dataset is referred to as a “toy dataset” because it has only 150 samples and four features. 
# The dataset describes 50 samples for each of three Iris flower species—Iris setosa, Iris versicolor and Iris 
# virginica. Each sample’s features are the sepal length, sepal width, petal 
# length and petal width, all measured in centimeters. The sepals are the larger outer parts of each flower 
# that protect the smaller inside petals before the flower buds bloom.

#EXERCISE
# load the iris dataset and use classification
from sklearn.datasets import load_iris

iris = load_iris()
# to see if the expected and predicted species
# match up
print(iris.DESCR)

print(iris.data[:2])

# display the shape of the data, target and target_names
print(iris.data.shape)

print(iris.target[:2])
print(iris.target.shape)

print(iris.target_names)
# display the first 10 predicted and expected results using
# the species names not the number (using target_names)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

x_train, x_test, y_train, y_test = train_test_split(
    iris.data, iris.target, random_state=11
)

knn = KNeighborsClassifier()
knn.fit(X=x_train, y=y_train)

predicted = knn.predict(X=x_test)
expected = y_test
print(predicted[:10])
print(expected[:10])

# The numeric labels (0, 1, 2) index the corresponding species names.
 
# display the values that the model got wrong
wrong = [(int(p),int(e)) for (p,e) in zip(predicted,expected) if p != e]
         #expression    #iteration                     #condition

print(wrong)

print(format(knn.score(x_test, y_test), ".2%"))
# visualize the data using the confusion matrix
from sklearn.metrics import confusion_matrix

confusion = confusion_matrix(y_true=expected, y_pred=predicted)

print(confusion)

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt2

confusion_df = pd.DataFrame(confusion, index=iris.target_names, columns=iris.target_names)

figure = plt2.figure(figsize=(7,6))
axes = sns.heatmap(confusion_df, annot=True, cmap=plt2.cm.nipy_spectral_r)
axes.set(xlabel="Predicted species", ylabel="Actual species")
plt2.show()
