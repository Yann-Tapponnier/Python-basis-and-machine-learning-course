#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 20 14:40:39 2024

@author: yanntapponnier
"""

# Machine Learning with Tree-Based Models in Python -----------------------------------------------------------
https://app.datacamp.com/learn/courses/machine-learning-with-tree-based-models-in-python


#### MY SUMMARY 
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder # generates a label list (0,1,2 etc) usable for 'color' from a categorical feature
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error as MSE





SUPER THEORICAL CHAPTER INTROCUTION !!!

when training a model, you assume there is a link between X and y
    like : y = f(x) 
and you try to determine f

BUT starting with real data, you have noise.
    like : y = f(x) + noise

--> Aim is to find the model that reduce the max the noise to  be accurate !!!
    you want to find a f1 almost equal  to f (finding the best model)

@Overfiting: f1(x) tits the training set noise / low trainning set error VS High test set error
@Undering: f1 is not fexible enough to approximate f / training set error = test set error = high error





GENERALISATION ERROR is the error made during generalisation...
    How close f1(x) is from f(x) ?
   
   f1 = bias**2 + variance + irreducible error
   
   'Bias' = tel how different f1 and f are in mean
           High biais model gives underfiting (f and f1 are too different)
   'variance' = Tels how f1 is inconsistent depending on training set
           High variance model gives overfiting ! (f1 is too dependent on the training set)
   'irreducible error' = noise
   
   'Model complexity' = set the flexibility of f1
           ex : depth, minimum_sample_leaf
           
    --> finding the best model complexity by minimizing the GENERALISTION ERROR.

- 0 complexity, high biais VS low variance = high generalisation error
- incresing complexity ---> decrease biais but increase variance.
- Min generalisation error = perfect complexity = 'BEST TRADE OFF between BIAS VS VARIANCE'
- Increasing more complexity = overfitng so low biais BUT high variance !














#### Chapter 1 Classification and Regression Trees  = CART
Decision trees are supervised learning models used for problems involving classification and regression.
Tree models present a high flexibility that comes at a price: 
    on one hand, trees are able to capture complex non-linear relationships;
    on the other hand, they are prone to memorizing the noise present in a dataset.
    
    By aggregating the predictions of trees that are trained differently, ensemble methods take advantage of the flexibility of trees
    while reducing their tendency to memorize noise. 
    
    Ensemble methods are used across a variety of fields and have a proven track record of winning many machine learning competitions.




#### CART
 It is a sequence of if-else question about individual feature.
 Aim to label observation
 
 Advantage : capture non linear relationships
             Not sensitive to scaling (no need for data normalisation)
             
             
Maximum depth = number of branching level = number of layer of if-else question

## First CART 
# Import DecisionTreeClassifier
from sklearn.tree import DecisionTreeClassifier
# Import train_test_split
from sklearn.model_selection import train_test_split 
# Import accuracy_score
from sklearn.metrics import accuracy_score

import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv('/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/wbc.csv')
X = df[['concave points_mean', 'radius_mean']]
y = df[['diagnosis']]
# Split the dataset into 80% train, 20% test
X_train, X_test, y_train, y_test= train_test_split(X, y, 
                                                   test_size=0.2, # 20% for test
                                                   stratify=y,  # To split equaly the class feature between train and test
                                                   random_state=1) # prime the seed

            
            # Ploting the scatter plot
            # Generating a color vector ( 0 1 2 etc) from a categorical feature.
            from sklearn.preprocessing import LabelEncoder
            ys = y
            # Encode the categorical column
            le = LabelEncoder()
            ys = le.fit_transform(ys)
            
            plt.scatter (X.iloc[:,0],
                         X.iloc[:,1],
                         c = ys)
            plt.show()



# Instantiate dt
dt = DecisionTreeClassifier(max_depth=2,  # Maximum depth = number of branching level = number of layer of if-else question
                            random_state=1) # Seed            

# Fit dt to the training set
dt.fit(X_train,y_train)
# Predict the test set labels
y_pred = dt.predict(X_test)
# Evaluate the test-set accuracy
accuracy_score(y_test, y_pred)
0.90350877192982459
 

# Decision Regions
Decision Regions : The in the feature space where the instance are assign to one label
Decision Boundaries = Boundaries between 2 regions.

--> in linear model, the decision is a linear

In CART the boundaries are squares...



## Classification Tree Learning

Tree is composed of nodes.
At each node there is a question or a prediction
Root is the 1st node
internal node : have 1 parental node and 2 children node
Leaf node : 1 parental 0 children (last layer) --> makes the prediction

## Information Gain
A each question it ask :
    (f < sp)
    feature < split point 

    # how to know which feature to interogate and which split point ???
    --> By searching to maximise the informatinon gain afet each split

IG = I(parent) - (Nleft/N I(left) + N(right)/N * I(right) )
#IG : Information Gain
# I : Impurity
# N : number of 

Impurity can be calcculated by :
    "gini" index 
    'entropy'


it stops when IG = 0 --> nodes become Leaf
Except if you fix the max_depth manually !!!


Instead of fixing manually the depth you can use 
criterion = 'gini'

 # Import DecisionTreeClassifier
from sklearn.tree import DecisionTreeClassifier
# Import train_test_split
from sklearn.model_selection import train_test_split # Import accuracy_score
from sklearn.metrics import accuracy_score
# Split dataset into 80% train, 20% test
X_train, X_test, y_train, y_test= train_test_split(X, y, test_size=0.2, stratify=y, random_state=1)

# Instantiate dt, set 'criterion' to 'gini'
dt = DecisionTreeClassifier(criterion='gini', random_state=1)
# Fit dt to the training set
dt.fit(X_train,y_train)
# Predict test-set labels
y_pred= dt.predict(X_test)
# Evaluate test-set accuracy
accuracy_score(y_test, y_pred)
--> 0.9122807017543859





#### Decision Tree Regression
 # Import DecisionTreeRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error as MSE


import pandas as pd 
import matplotlib.pyplot as plt

df_auto = pd.read_csv('/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/auto.csv')
X = df_auto[['displ']] # displasment = engine size !!
y = df_auto[['mpg']]   # miles per gallon

plt.scatter(X,y)
plt.xlabel("miles per gallon")
plt.ylabel('displacement')
plt.show()

# Split data into 80% train and 20% test
X_train, X_test, y_train, y_test= train_test_split(X, y,test_size=0.2, random_state=3)
   
# Instantiate a DecisionTreeRegressor 'dt'
dt = DecisionTreeRegressor(max_depth=4, # Max depth
                           min_samples_leaf=0.1, # Minimum 10% of the data will be contain in each leaf
                           random_state=3) # Seed
 

# Fit 'dt' to the training-set
dt.fit(X_train, y_train)
# Predict test-set labels
y_pred = dt.predict(X_test)
# Compute test-set MSE
mse_dt = MSE(y_test, y_pred)
# Compute test-set RMSE
rmse_dt = mse_dt**(1/2)  #the square root is the power 1/2 !!!!
# Print rmse_dt print(rmse_dt)
print(rmse_dt)
5.102










#### Capter 2 Generalisatoin Error
SUPER THEORICAL CHAPTER INTROCUTION !!!

when training a model, you assume there is a link between X and y
    like : y = f(x) 
and you try to determine f

BUT starting with real data, you have noise.
    like : y = f(x) + noise

--> Aim is to find the model that reduce the max the noise to  be accurate !!!
    you want to find a f1 almost equal  to f (finding the best model)

@Overfiting: f1(x) tits the training set noise / low trainning set error VS High test set error
@Undering: f1 is not fexible enough to approximate f / training set error = test set error = high error





GENERALISATION ERROR is the error made during generalisation...
    How close f1(x) is from f(x) ?
   
   f1 = bias**2 + variance + irreducible error
   
   'Bias' = tel how different f1 and f are in mean
           High biais model gives underfiting (f and f1 are too different)
   'variance' = Tels how f1 is inconsistent depending on training set
           High variance model gives overfiting ! (f1 is too dependent on the training set)
   'irreducible error' = noise
   
   'Model complexity' = set the flexibility of f1
           ex : depth, minimum_sample_leaf
           
    --> finding the best model complexity by minimizing the GENERALISTION ERROR.

- 0 complexity, high biais VS low variance = high generalisation error
- incresing complexity ---> decrease biais but increase variance.
- Min generalisation error = perfect complexity = 'BEST TRADE OFF between BIAS VS VARIANCE'
- Increasing more complexity = overfitng so low biais BUT high variance !





## Diagnosis Biais and Variance problems
# Estimating the Generalisation Error in real life !!

Cannot be done directly because:
f is unknown,
usually you only have one dataset,
noise is unpredictable. 


Solution: Estimating the Generalization Error

split the data to training and test sets,
fit f1 to the training set,
evaluate the error of on the unseen test set.
generalization error of f1 ≈ test set error of f1.

To split biais from Generalisation Error we can do CROSS VALIDATION
KFold-CV
Hold-up-CV







































