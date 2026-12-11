from sklearn.datasets import load_digits

digits = load_digits()

#print(digits.DESCR)

print(digits.data[:2])

print(digits.data.shape)

print(digits.target[:2])
print(digits.target.shape)

print(digits.images[13])

import matplotlib.pyplot as plt

figure, axes = plt.subplots(nrows=4, ncols=6, figsize=(6,4))

for item in zip(axes.ravel(), digits.images, digits.target):
    axes, image, target = item
    axes.imshow(image, cmap=plt.cm.gray_r)
    axes.set_xticks([])
    axes.set_yticks([])
    axes.set_title(target)

plt.tight_layout()
plt.show()
from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(
    digits.data, digits.target, random_state=11
)

print(x_train.shape)
print(x_test.shape)

from sklearn.neighbors import KNeighborsClassifier

knn = KNeighborsClassifier()

knn.fit(X=x_train, y=y_train)

predicted = knn.predict(X=x_test)

expected = y_test

print(predicted[:20])
print(expected[:20])

wrong = [(int(p),int(e)) for (p,e) in zip(predicted,expected) if p != e]
         #expression    #iteration                     #condition

print(wrong)

print(format(knn.score(x_test, y_test), ".2%"))

from sklearn.metrics import confusion_matrix

confusion = confusion_matrix(y_true=expected, y_pred=predicted)

print(confusion)

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt2

confusion_df = pd.DataFrame(confusion, index=digits.target_names, columns=digits.target_names)

figure = plt2.figure(figsize=(7,6))
axes = sns.heatmap(confusion_df, annot=True, cmap=plt2.cm.nipy_spectral_r)
axes.set(xlabel="Predicted digit", ylabel="Actual digit")
plt2.show()

