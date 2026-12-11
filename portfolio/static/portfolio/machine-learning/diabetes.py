''' Using the Diabetes dataset that is in scikit-learn, answer the questions below and create a scatterplot
graph with a regression line '''

import matplotlib.pylab as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn import datasets
from sklearn.datasets import load_diabetes

diabetes = load_diabetes()
#how many samples and How many features?
print(diabetes.data.shape)
print(diabetes.target.shape)
print(diabetes.feature_names)


# ANSWER: 442 samples and 10 features 

# What does feature s6 represent?

print(diabetes.DESCR)

#ANSWER: s6 represents glu, the blood sugar level
import pandas as pd 

pd.set_option('display.precision', 4)
pd.set_option('display.max_columns', 11)
pd.set_option('display.width', None)

diabetes_df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)


print(diabetes_df.head())

print(diabetes_df.describe())

#print out the coefficient



#print out the intercept



# create a scatterplot with regression line

