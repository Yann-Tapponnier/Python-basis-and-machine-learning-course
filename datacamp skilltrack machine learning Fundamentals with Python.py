#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed May 29 10:15:06 2024

@author: yanntapponnier
"""

Machine Learning Fundamentals with Python

# GLOBAL SUMMARY 
Definitions:
Classification: Supervized learning when the 'y or target or values to predict' are categories
Regression : Supervized learning when the 'y or target or values to predict' are continus

Decision boundary: the surface separating different predicted classes
linear classifier: a classifier that learns linear decision boundaries
        e.g., logistic regression, linear SVM
linearly separable: a data set can be perfectly explained by a linear classifier


Regularization is penalizing large coeficient
overfit model : Overfitted TO THE TRAINING SET !!! NOT ABLE TO GENERALISED !!!

Globaly a regularization is adding a terme in the loss function to do something (penalizing large coeficient)
As a result, we can loose efficiency / accuracy of the model on the Train set 
BUT generaly we performe better on Test set !!

model Overfited to the train data CANNOT generalise on Test data : accuracy 0.99 and 0.5 = overfitted !!!
Model regulirized, not optimal for train data but CAN generalised better : accuracy 0.8 and 0.88 = nice !!! 

## L1 and L2 regularization
For Linear regression we use Lasso and Ridge
Outside LinearRegression, we use L1 and L2 
Lasso = linear regression with L1 regularization
Ridge = linear regression with L2 regularization






#### Summary by me 

Underfitting: model is too simple, low training accuracy 
Overfitting: model is too complex, low test accuracy

KNN for discret variable
linear regression for continus variable
    R2 is the % explanation of variance
    MSE is the mean distance squared from the line (model) and the sample
    RMSE (taking the square root) we get the number in the good unit of the precision mean error of our model.
        RMSE have to be compared to STD of the sample to see the precision of the model
    HYPERPARAMETER : Alpha
        Ridge to not overfit the model
        Lasso to determin which variable is important for the model
    
train_test_split : split data to test model with test set
Cross Validation(KFold) : generate multiple random subsplit to test the influence of traning split data.


# Different metrics 
Accuracy = tp + tn / total           | How often the model predict correctly (for positive and negative)
Precision = tp / tp+fp               | high precision = lower false positive rate | low precision = overestimating positive
Sensitivity (recall) = tp / tp + fn  | High sensitivity = low false negative rate | how many miss real positive
    # F1 score
    F1 Score = 2*( precision * sensitivity / precision + sensitivity) (Harmonique mean)
    
    
pd.get_dummies(df, drop_first= True) # transform categorical var in table of categories.    
    
drop na (if less than 5%) .isna().sum()
impute values --> Separate categorical and numerical because imputing method is different AND SPLIT BEFORE imputing to avoid data leakage



    #Summary of the model metrics
     @Regression model performance:
         RMSE
         R-squared
     @Classification model performance: 
         Accuracy
         Confusion matrix Precision, recall, F1-score 
         ROC AUC
     Train several models and evaluate performance out of the box
         
         # do not forget to SCALE data 
         Models affected by scaling:
             KNN
             Linear Regression (plus Ridge, Lasso) 
             Logistic Regression
             Artificial Neural Network
        Best to scale our data before evaluating models
        
    
    
        # Ex classifier
        from sklearn.linear_model import LogisticRegression
        from sklearn.svm import SVC, LinearSVC
        from sklearn.neighbors import KNeighborsClassifier

        # Define the classifiers
        classifiers = [LogisticRegression(),SVC(), LinearSVC(), KNeighborsClassifier() ]
        
        # Fit the classifiers
        for c in classifiers:
            c.fit(X,y)
        
        # Plot the classifiers
        plot_4_classifiers(X, y, classifiers)
        plt.show()
    
    
    
    
    
    
    
    
    
    
    
    
#### Machine learning with scikit-learn -------------------------------------------------------
# General importation summary
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import cross_val_score, KFold 
from sklearn.linear_model import Ridge
from sklearn.linear_model import Lasso
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
 from sklearn.metrics import roc_curve
 from sklearn.metrics import roc_auc_score 
from sklearn.model_selection import GridSearchCV
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


#### Summary by Datacamp
When you left 1 day ago, you worked on Fine-Tuning Your Model, the third chapter of the course Supervised Learning with scikit-learn.
 Here is what you covered in your last lesson:

You learned about the importance of hyperparameter tuning in optimizing machine learning models. 
Hyperparameters, such as alpha in ridge and lasso regression or n_neighbors in K-Nearest Neighbors (KNN),
 are set before fitting the model and can significantly affect model performance. Key points covered include:

    Hyperparameter Tuning: The process of selecting the optimal hyperparameters for a learning algorithm, which involves testing different values, fitting models with these values, and choosing the best performing ones.
    Cross-Validation: To prevent overfitting hyperparameters to the test set, cross-validation is used, typically on the training set, to evaluate different hyperparameter values.
    Grid Search: A method for hyperparameter tuning that exhaustively searches through a specified subset of hyperparameters. For example, in a KNN model, you might search across different numbers of neighbors and types of distance metrics.
    Randomized Search: An alternative to grid search that selects random combinations of hyperparameters to test, which can be more efficient, especially when dealing with a large search space.

You also worked through exercises using GridSearchCV and RandomizedSearchCV from sklearn.model_selection to perform hyperparameter tuning on regression and classification models. For instance, you tuned a lasso regression model to predict blood glucose levels using the diabetes_df dataset with:

        # Import GridSearchCV
        from sklearn.model_selection import GridSearchCV
        
        # Set up the parameter grid
        param_grid = {"alpha": np.linspace(0.00001, 1, 20)}
        
        # Instantiate lasso_cv
        lasso_cv = GridSearchCV(lasso, param_grid, cv=kf)
        
        # Fit to the training data
        lasso_cv.fit(X_train, y_train)
        
        This lesson highlighted the balance between model complexity, computational efficiency, and performance optimization in machine learning.
        
        The goal of the next lesson is to learn about advanced techniques for evaluating machine learning models, focusing on overcoming challenges in model assessment and improving model performance.




        # definition of Hyperparameter
        Using a dictionnary :
            "logreg__C" means than it will search for function "Logreg" and inside "__" the parameter "C" that will take the value of the list or array associated with !!! 
            parameters = {"knn__n_neighbors": np.arange(1, 50)} # specify the n_neighbors = balbla in the "knn__" function 
            parameters = {"logreg__C": np.linspace(0.001, 1, 20)} # specify the C = balbla in the "logreg__" function 


    
     
         
         
         
         
         
         
         
#### Chapter 1 Classification
# Theory
Supervised learning = You provide training list of labeled thing and add new one to fit in
Unsupervised learning = find hidden pattern in unlabeled data --> YOU DO NOT KNOW in advance what will be the categories !! (clustering genesets)

Supervised : Value are known
            Target : predict value depending on given features

    #2 types : 
        classification : for discret variable --> binary yes or no / colors / group etc
        regression : for continus variable : ex price of house given nb bedroom + size.
        
    # 2 types of variables        
        Feature = predictor variable = independent variable # input
        Target variable = dependent variable = response variable # prediction output     

    #prerequisit
        No missing values
        Data in numeric format
        Data stored in pandas DataFrame or NumPy array
        Perform Exploratory Data Analysis (EDA) first

    # ex syntax
    from sklearn.module import Model 
    model = Model() # Create the model
    model.fit(X, y) # .fit: train your model based on  X = feature var (input) // y = target var (output, prediction category)
    predictions = model.predict(X_new) # .predict the new data
    print(predictions)
    
    # install scikit-learn
    conda install scikit-learn
# The classification chaledge
    1. Build a model
    2. Model learns from the labeled data we pass to it
    3. Pass unlabeled data to the model as input
    4. Model predicts the labels of the unseen data
    
    Labeled data = training data



 
# KNN k-Nearest Neighbors
Predict the label of a data point by Looking at the k closest labeled data points
 Taking a majority vote
 
     # Ex of model : 
         #Trainning of the model
         import pandas as pd  
         churn_df = pd.read_csv("/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/telecom_churn_clean.csv" , index_col = 1)
         
         from sklearn.neighbors import KNeighborsClassifier
         X = churn_df[["total_day_charge", "total_eve_charge"]].values  # X is feature variable / .values convert X to numpy array : each col is feature / row observation
         y = churn_df["churn"].values # y : target variable
         print(X.shape, y.shape)
             # . value returns the value stored a numpy array
         X and y have to have the same number of rows
    
          (3333, 2), (3333,)
              #BE CAREFULL of the shape of X
                  # X need to be a column np array 
                  # (2222,) is a flat 1D array does not work !
                  # Use .reshape to convert to column array
                      X = X.reshape(-1, 1) 
                      X become (2222,1)
          
         knn = KNeighborsClassifier(n_neighbors=15) # generate a Knn model with 6 neighbors
         knn.fit(X, y) # Train your model with the existing value
                 
            # Test of classification
             X_new = np.array([[56.8, 17.5],
                               [24.4, 24.1],
                               [50.1, 10.9]])
             print(X_new.shape)
         
            # Generate a prediction   
             X_new_pred = knn.predict(X_new)  
             print('Predictions: {}'.format(X_new_pred))
 
    
 
    
# Measuring the model performance
    #Accuracy :
        Total correct prediction / Total prediction
 Need to split our data to training_set and train_set
 Classically we use 20 to 30% of the data as training data.
 
 # Module to split Train_test_dataset
    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(X, y, # var to split
                                                    test_size=0.3, # % of data you want to keep as test set
                                                    random_state=21,  # Set a seed for random spliting
                                                    stratify=y)     # To keep the proportion of labels : here y is our target and is yes in 10% of the cases, so it will sample it to achieve 10% in both sub-dataset
        # --> it returns 4 subset

knn = KNeighborsClassifier(n_neighbors=6)
knn.fit(X_train, y_train) 
print(knn.score(X_test, y_test)) # To check accuracy
 88% accuracy ! not good !
 
 
 
 #model complexity
 Larger k = less complex model = can cause underfitting 
 Smaller k = more complex model = can lead to overfitting = sensitive to noise
 
 
 # Model complexity curve : testing K variable
     import numpy as np    
     # Creeating empty dictionnaries
     train_accuracies = {} 
     test_accuracies = {} 
     neighbors = np.arange(1, 26) # generate list of k from 1 to 25
     #for loop for iterating each K from 1 to 25
     for neighbor in neighbors:
                knn = KNeighborsClassifier(n_neighbors=neighbor) #generating a classifier with each K value
                knn.fit(X_train, y_train) # fit the model with training datset
                train_accuracies[neighbor] = knn.score(X_train, y_train)  # exporting in the dictionnary the score (accuracy) at the key entry (= to each k).
                test_accuracies[neighbor] = knn.score(X_test, y_test) # the same for accuracy of the test dataset
    
    # printing the result
    print(neighbors, '\n', train_accuracies, '\n', test_accuracies)
                
                
        # Ploting the result
        import matplotlib.pyplot as plt
        plt.figure(figsize=(8, 6))
        plt.title("KNN: Varying Number of Neighbors")
        plt.plot(neighbors, train_accuracies.values(), label="Training Accuracy") 
        plt.plot(neighbors, test_accuracies.values(), label="Testing Accuracy") 
        plt.legend()
        plt.xlabel("Number of Neighbors")
        plt.ylabel("Accuracy")
        plt.show()
     






#### Chapter 2 Regression

###TO KEEP IN MIND !!!
The RMSE shows the average error of our model's' predictions, so it can be compared against the standard deviation of the target value—"glucose".

# Introduction to regression
Here the TARGET VAR is continus

# Ex :
    import pandas as pd
    diabetes_df = pd.read_csv("/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/diabetes_clean.csv")
    print(diabetes_df.head())
    
    
    X = diabetes_df.drop("glucose", axis=1).values # take all value except column glucose //  .drop = delete the /axis1 =  columns / that have the name "glucose"
    y = diabetes_df["glucose"].values  # take only value of glucose column
    print(type(X), type(y)) # = np array
    
    X_bmi = X[:, 5] # --> subset col 6 index 5 corresponding to BMI columns
    print(y.shape, X_bmi.shape)
    (768,) (768,) # needs to be reshaped to become (768,1)
        
    X_bmi = X_bmi.reshape(-1, 1) 
    print(X_bmi.shape)  # reshape(-1,1) is transforming a 1D array to a column vector of shape (768,1)


    
#Reshape explanation :
np.reshape(n_row,n_col) # reshape the np.array in a table with whatever number of col and row compatible to inital table
ex : np.shape = (6,1) can become (3,2) (2,3) (1,6) 
so reshape(-1,1) transform a (1,6) or (6,) to (6,1) / # (6,) beeing a flat 1D np
    
    
    # Linear Regression
    from sklearn.linear_model import LinearRegression 
    X = X_bmi.reshape(-1,1)
    
    reg = LinearRegression() # rename the function
    reg.fit(X_bmi, y) # fit the regression model
    predictions = reg.predict(X_bmi)  # generate prediction (line plot)
    
    #plot result    
    plt.scatter(X_bmi, y) # plot observation dot as scatter plot
    plt.plot(X_bmi, predictions) # draw the regression line you have predicted
    plt.ylabel("Blood Glucose (mg/dl)") 
    plt.xlabel("Body Mass Index")
    plt.show()
 
## The basics theory of linear regression    
    Regression mechanics
    y = ax + b
    
    # Simple linear regression uses one feature
    y = target
    x = single feature
    a, b = parameters/coefficients of the model - slope, intercept
    
        # How do we choose a and b?
        Define an error function for any given line
        Choose the line that minimizes the error function Error function = loss function = cost function
        
        We calculate the square distance from the dot to the line (square because we do no want positive and negative value to cancel out) 
        
        ## OLS Ordinary Least Squares and RSS
        Ordinary Least Squares (OLS): minimize RSS Residual Sum of Square (residual = vertical distance from the line to each dot)

            # higher dimension
            y = a1x1 + a2x2 +anxn + bn
            y = target
            x1= feature 1
            x2 = feature 2
            ...
            xn = feature n
            
            scikit-learn work the same and exept as many observation as there is dimension


        #ex : with different output
        from sklearn.model_selection import train_test_split
        from sklearn.linear_model import LinearRegression
        
        # generate sub_datasets
        X_train, X_test, y_train, y_test = train_test_split(X, y, 
                                                            test_size=0.3,
                                                            random_state=42)
        # Linear regression      
           reg_all = LinearRegression()  # rename LinearRegression
           reg_all.fit(X_train, y_train)  # train the function
           y_pred = reg_all.predict(X_test) # make prediction of y depending on X_test
        
                #R^2 Correlation coeficient
                  R^2 : quantifies the variance in target values explained by the features
                   --> you can get it with .score()
                  
                 R_squared =  reg_all.score(X_test, y_test) # cakculate the coeficient correlation betwen X and y
        
        
                ## MSE Mean squared error and RMSE root mean squared error
                # here it keeps the unit of the graph and calculate the error the line
                    ###TO KEEP IN MIND !!!
                    The RMSE shows the average error of our model's' predictions, so it can be compared against the standard deviation of the target value—"glucose".
                
                from sklearn.metrics import mean_squared_error 
                # here you calculate the average error between the prediction y_pred and the actual value y_test (in the unit of the graph)
                rmse = mean_squared_error(y_test, y_pred, squared=False) # squared = FALSE is to get the RMSE (square Root of MSE)
                                                
                

                # Print the metrics
                print("R^2: {}".format(r_squared))
                print("RMSE: {}".format(rmse))
    
                ex : 24.5 mg/l of glucose --> the line predict the glucose rate in the blood with average error of 24.5 mg/l with only BMI as entry
                
                ###TO KEEP IN MIND !!!
                The RMSE shows the average error of our model's' predictions, so it can be compared against the standard deviation of the target value—"glucose".

## Cross-validation
Model performance is dependent on the way we split up the data 
Not representative of the model s ability to generalize to unseen data 
Solution: Cross-validation!

So we can split in k-fold the data :
    ex : 5-flod = 5 groups of dots (randomly)
1st run we use the 1 fold as Test_data and the rest a Train data
2st run we use the 2 fold as Test_data and the rest a Train data
.....
nst run we use the n fold as Test_data and the rest a Train data

Each time we calculate metrics and can have a indication of the influence of the split on our model power of prediction !!!

# k-fold CV = k-fold Cross-Validation
with k beeing the numebr of subgroup you make 
    
    # Exemple 
    from sklearn.model_selection import cross_val_score, KFold 
    #Instantiate a KFold object
    kf = KFold(n_splits=6,  # number of fold / split / groups
               shuffle=True, # it will shuffle the data before doing the groups
               random_state=42) # Set a seed for reproduicibility
    # instantiate the model
    reg = LinearRegression()
    # Perform the Cross validation (Default output is R_Squared)
    cv_results = cross_val_score(reg, #the function to apply
                                 X, y, # the data
                                 cv=kf) # which cross validation you want to test
    
    print(cv_results) # coressponding to the R_squared depending on the sampling for train VS test
    [0.70262578, 0.7659624, 0.75188205, 0.76914482, 0.72551151, 0.73608277] 
    # calculating the mean and std of the influence of folding / sampling
    print(np.mean(cv_results), np.std(cv_results))
    0.7418682216666667 0.023330243960652888 # Not that bad, the model is influenced only by 2% depending on the data-type
    # Calculating the 95% interval of confidence value 
    print(np.quantile(cv_results, [0.025, 0.975])) # 95% interval goes from 2.5% to 97.5% quantile
    array([0.7054865, 0.76874702])




## Regularised Regression
Aim : avoid overfiting (too sensitive)


Recall: Linear regression minimizes a loss function
It chooses a coefficient, a, for each feature variable, plus b 
Large coefficients can lead to overfitting
Regularization: Penalize large coefficients

    # RIDGE :  Ridge regression Therory
        Aim : penalise the large coef by :
            # in Ridge :
            Loss function = OLS loss function + alpha * Sum of Squared "a" (Adds the squared magnitude of coefficients as a penalty term to the loss function.)
            
            Ridge penalizes large positive or negative coefficients
            α: parameter we need to choose
            # Aplha the Hyper parameter
            Picking α is similar to picking k in KNN
            Hyperparameter: (parameter to optimise parameter) = variable used to optimize model parameters α controls model complexity
            
            α = 0 = OLS (Can lead to overfitting) 
            Very high α: Can lead to underfitting

        # RIDGE Practice
        from sklearn.linear_model import Ridge 
        scores = [] # creating a empty list
        
        for alphas in [0.1, 1.0, 10.0, 100.0, 1000.0]:
            ridge = Ridge(alpha=alphas) # instantiate Ridge for each Alphas seted above
            ridge.fit(X_train, y_train) # fiting each time the model
            y_pred = ridge.predict(X_test) 
            # obtaining R_squared
            scores.append(ridge.score(X_test, y_test)) # appending the scores in "scores" list of each model regulirised by ridge
        print(scores)
    
        plt.plot(scores)
        plt.show()

    # LASSO : Theory
        Aim : select the most important variable/feature
            loss funtion = OLS + alpha * absolute value of "a"
            
            Adds the absolute value of the magnitude of coefficients as a penalty term to the loss function. This method can shrink some coefficients to zero, effectively performing feature selection.
            Lasso can select important features of a dataset
            Shrinks the coefficients of less important features to zero
            Features not shrunk to zero are selected by lasso
            You applied lasso regression to assess feature importance, discovering that it's a powerful tool for identifying key predictors within your dataset.
        # LASSO practice
            from sklearn.linear_model import Lasso 
            scores = []
            for alfa in [0.01, 1.0, 10.0, 20.0, 50.0]:
                lasso = Lasso(alpha=alfa)  # instantiate the lasso model for each alpha value
                lasso.fit(X_train, y_train) # fit the model to data
                lasso_pred = lasso.predict(X_test) # 
                scores.append(lasso.score(X_test, y_test))
            print(scores)
            [0.99991649071123, 0.99961700284223, 0.93882227671069, 0.74855318676232, -0.05741034640016]
 
        # ex of selecting a feature match the best with glucose rate
            from sklearn.linear_model import Lasso
            X = diabetes_df.drop("glucose", axis=1).values
            y = diabetes_df["glucose"].values
            
            names = diabetes_df.drop("glucose", axis=1).columns 
            lasso = Lasso(alpha=0.1)
            lasso_coef = lasso.fit(X, y).coef_ # to extract coef attribute
            
            plt.bar(names, lasso_coef)
            plt.xticks(rotation=45)
            plt.show()
            
        We can see that the diabetes is the parameter that predict the most the glucose blood rate !
        Allow to validate the experiment, check data
        comunicate to audiance !!
        Give which feature is an important predictor to a particular target feature
        
#### Chapter 3 Fine-Tuning Your Model
# How good is your model
# Class imbalance --> Accuracy is not always a good metric
Classification for predicting fraudulent bank transactions
    99% of transactions are legitimate; 1% are fraudulent
    Could build a classifier that predicts NONE of the transactions are fraudulent 99% accurate!
    But terrible at actually predicting fraudulent transactions
    Fails at its original purpose

Class imbalance: Uneven frequency of classes
Need a different way to assess performance

# Confusion matrix
True and False positive/negative


                         Predicted   | Predicted
                          Negative   | Positive
    Accual negative   | True Negative| False positive
    --------------------------------------------------
    Actual positive   |False Negative| True positive 
    


    # Different metrics 
    Accuracy = tp + tn / total           | How often the model predict correctly (for positive and negative)
    Precision = tp / tp+fp               | high precision = lower false positive rate | low precision = overestimating positive
    Sensitivity (recall) = tp / tp + fn  | High sensitivity = low false negative rate | how many miss real positive


    # F1 score
    F1 Score = 2*( precision * sensitivity / precision + sensitivity) (Harmonique mean)
    
    give equal weight to precision and sensitivity
    --> it take in accompt the number of error and the type of error !
    --> F1 score have to be use if we search for a model to be decent a both metrics

# Code for confusion_matrix
    from sklearn.metrics import classification_report, confusion_matrix
    knn = KNeighborsClassifier(n_neighbors=7)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=42)
    knn.fit(X_train, y_train) 
    y_pred = knn.predict(X_test)

    print(confusion_matrix(y_test, y_pred))
    [[1106   11]
     [ 183   34]]
    
   precision    recall  f1-score support
        0.86     0.99     0.92      1117 
                          0.26       217

    accuracy
   macro avg
weighted avg


    
        #Exercice :
            # Import confusion matrix
            from sklearn.neighbors import KNeighborsClassifier
            from sklearn.metrics import  classification_report, confusion_matrix
            from sklearn.model_selection import train_test_split
            import pandas as pd
            
            # set knn function
            knn = KNeighborsClassifier(n_neighbors=6)
            
            #defining X, y
            diabetes_df = pd.read_csv("/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/diabetes_clean.csv")
            X = diabetes_df[["glucose","age"]].values
            y = diabetes_df['diabetes'].values
            
            # split data
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=42)
            
            # Fit the model to the training data
            knn.fit(X_train, y_train)
            
            # Predict the labels of the test data: y_pred
            y_pred = knn.predict(X_test)
            
            # Generate the confusion matrix and classification report
            print(confusion_matrix(y_test, y_pred))
            [[179  27]
             [ 56  46]]
            print(classification_report(y_test, y_pred))
            precision    recall  f1-score   support

           0       0.76      0.87      0.81       206
           1       0.63      0.45      0.53       102

    accuracy                           0.73       308
   macro avg       0.70      0.66      0.67       308
weighted avg       0.72      0.73      0.72       308
    
    
    
    
    
## Logistic regression and the ROC curve
    On the contrary to its name 
    # Logistic regression for binary classification
Logistic regression is used for classification problems
Logistic regression outputs PROBABILITIES of belonging to a certain the class

If the probability, p > 0.5: The data is labeled 1
If the probability, p < 0.5: The data is labeled 0
    
Logistic regression creats a line of separation between 2 category    

#BUT you can do it in parallele to multiple feature : 
    # Create a logistic regression model with multinomial multi-class support
    model = LogisticRegression(multi_class='multinomial', # Logistic regression set to "multinomial" for 
                               solver='lbfgs', #this is the type of solver
                               max_iter=1000)

    # Code for logistic Regression
    from sklearn.linear_model import LogisticRegression
    logreg = LogisticRegression()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    logreg.fit(X_train, y_train)
    y_pred = logreg.predict(X_test)
    
    # Ex : usign the churn dataset
    y_pred_probs = logreg.predict_proba(X_test)[:, 1] # here he ask if the probability of churn  
    print(y_pred_probs[0]) # to print the proba for the 1st client (1st row index 0)

# Probability thresholds
by default = 0.5 # logic for a BINARY decision
    
    
## The ROC curve : Receive Operative Caracteristic curve
it plots the % of True positive and false False positive rate depending on the Threshold of logistic regression

    # ploting the ROC
    from sklearn.metrics import roc_curve
    fpr, tpr, thresholds = roc_curve(y_test, y_pred_probs) 
            # fpr : false positive rate
            # tpr : true positive rate
            # thresholds : values of the thresholdd
    plt.plot([0, 1], [0, 1], 'k--') # to plot a dotted line from 0 to 1 in both fpr and tpr
    plt.plot(fpr, tpr)
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Logistic Regression ROC Curve')
    plt.show()
    
    Here the diagonal line represent a random choise will 50% TPR / 50% FPR
    
 
    # Calculate the ROC AUC (Area Under the Curve)
    the perfect model will have 1 for TPR and 0 for FPR
    --> by calculating the AUC we have how close to the perfect model ours is.
        
    # calculating AUC
        from sklearn.metrics import roc_auc_score 
        print(roc_auc_score(y_test, y_pred_probs))
        0.67 --> means that it is just 34% better than fliping a coin.
        


## Hyperparameters tunning
Now that we can evaluate the model, let's' improve it !
        
    Ridge/lasso regression: help Choosing alpha
    KNN: Choosing n_neighbors
    
Hyperparameters: Parameters we specify before fitting the model
Like alpha and n_neighbors

Theory
1. Try lots of different hyperparameter values 2. Fit all of them separately
3. See how well they perform
4. Choose the best performing values
This is called hyperparameter tuning

It is essential to use cross-validation to avoid overfitting to the test set
 We can still split the data and perform cross-validation on the training set
 We withhold the test set for final evaluation


# Method of Grid search cross-validation : GridSearchCV
    # Import
    from sklearn.model_selection import GridSearchCV
    # Kfold parameters (to not be influenced by tthe split of data)
    kf = KFold(n_splits=5, shuffle=True, random_state=42) 
    # define the parameter of the grid you want to test
    param_grid = {"alpha": np.linspace(0.0001, 1, 10),"solver": ["sag", "lsqr"]} 
    # instantiate the model
    ridge = Ridge()
    
    ridge_cv = GridSearchCV(ridge,  # Select the model
                            param_grid, # select the parameter grid to test
                            cv=kf)   # select the KFold split
    
    # we can run the model/grid search
    ridge_cv.fit(X_train, y_train)  
    # extracting the best performance parameters
    print(ridge_cv.best_params_, ridge_cv.best_score_)
    
    {'alpha': 0.0001, 'solver': 'sag'} # Best parameters of the hyperparameters
    0.7529912278705785 # mean score of the best combination

--> probleme is that the number of parameters to test growth exponetially !!!!




# alternative method : RandomizedSearchCV
--> the main diff is that you can repeat n times the same GridSearchCV usign the parameter n_iter

    from sklearn.model_selection import RandomizedSearchCV 
    # Kfold parameters (to not be influenced by tthe split of data)
    kf = KFold(n_splits=5, shuffle=True, random_state=42) 
    # define the parameter of the grid you want to test
    param_grid = {'alpha': np.linspace(0.0001, 1, 10),"solver": ['sag', 'lsqr']}  # np.arrange generate 
    # instantiate the model
    ridge = Ridge()
    
    ridge_cv = RandomizedSearchCV(ridge, # Select the model
                                  param_grid, # select the parameter grid to test
                                  cv=kf, # select the KFold split
                                  n_iter=2) # number of time we test those parameters
    
    # Train the model
    ridge_cv.fit(X_train, y_train)
    # print the best parameters
    print(ridge_cv.best_params_, ridge_cv.best_score_)
    
    # Print the best score (correlation R_square)
    test_score = ridge_cv.score(X_test, y_test) 
    print(test_score)


     # Other ex :
        # Import GridSearchCV
        from sklearn.model_selection import GridSearchCV
        
        # Set up the parameter grid
        param_grid = {"alpha": np.linspace(0.00001, 1, 20)}
        
        # Instantiate lasso_cv
        lasso_cv = GridSearchCV(lasso, param_grid, cv=kf)
        
        # Fit to the training data
        lasso_cv.fit(X_train, y_train)
        print("Tuned lasso paramaters: {}".format(lasso_cv.best_params_))
        print("Tuned lasso score: {}".format(lasso_cv.best_score_))



        # Other ex with homemade parmameters ??????
        # Create the parameter space
        params = {"penalty": ["l1", "l2"],
                 "tol": np.linspace(0.0001, 1.0, 50),
                 "C": np.linspace(0.1, 1, 50),
                 "class_weight": ["balanced", {0:0.8, 1:0.2}]}
        
        # Instantiate the RandomizedSearchCV object
        logreg_cv = RandomizedSearchCV(logreg, params, cv=kf)
        
        # Fit the data to the model
        logreg_cv.fit(X_train, y_train)
        
        # Print the tuned parameters and score
        print("Tuned Logistic Regression Parameters: {}".format(logreg_cv.best_params_))
        print("Tuned Logistic Regression Best Accuracy Score: {}".format(logreg_cv.best_score_))
        
        
        

#### Chapter 4 Preprocessing and Pipelines
## Preprocessing Data
scikit-learn requirements
    Numeric data
    No missing values
    scikit-learn will not accept categorical features by default
    
With real-world data:
This is RARELY the case
We will often need to preprocess our data first !!

    
    
    # Covertion to dummies variable
    scikit-learn will not accept categorical features by default
    So you need to creat a var for each category :
        0 if not belonging to it
        1 if belong to it
        #BECAREFULL : N-1 category required
        you need n-1 categories because if it is NOT 1 of the N-1 it is MANDATORY to belong to the last category...
        
        
    #Dealing with categorical features in Python
    OneHotEncoder()  # scikit-learn
    get_dummies() # pandas
    
                        
            
                        
        # Creation of a Function that add "" and , around each word of senquence of word.
            #goes from "Anime Blues Classical Country Electronic Hip-Hop Jazz Rap Rock"
            #       to "Anime","Blues","Classical","Country","Electronic","Hip-Hop","Jazz","Rap","Rock"
            
        def format_words(word_string):
            # Split the input string into a list of words
            words = word_string.split()
            # Enclose each word in double quotes and join them with commas
            formatted_words = ','.join([f'"{word}"' for word in words])
            return formatted_words
        
        # Example usage
        word_string = "Anime Blues Classical Country Electronic Hip-Hop Jazz Rap Rock"
        formatted_words = format_words(word_string)
        
        print(formatted_words)
        "Anime","Blues","Classical","Country","Electronic","Hip-Hop","Jazz","Rap","Rock"
                
                        
                        
                        # the df is cleaned so I will recreate the 'genre' column my self !!!          
                        import random
                        
                        # Step 1: Create a list of words
                        words_list = ["Anime","Blues","Classical","Country","Electronic","Hip-Hop","Jazz","Rap","Rock"]
                        
                        # import df cleaned (without genre)
                        music_df = pd.read_csv('/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/music_clean.csv')
                        
                        # Step 3: Fill the column with random words from the list
                        music_df['genre'] = [random.choice(words_list) for _ in range(len(music_df))]
                        
                        # Print the dataframe
                        print(music_df.head())
            
            
            # Exemple   (Now that the music_clean contains a "genre" I can follow the lesson)
            import pandas as pd
                # Doing every step manually
                music_dummies = pd.get_dummies(music_df["genre"], # generates the dummies tables
                                               drop_first=True) # # drop 1 variable as we need n-1
                print(music_dummies.head())
                   Blues  Classical  Country  Electronic  Hip-Hop  Jazz  Rap  Rock
                0      1          0        0           0        0     0    0     0
                1      0          0        0           0        0     0    0     0
                2      0          0        0           1        0     0    0     0
                3      0          1        0           0        0     0    0     0
                4      0          1        0           0        0     0    0     0
                
                # fuse the 2 tables
                music_dummies = pd.concat([music_df, music_dummies], axis=1)
                # eliminates the categorical "genre" columns 
                music_dummies = music_dummies.drop("genre", axis=1)
            
            
            
            
            
            # As the dataframe has only one categorical var, we can dummies ALL the df !!
            # it does it automatically, remove genre columns AND and genre_category_name
            music_dummies = pd.get_dummies(music_df, drop_first=True) 
            print(music_dummies.head())
                Unnamed: 0  popularity  acousticness  ...  genre_Jazz  genre_Rap  genre_Rock
             0       36506        60.0      0.896000  ...           0          0           0
             1       37591        63.0      0.003840  ...           0          0           0
             2       37658        59.0      0.000075  ...           0          0           0
             3       36060        54.0      0.945000  ...           0          0           0
             4       35710        55.0      0.245000  ...           0          0           0
             
             # it does it automatically, remove genre columns AND and genre_category_name
    
    
         
    
    
    # Linear regression with dummies variable
    from sklearn.model_selection import cross_val_score, KFold , train_test_split
    from sklearn.linear_model import LinearRegression
    import numpy as np
    
    # Trying to predict popularity by the other variable
    X = music_dummies.drop("popularity", axis=1).values
    y = music_dummies["popularity"].values
    #spliting set
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    # Cross validation
    kf = KFold(n_splits=5, shuffle=True, random_state=42)
    # instantiate
    linreg = LinearRegression()
    
    linreg_cv = cross_val_score(linreg, X_train, y_train, cv=kf, 
                                scoring="neg_mean_squared_error") # this returns the negative MSE
                                                                    # because sklearn Cross_val_score is : the higher the better
    print(np.sqrt(-linreg_cv)) # we took the neg of score (to make it positive) value and take the square root to have the RMSE)
    print(np.std(y))
    
    
    
    # DATACAMP exercie
    The model will be evaluated by calculating the average RMSE, 
    but first, you will need to convert the scores for each fold to positive values and take their square root. 
    
    The RMSE shows the average error of our model's' predictions, so it can be compared against the standard deviation of the target value—"popularity".
    
    # Create X and y
    X = music_dummies.drop('popularity', axis =1 )
    y = music_dummies['popularity']
    
    # Instantiate a ridge model
    ridge = Ridge( alpha = 0.2)
    
    # Perform cross-validation
    scores = cross_val_score(ridge, X, y, cv=kf, scoring="neg_mean_squared_error")
    
    # Calculate RMSE
    rmse = np.sqrt(-scores)
    print("Average RMSE: {}".format(np.mean(rmse)))
    print("Standard Deviation of the target array: {}".format(np.std(y)))
          
    RMSE = 8.5 VS STD(y) = 14 !!
    # So our model perform well, because it is under the STD !!!
    
    
    
## Handling missing data
    # Check if there is some missing values'
        # To print the sum of missing value using .isna() it calulate it by column automatically.
            # reminder .isna() returns bolean FALSE and TRUE Array so you can sum the TRUE because they equal to 1...
        print(music_df.isna().sum().sort_values())
    
    # Droping missing values
    ' it is admeted to drop row when there is a missing value is the total represent less than 5% of the observations.'
        # here we remove the missing row because in that columns there is less that 50 na per 1000 row
        music_df = music_df.dropna(subset=["genre", "popularity", "loudness", "liveness", "tempo"])
        print(music_df.isna().sum().sort_values())
    
    #Imputing values = educcated guesses
    Imputation - use subject-matter expertise to replace missing data with educated guesses 
    Common to use the mean
    Can also use the median, or another value
    
    For categorical values, we typically use the most frequent value - the mode
    
    MUST SPLIT OUR DATA BEFORE TO AVOID DATA LEAKAGE 
    
    
        # imputing values 
            from sklearn.impute import SimpleImputer
            
            #Separate categorical and numerical var because the imputing is note the same method
            X_cat = music_df["genre"].values.reshape(-1, 1)
            X_num = music_df.drop(["genre", "popularity"], axis=1).values
            y = music_df["popularity"].values
            
            # Split data first to avoid data leakage
            X_train_cat, X_test_cat, y_train, y_test = train_test_split(X_cat, y, test_size=0.2,random_state=12) 
            X_train_num, X_test_num, y_train, y_test = train_test_split(X_num, y, test_size=0.2,random_state=12)
            
            # Impute categorical with 'most_frequent'                                                         
            imp_cat = SimpleImputer(strategy="most_frequent") 
            X_train_cat = imp_cat.fit_transform(X_train_cat) 
            X_test_cat = imp_cat.transform(X_test_cat)
            
            # Impute numerical
            imp_num = SimpleImputer()
            X_train_num = imp_num.fit_transform(X_train_num)
            X_test_num = imp_num.transform(X_test_num)
            
            # Fuse the cat and num arrays
            X_train = np.append(X_train_num, X_train_cat, axis=1) 
            X_test = np.append(X_test_num, X_test_cat, axis=1)
    
    
    
    # Imputing a pipeline
    # in that exemple we will keep online Rock music !
        from sklearn.pipeline import Pipeline
        # remove the na from the var with less the 5%na
        music_df = music_df.dropna(subset=["genre", "popularity", "loudness", "liveness", "tempo"])
        # Convert genre to a binary feature
        music_df["genre"] = np.where(music_df["genre"] == "Rock", 1, 0) # np.where : where genre is Rock write 1 instead, otherwise write 0
        X = music_df.drop("genre", axis=1).values
        y = music_df["genre"].values
 
    
        # CREATING THE PIPELINE
            from sklearn.impute import SimpleImputer
            from sklearn.pipeline import Pipeline
            
            # Instantiate an imputer
            imputer = SimpleImputer()
            
            # Instantiate a knn model
            knn = KNeighborsClassifier (n_neighbors= 3)
            
            # Build steps for the pipeline
            steps = [("imputer", imputer), 
                     ("knn", knn)]
    
            steps = [("imputer", imp_mean),
                     ("knn", knn)]

                # Create the pipeline
                pipeline = Pipeline(steps)
                
                # Fit the pipeline to the training data
                pipeline.fit(X_train, y_train)
                
                # Make predictions on the test set
                y_pred = pipeline.predict(X_test)
                
                # Print the confusion matrix
                print(confusion_matrix(y_test, y_pred))
                [[79  9]
                 [ 4 82]]
    
    
    
    
    
## Centering and Scaling
Why scale our data?
Many models use some form of distance to inform them
Features on larger scales can DISPROPORTIONNALY influence the model 
    Example: KNN uses distance explicitly when making predictions
We want features to be on a similar scale


df.describe()# Returns ALL basic stats (count, mean, median, std quartiles, etc...

#Normalizing or standardizing (scaling and centering)
Standardization = -mean ; /variance
    --> All features are centered around zero and have a variance of one
    
Can also subtract the minimum and divide by the range
    --> All features Minimum zero and maximum one
    
Can also normalize so the data ranges from -1 to +1
    
      
# Scaling in scikit-learn
from sklearn.preprocessing import StandardScaler
X = music_df.drop("genre", axis=1).values
y = music_df["genre"].values

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=42)
# instantiate scaler
scaler = StandardScaler()
# Scale the data (only X because Y is categorical !!)
X_train_scaled = scaler.fit_transform(X_train) 
X_test_scaled = scaler.transform(X_test)
# before VS after
print(np.mean(X), np.std(X)) 
print(np.mean(X_train_scaled), np.std(X_train_scaled))
    19801.4, 71343.5
    2.26e-17, 1.0

    
    
  #Using a pipeline on a KNN model : 
    steps = [('scaler', StandardScaler()),
             ('knn', KNeighborsClassifier(n_neighbors=6))]
    # Instantiate
    pipeline = Pipeline(steps)
    # split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
    # Fit pipeline
    knn_scaled = pipeline.fit(X_train, y_train)
    # Run pipeline+model
    y_pred = knn_scaled.predict(X_test) 
    print(knn_scaled.score(X_test, y_test))
    0.81 # Score of the model on scaled data !!!
    
    
        # Doing the same on non scaled data 
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=21)
        knn_unscaled = KNeighborsClassifier(n_neighbors=6).fit(X_train, y_train) 
        print(knn_unscaled.score(X_test, y_test))
        0.53 # --> R2 only 0,5 instead of 0,8... just scaling data improve the model by 50%
    
    
  # CV and scaling in a pipeline
    from sklearn.model_selection import GridSearchCV 
    #Pipelines
    steps = [('scaler', StandardScaler()),
             ('knn', KNeighborsClassifier())]
    pipeline = Pipeline(steps)
    # Hyper parameter (as a dictionnary of list or array)
    parameters = {"knn__n_neighbors": np.arange(1, 50)} # specify the n_neighbors = balbla in the "knn__" function 

    #Spliting data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=21)
    # Cross valisation   
    cv = GridSearchCV(pipeline, param_grid=parameters) 
    cv.fit(X_train, y_train)
    y_pred = cv.predict(X_test)
    print(cv.best_score_) 0.8199999999999999 
    print(cv.best_params_) {'knn__n_neighbors': 12}
        
    
            # Ex in Datacamp
                # Import StandardScaler
                from sklearn.preprocessing import StandardScaler
                
                # Create pipeline steps
                steps = [("scaler", StandardScaler()),
                         ("lasso", Lasso(alpha=0.5))]
                
                # Instantiate the pipeline
                pipeline = Pipeline(steps)
                pipeline.fit(X_train, y_train)
                
                # Calculate and print R-squared
                print(pipeline.score(X_test, y_test))
                Goes from 0.35 to 0.61 with scaled data + lasso
    
    
            # Ex2 in Datacamp
                # Build the steps
                steps = [("scaler", StandardScaler()),
                         ("logreg", LogisticRegression())]
                pipeline = Pipeline(steps)
                
                # Create the parameter space
                parameters = {"logreg__C": np.linspace(0.001, 1, 20)}
                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, 
                                                                    random_state=21)
                
                # Instantiate the grid search object
                cv = GridSearchCV(pipeline, param_grid=parameters)
                
                # Fit to the training data
                cv.fit(X_train, y_train)
                print(cv.best_score_, "\n", cv.best_params_)
                    0.8425 
                    {'logreg__C': 0.1061578947368421}
    
    
    
## Which model to use ? : Evaluating multiple model
  Different models for different problems Some guiding principles
  #Size of the dataset
Fewer features = simpler model, faster training time
Some models require large amounts of data to perform well
  #Interpretability
Some models are easier to explain, which can be important for stakeholders
Linear regression has high interpretability, as we can understand the coefficients
  #Flexibility
May improve accuracy, by making fewer assumptions about data
KNN is a more flexible model, doesn't assume any linear relationships
    
   #It's all in the metrics
    Regression model performance:
        RMSE
        R-squared
    Classification model performance: 
        Accuracy
        Confusion matrix Precision, recall, F1-score 
        ROC AUC
    Train several models and evaluate performance out of the box
    
        # do not forget to SCALE data 
        Models affected by scaling:
            KNN
            Linear Regression (plus Ridge, Lasso) 
            Logistic Regression
            Artificial Neural Network
       Best to scale our data before evaluating models
       
       
       
       
     # Train several models and evaluate performance out of the box  
    import matplotlib.pyplot as plt
    from sklearn.preprocessing import StandardScaler
    from sklearn.model_selection import cross_val_score, KFold, train_test_split from sklearn.neighbors import KNeighborsClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.tree import DecisionTreeClassifier
    # Define value to predict "genre"
    X = music.drop("genre", axis=1).values
    y = music["genre"].values
    #Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42) 
    #Scale
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    # Instantiate the multiple models
    models = {"Logistic Regression": LogisticRegression(),
              "KNN": KNeighborsClassifier(),
              "Decision Tree": DecisionTreeClassifier()}
    # Creating empty list to store the result = accuray score here by default
    results = []
    # Starting a loop to run each model in parallel
    for model in models.values():
        kf = KFold(n_splits=6, random_state=42, shuffle=True) # luncching the cross validation for each model in the loop
        cv_results = cross_val_score(model, X_train_scaled, y_train, cv=kf)
        results.append(cv_results)
    
    plt.boxplot(results, # the value printed in result here is accuracy by default
                labels=models.keys()) # in front it will be the name of tthe model from the dictionnaries
    plt.show()
 
    
 
    # Test set performance
    for name, model in models.items():
        model.fit(X_train_scaled, y_train)
        test_score = model.score(X_test_scaled, y_test)
    
    print("{} Test Set Accuracy: {}".format(name, test_score))
    
    
    Logistic Regression Test Set Accuracy: 0.844 
    KNN Test Set Accuracy: 0.82
    Decision Tree Test Set Accuracy: 0.832
    
    
                      # Ex Datacamp 
                            models = {"Linear Regression": LinearRegression(), "Ridge": Ridge(alpha=0.1), "Lasso": Lasso(alpha=0.1)}
                            results = []
                            
                            # Loop through the models' values (as model is a dictionnary, value refers to model and key to their name)
                            for model in models.values(): #Write a for loop using model as the iterator, and model.values() as the iterable
                              kf = KFold(n_splits=6, random_state=42, shuffle=True)
                              
                              # Perform cross-validation
                              cv_scores = cross_val_score(model, X_train, y_train, cv=kf)
                              
                              # Append the results
                              results.append(cv_scores)
                            
                            # Create a box plot of the results
                            plt.boxplot(results, labels=models.values())
                            plt.show()
                            
                            
                                Linear Regression and Ridge performed the same.
                                --> let's' check whether RMSE can give a winner
                                
                            # Calculation RMSE to see the difference
                                # Import mean_squared_error
                                from sklearn.metrics import mean_squared_error as mse
                                
                                for name, model in models.items():
                                  
                                  # Fit the model to the training data
                                  model.fit(X_train, y_train)
                                  
                                  # Make predictions on the test set
                                  y_pred = model.predict(X_test)
                                  
                                  # Calculate the test_rmse
                                  test_rmse = mse(y_test, y_pred, squared=False)
                                  print("{} Test Set RMSE: {}".format(name, test_rmse))
                                  # Output
                                  Linear Regression Test Set RMSE: 0.11988851505947569
                                  Ridge Test Set RMSE: 0.11987066103299668
                                  --> 0.0001 of difference !!! 
        
                            #Visualizing classification model performance
                            In this exercise, you will be solving a classification problem where the "popularity" column 
                            in the music_df dataset has been converted to binary values, 
                            with 1 representing popularity more than or equal to the median for the "popularity" column,
                            and 0 indicating popularity below the median.
        
                            Your task is to build and visualize the results of three different models to classify whether a song is popular or not.
    
                            # Create models dictionary
                                models = {"Logistic Regression": LogisticRegression(), `
                                          "KNN": KNeighborsClassifier(),
                                          "Decision Tree Classifier": DecisionTreeClassifier()}
                                
                                results = []
                                
                                # Loop through the models' values
                                for model in models.values():
                                  
                                  # Instantiate a KFold object
                                  kf = KFold(n_splits=6, random_state=12, shuffle=True)
                                  
                                  # Perform cross-validation
                                  cv_results = cross_val_score(model, X_train_scaled, y_train, cv=kf)
                                  results.append(cv_results)
                                
                                plt.boxplot(results, labels=models.keys())
                                plt.show()
                                    
    
                            
    
                                    ## Pipeline for predicting song popularity
                                    For the final exercise, you will build a pipeline to impute missing values, scale features, 
                                    and perform hyperparameter tuning of a logistic regression model. 
                                    The aim is to find the best parameters and accuracy when predicting song genre!
                                    
                                    # Create steps
                                    steps = [("imp_mean", SimpleImputer()), # deals with na value
                                             ("scaler", StandardScaler()), # scale the data
                                             ("logreg", LogisticRegression())] # calculate the logreg
                                    
                                    # Set up pipeline
                                    pipeline = Pipeline(steps)
                                    params = {"logreg__solver": ["newton-cg", "saga", "lbfgs"], # tune the parameter Solver of logreg
                                             "logreg__C": np.linspace(0.001, 1.0, 10)} # tune the parameter C of logreg
                                    
                                    # Create the GridSearchCV object
                                    tuning = GridSearchCV(pipeline, param_grid=params) # GridsearchCV is calculating a CV among multiple parameter combination (as a grid)
                                    tuning.fit(X_train, y_train)
                                    y_pred = tuning.predict(X_test)
                                    
                                    # Compute and print performance
                                    print("Tuned Logistic Regression Parameters: {}, Accuracy: {}".format(tuning.best_score_, tuning.best_params_))
                                    #Output
                                    Tuned Logistic Regression Parameters: 0.8453333333333333, 
                                    Accuracy: {'logreg__C': 0.112, 'logreg__solver': 'newton-cg'}
                                        
    
    
    
    
    
    
    
    
#### Unsupervised Learning in Python ----------------------------------------------------

# Importation 
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import linkage, dendrogram
from scipy.cluster.hierarchy import fcluster
from sklearn.manifold import TSNE
from sklearn.decomposition import PCA
from scipy.stats import  pearsonr
from sklearn.decomposition import TruncatedSVD 
from sklearn.decomposition import NMF 
from sklearn.preprocessing import normalize 


#### Chapter 1 Clustering for Dataset Exploration
# Summary by Datacamp
You learned about transforming features to improve clustering results. 
Specifically, you explored the Piedmont wines dataset, which contains chemical and visual properties of 178 red wine samples from Italy. 
Here are the key points:
    
    'FeatureVariance:' You discovered that features with different variances can negatively impact clustering. For example, the malic acid feature has a higher variance than the od280 feature.
    'StandardScaler:' To address this, you used the StandardScaler from scikit-learn, which standardizes features to have a mean of 0 and a variance of 1. This ensures all features contribute equally to the clustering process.
    'Pipeline:' You learned to combine standardization and clustering into a single workflow using a scikit-learn pipeline. This automates the process of transforming data and then clustering it.

Here's' a code snippet demonstrating the use of StandardScaler and KMeans in a pipeline:

        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        from sklearn.cluster import KMeans
        
        # Create scaler and KMeans instances
        scaler = StandardScaler()
        kmeans = KMeans(n_clusters=3)
        
        # Create pipeline
        pipeline = make_pipeline(scaler, kmeans)
        
        # Fit pipeline to data
        pipeline.fit(samples)
        
        # Predict cluster labels
        labels = pipeline.predict(samples)

By standardizing the features before clustering, you achieved more accurate and meaningful clusters.

The goal of the next lesson is to learn about evaluating the performance of unsupervised learning models, specifically 
focusing on techniques to assess the effectiveness of clustering outcomes.






## Unsupervised learning
Clustering and dimension reduction belongs to the Unsupervised learning method

Supervised learning finds patterns for a prediction task 
E.g., classify tumors as benign or cancerous (labels)
        VS 
Unsupervised learning finds patterns in data (no labels !! pure patterns !!)
... but without a specific prediction task in mind

## Summary of KMeans
In kmeans: feature variance = feature influence on the model !!!! --> sccale the data !!!

    as any model, run on data
    --> .fit generate K clusters and keeps centroid value (coordinates/value in each features/dimensions)
    --> .predict() will assign labels based an trained centroid values !!
    
    .cluster_centers_   # get the coordiantes of centroid is an .attribute of KMeans model
    .inertia_ # return the inertia of a KMeans model (distance of the cluter from its centroid)
       
    
    
    
    
# Exemple of Kmeans in Iris dataset
from sklearn.datasets import load_iris
iris = load_iris( return_X_y=False, as_frame=False)
    iris.data # contains the np.array with petal legnth etc... 4 dimensions
    iris.target_names # contains the names of the 3 species of Iris
    iris.target # array where it is assign 0,1 or 2 to specify to which species each observation belong (cannot be qualitative because np.array!)


2D NumPy array
Columns are measurements (the features) 
Rows represent iris plants (the samples)

4 features : Petal length, petal width, sepal length, sepal width
--> meaning that there is 4 dimensions 
    
    # preparing the datasets
    samples = iris.data[0:140, :] # extract the first 140 flowers
    new_samples = iris.data[140:150, :]
    
    # Determining clusters 
    from sklearn.cluster import KMeans 
    model = KMeans(n_clusters=3) # instantiate the model
    model.fit(samples) # fit to the data
    
    labels = model.predict(samples) # predict clusters for the data
    print(labels) # Visualised each sample clusters
    
# Cluster labels for new samples
New samples can be assigned to existing clusters
k-means remembers the mean of each cluster (the "centroids")
Finds the NEAREST CENTROID to each new sample

    new_labels = model.predict(new_samples)
    
    # scatter plot the data coloring by clusters
    import matplotlib.pyplot as plt 
    xs = samples[:,0]
    ys = samples[:,1] 
    plt.scatter(xs, ys, c=labels)  # c = color by labels determin in the KMeans model above
    
    # retreive centroid values
    centroids = model.cluster_centers_
    centroids_x = centroids[:,0]
    centroids_y = centroids[:,1]
    
    # Adding the ploting of centroids
    plt.scatter (centroids_x,
                 centroids_y, 
                 marker = 'D', # the marker plotted will be a 'Diamant' shape
                 s=50)    # Selecthe "Size" of the marker plotted on the graph
    
    plt.show()
 
## Evaluating a clustering
in our example we can check correspondence with e.g. iris species
... but what if there are no species to check against? Measure quality of a clustering
Informs choice of how many clusters to look for


# Cross tabulation with pandas
Clusters vs species is a "cross-tabulation"
Use the pandas library
Given the species of each sample as a list species
print(species)
  

    # generating the cross tabulation with pandas
    import pandas as pd
    # generating a table from dictionnary of labels predicted by model and actual species known
    df = pd.DataFrame({'labels': labels, 'species': species}) 
    print(df)
    ct = pd.crosstab(df['labels'], df['species']) 
    print(ct)


# Proper way to Measure quality of a clustering
WE NEED a proper way to mesure quality if we do not have categories information !! NO A Priori knoledge

Tight cluster is better !

# Inertia measures clustering quality
Inertia : Measures how spread out the clusters are (lower is better)
Distance from each sample to centroid of its cluster
After fit() , available as attribute .inertia_
k-means attempts to minimize the inertia when choosing clusters
    
      #Exemple : 
        from sklearn.cluster import KMeans
        model = KMeans(n_clusters=3)
        model.fit(samples) 
        print(model.inertia_)

# Inertia plot and ELBOW method
By calculating Inertia for multiple K 
we can deduce the good number of cluster (no to many, not to low) 
using the ELBOW method

import numpy as np
inertia ={}
for k in np.arange (1,20,1):
    model = KMeans(n_clusters = k)
    model.fit(samples)
    inertia[k] = model.inertia_

import matplotlib.pyplot as plt 
x = list(inertia.keys())
y = list(inertia.values())
plt.plot(x,y)
plt.scatter(x,y)
plt.show()

#I could have done it with list : 
    inertias =[]
    
    inertias.append(model.inertia_)
    
    x = np.arange (1,20,1)
    y = inertias


        #Exemple of cross table : 
        # Create a KMeans model with 3 clusters: model
            model = KMeans(n_clusters = 3)
            
            # Use fit_predict to fit model and obtain cluster labels: labels
            labels = model.fit_predict(samples)
            # Create a DataFrame with labels and varieties as columns: df
            df = pd.DataFrame({'labels': labels, 'varieties': varieties})
            # Create crosstab: ct
            ct = pd.crosstab(df['labels'],df['varieties'])
            # Display ct
            print(ct)


## Transforming features for better clustering
In kmeans: feature variance = feature influence on the model !!!!
# StandardScaler
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler() # instantiate
scaler.fit(samples) # fit
StandardScaler(copy=True, with_mean=True, with_std=True) # center and scale
samples_scaled = scaler.transform(samples)  # .transform the data

# Creating a pipeline to do scaling then kmeans : 
    
    from sklearn.preprocessing import StandardScaler 
    from sklearn.cluster import KMeans
    from sklearn.pipeline import make_pipeline 
    
    scaler = StandardScaler()
    kmeans = KMeans(n_clusters=3)

    pipeline = make_pipeline(scaler, kmeans) 
    pipeline.fit(samples)
    
    labels = pipeline.predict(samples)
 
            #Results on wine
            Without feature standardization was very bad:
             varieties  Barbera  Barolo  Grignolino
             labels
             0               29      13          20
             1                0      46           1
             2               19       0          50
             
             With feature standardization:
              varieties  Barbera  Barolo  Grignolino
              labels
              0                0      59           3
              1               48       0           3
              2                0       0          65

# Normalizer()
Note that Normalizer() is different to StandardScaler(), 
 While StandardScaler() standardizes features (columns) by removing the mean and scaling to unit variance.
 Normalizer() rescales each sample (Rows) 
 
 


#### Chapter 2 Visualization with Hierarchical Clustering and t-SNE
## Vizualisation Hierachies
# Hierarchical clustering
Every country begins in a separate cluster
At each step, the two closest clusters are merged Continue until all countries in a single cluster
This is "agglomerative" hierarchical clustering

The SciPy linkage() function performs hierarchical clustering on an array of samples.
 Use the linkage() function to obtain a hierarchical clustering of the grain samples,
 and use dendrogram() to visualize the result.
    
 # Exemple
        #Perform the necessary imports
        from scipy.cluster.hierarchy import linkage, dendrogram
        import matplotlib.pyplot as plt
        
        # Calculate the linkage: mergings
        mergings = linkage(samples, method = 'complete') # Linkage is the type of hierachical clustering
        
        # Plot the dendrogram, using varieties as labels
        dendrogram(mergings, # Dendrogram is the type of plot of the clustrering
                   labels=varieties,
                   leaf_rotation=90,
                   leaf_font_size=6,
        )
        plt.show()
     
        
     
        
## Cluster labels in hierachical clustering
# Intermediate clustering & hiegh of dendrogram
--> you fix the heigh of cuting the clustering tree/dendogram
Use fcluster() and specify the heigh max

fcluster() : #Returns a NumPy array of cluster labels

the y axis represent the distance between 2 group of a cluster, 
It is calculated on different way specify by "method ="
'complete' (max distance) : the distance between clusters is the distance between the furthest points of the clusters
'single' : the distance between clusters is the distance between the closest points of the clusters.

# Extracting cluster labels using fcluster
    from scipy.cluster.hierarchy import linkage
    mergings = linkage(samples, method='complete')
    from scipy.cluster.hierarchy import fcluster
    labels = fcluster(mergings, # is the calculated linkage
                      15, # is the heigh you cut
                      criterion='distance') # is the criterion on which you cut
    print(labels)

   # Aligning cluster labels with country names
     #Given a list of strings country_names :
     import pandas as pd
     pairs = pd.DataFrame({'labels': labels, 'countries': country_names}) 
     print(pairs.sort_values('labels'))
     
     # Generating a cross tabulation
     import
     ct = pd.crosstab(df['labels'], df['countries']) 
         varieties  Canadian wheat  Kama wheat  Rosa wheat
    labels                                           
    1                      14           3           0
    2                       0           0          14
    3                       0          11           0

Here you can vizualise that the labels 1 correspond to Canadiat wheat and 2 to Rosa wheat




## t_SNE for 2 dimension maps
t-SNE = "t-distributed stochastic neighbor embedding" 
Maps samples to 2D space (or 3D)
t_SNE MAP CONSERVE THE DISTANCE BETWEEN NEAREST SAMPLES !!!
Great for inspecting datasets

BECAUSE OF THE .fit_transform YOU NEED TO RECALCULATE THE t-SNE TO ADD ANY NEW SAMPLE !!!!
(on the contrary to real predictive model with a .fit)

t-SNE axis will be different a EACH RUN !! even with same data
 
    # Ex : Visualization of Iris data
        from sklearn.datasets import load_iris
        iris = load_iris( return_X_y=False, as_frame=False)
        samples = iris.data # contains the np.array with petal legnth etc... 4 dimensions
        species = iris.target # contains the number of species 0 1 or 2 (names are in iris.target_name)
        
        # Generating t_SNE
        import matplotlib.pyplot as plt
        from sklearn.manifold import TSNE
        model = TSNE(learning_rate=100) 
        transformed = model.fit_transform(samples)  # The fit_transform fit the model AND transform the data --> new coordinates corresponding to the new virtual axis (as in PCA)
        xs = transformed[:,0]
        ys = transformed[:,1] 
        plt.scatter(xs, ys, c=species,)
        plt.show()

# t-SNE learning rate
If the learning rate is too high, the data may look like a ‘ball’ with any point approximately equidistant from its nearest neighbours.
If the learning rate is too low, most points may look compressed in a dense cloud with few outliers. 
If the cost function gets stuck in a bad local minimum increasing the learning rate may help.

 Note that many other t-SNE implementations (bhtsne, FIt-SNE, openTSNE, etc.) use a definition of learning_rate that is 4 times smaller than ours. (200 for sclearn is 800 for other)


Try few values between 50 and 200
    
t-SNE axis will be different a EACH RUN !! even with same data
 
    
   

#### Chapter 3 Decorrelating Your Data and Dimension Reduction
## Visualization of the PCA transformation
# Dimension reduction
More efficient storage and computation 
Remove less-informative "noise" features
... which cause problems for prediction tasks, e.g. classification, regression

IN REAL WORLD DATA, ONLY YOU CAN CLASSIFY OR REGRESSION ONLY AFTER DIMENSION REDUCTION otherwise it is TOO noisy !!


# Principal Component Analysis
PCA = "Principal Component Analysis" Fundamental dimension reduction technique
First step "decorrelation" (considered here) 
Second step reduces dimension (considered later)

    # Initially PCA :
    Rotates data samples to be aligned with axes 
    Shifts data samples so they have mean 0 
        #All points are aligned and centered on the 1st axis
    No information is lost
    BUT DATA are DECORRELATED after transform on the PCA axis (beccause of rotation)

# PCA in scikit-learn
PCA is a scikit-learn component like KMeans or StandardScaler
fit() learns the transformation from given data 
transform() applies the learned transformation 
    transform() can also be applied to new data 

    # ex : PCA from wine
    import pandas as pd
    wine_df = pd.read_csv("/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/wine.csv")
    samples = wine_df[['total_phenols', 'od280']]
    
    from sklearn.decomposition import PCA 
    #Instantiate the model
    model = PCA()
    # Training the model
    model.fit(samples)
    # Transfomed the data
    transformed = model.transform(samples)     # Output is an numpy array
    
Rows of transformed correspond to samples
Columns of transformed are the "PCA features"
Row gives PCA feature values of corresponding sample
Each row defines displacement from mean

    # Plotting before after transformation 
    import matoplotlib.pyplot as plt
    # before 
    plt.scatter(samples['total_phenols'], # need to call by colnames because df
                samples['od280'])
   
    # after
    plt.scatter(transformed[:,0], # Need to call columns because np.array
                transformed[:,1])
    plt.show()
    
    
    # DECORRALATION
    from scipy.stats import  pearsonr
    pearsonr(samples['total_phenols'],samples['od280'])
    --> R^2 = 0,69
    pearsonr(transformed[:,0], transformed[:,1])
    -->R^2 = 0,00000000000000027
    
    
    
    
# Axis or Components values
Principal components
Available as components_ attribute of PCA object 
Each row defines displacement from mean
print(model.components_)  



         # exemple : 
             # Import PCA
                from sklearn.decomposition import PCA
                
                # Create PCA instance: model
                model = PCA()
                
                # Apply the fit_transform method of model to grains: pca_features
                pca_features = model.fit_transform(grains)
                
                # Assign 0th column of pca_features: xs
                xs = pca_features[:,0]
                
                # Assign 1st column of pca_features: ys
                ys = pca_features[:,1]
                
                # Scatter plot xs vs ys
                plt.scatter(xs, ys)
                plt.axis('equal')
                plt.show()
                
                # Calculate the Pearson correlation of xs and ys
                correlation, pvalue = pearsonr(xs, ys)
                
                # Display the correlation
                print(correlation)

  

# Intrinsic Dimension
It is the number of dimension of PCA weed need to keep to approximate the most our data.

Intrinsic dimension = number of features needed to approximate the dataset
Essential idea behind dimension reduction
What is the most compact representation of the samples? 
--> Can be detected with PCA by calculating the Variance of each axis of PCA

INTRINSIC DIMENSION = High variance 
  
model.mean_ # Return the mean of the data columns by columns
model.components_ # returns the 'spread/variance' of the first PCA axis.
model.n_components_ # returns the number of components
model.explained_variance_ # returns the relative explained variances

        #Ex datacamp
            # Make a scatter plot of the untransformed points
            plt.scatter(grains[:,0], grains[:,1])
            
            # Create a PCA instance: model
            model = PCA()
            
            # Fit model to points
            model.fit(grains)
            
            # Get the mean of the grain samples: mean
            means = model.mean_
            
            # Get the first principal component: first_pc
            first_pc = model.components_[0,:]
            
            # Plot first_pc as an arrow, starting at mean
            plt.arrow(means[0], means[1], first_pc[0], first_pc[1], color='red', width=0.01)
            
            # Keep axes on same scale
            plt.axis('equal')
            plt.show()
            
            
            
            
            
            # Perform the necessary imports
                from sklearn.decomposition import PCA
                from sklearn.preprocessing import StandardScaler
                from sklearn.pipeline import make_pipeline
                import matplotlib.pyplot as plt
                fish_df = pd.read_csv("/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/fish.csv")
                samples = fish_df.iloc[:,1:8]
                # Create scaler: scaler
                scaler = StandardScaler()
                
                # Create a PCA instance: pca
                pca = PCA()
                
                # Create pipeline: pipeline
                pipeline = make_pipeline(scaler, pca)
                
                # Fit the pipeline to 'samples'
                pipeline.fit(samples)
                
                # Plot the explained variances
                features = range(pca.n_components_) # classify the axis by ddecresing order
                plt.bar(features, pca.explained_variance_) # plot the explained variance in %
                kernel
                label('PCA feature')
                plt.ylabel('variance')
                plt.xticks(features)
                plt.show()
                
                
                --> From that bar plot you can choose a 'Cutoff' to select the appropriate 'INTRISIC DIMENSION'
                Here from 6 dimension, only PCA1 and 2 explains almost all the variance so are sufficient to use to approximate the dataset.
 
                
 
## Dimension reduction with PCA
Represents same data, using less features 
Important part of machine-learning pipelines
 Can be performed using PCA

# Reduce dimension
PCA(n_components=2) # this keeps only the 2 first dimension !!!
--> But you need to know how many to keep before cutting !!

Retained the 2 PCA features with highest variance


# Sparse arrays and csr_matrix
"Sparse": most entries are zero
scipy.sparse.csr_matrix # Can be use instead of NumPy array
csr_matrix remembers only the non-zero entries (saves space!)
    
    # TruncatedSVD and csr_matrix
    scikit-learn PCA doesn't' support csr_matrix 
    Use scikit-learn TruncatedSVD instead 
    Performs same transformation
    
    from sklearn.decomposition import TruncatedSVD 
    model = TruncatedSVD(n_components=3) 
    model.fit(documents) # documents is csr_matrix 
    transformed = model.transform(documents)






#### Chapter 4 Discovering Interpretable Features
#DATACAMP summary

You learned about Non-negative Matrix Factorization (NMF), a technique for dimensionality reduction that is particularly 
useful for finding interpretable parts in data.
 Key points covered include:
    NMF Basics: NMF works by breaking down datasets into components and features, making it excellent for applications 
    like topic modeling in text or pattern identification in images.

    Application on Documents: By applying NMF to a collection of documents, you discovered that its components can 
    represent topics within these documents. For example, using the NMF model, you identified topics based on word frequencies across documents.

    import pandas as pd
    components_df = pd.DataFrame(model.components_, columns=words)
    print(components_df.iloc[3].nlargest())

    Application on Images: You explored how NMF can decompose images into commonly occurring patterns. 
    This was demonstrated with a dataset of LED digit images, where NMF identified the parts of the images that make up the digits.

    Comparison with PCA: 
        Unlike NMF, Principal Component Analysis (PCA) does not learn interpretable parts of data. 
        This distinction was highlighted by applying both NMF and PCA to the same dataset of LED digit images 
        and observing the components each method produced.
        
    NMF.components_ # is the values of the pattern (group of word defining a category, or a pattern in an image.)
    NMF_features # is the coef of by which you multiply each component.
    # to reconstruct the original data
      components 1 * features 1
    + components 2 * features 2
    + components n * features n
    
    # ex for lcd-digit, to create the "1" it is 0% of all components + 100% of the 2 components of the bar on the left side)
    
    

## Non-negative matrix factorization (NMF)
NMF = "non-negative matrix factorization"
Dimension reduction technique
NMF models are interpretable (unlike PCA)
Easy to interpret means easy to explain!
However, all sample features must be non-negative (>= 0)  
    
NMF expresses documents as combinations of topics (or "themes")
NMF expresses images as combinations of patterns 
    
  For documents:
  NMF components represent topics
  NMF features combine topics into documents For images, NMF components are parts of images   
  
  #for example NMF of Scientific Articles : 
    if we take EACH ROWS are NMF components and if we plot the most frequent word of a components, it gives TOPICS !!
    ex : components 1 most frequent words : species / plants / genetics / evolution / life 
         component 3 most frequent words  : education / college / university / school / prof 
  
# Using scikit-learn NMF
Follows fit() / transform() pattern 
Must specify number of components e.g.
NMF(n_components=2)
Works with NumPy arrays and with csr_matrix
       
    
    
    
   # Example word-frequency array
    Word frequency array, 4 words, many documents
    Measure presence of words in each document using "tf-idf"
    "tf" = frequency of word in document
    "idf" reduces influence of frequent words
     
    
    
   'samples'# is the word-frequency array
   from sklearn.decomposition import NMF 
   model = NMF(n_components=2) 
   model.fit(samples)
   NMF(n_components=2)
   nmf_features = model.transform(samples)
     
  print(model.components_)
  # Print the NMF features
  print(nmf_features.round(2)) # .round(2) round the numbers with 2 decimal
  
  
## NMF has components (number of dimension you keep)
... just like PCA has principal components 
Dimension of components = dimension of samples 
Entries are non-negative

[[ 0.01 0. 2.13 0.54] 
 [ 0.99 1.47 0. 0.5 ]]
   
    
# NMF features (values/coordinates in the new dimension after transformation)
NMF feature values are non-negative
Can be used to reconstruct the samples
... combine feature values with components
print(nmf_features)
[[ 0. 0.2 ] [0.19 0. ]
...
[ 0.15 0.12]] 
    
# Reconstruction of samples
Multiply components by feature values, and add up 
Can also be expressed as a product of matrices 
This is the "Matrix Factorization" in "NMF"
    
    NMF.features * NMF components_ --> almost reconstruct the original sample
    
    
       # Ex DATACAMP
       # Import NMF
        from sklearn.decomposition import NMF
        
        # Create an NMF instance: model
        model = NMF(n_components=6)
        
        # Fit the model to articles if wikipedia
        model.fit(articles)
        
        # Transform the articles: nmf_features
        nmf_features = model.transform(articles)
        
        # Print the NMF features
        print(nmf_features.round(2))

            # Import pandas
            import pandas as pd
            
            # Create a pandas DataFrame: df
            df = pd.DataFrame(nmf_features, index=titles)
            
            # Print the row for 'Anne Hathaway'
            print(df.loc[['Anne Hathaway']])
            
            # Print the row for 'Denzel Washington'
            print(df.loc[['Denzel Washington']])
                      0    1    2      3    4    5
Anne Hathaway      0.004  0.0  0.0  0.576  0.0  0.0
                     0      1    2      3    4    5
Denzel Washington  0.0  0.006  0.0  0.422  0.0  0.0
    
    
    Notice that for both actors, the NMF feature 3 has by far the highest value. 
    This means that both articles are reconstructed using mainly the 3rd NMF component.
    In the next video, you'll see why: NMF components represent topics (for instance, acting!).
    
    
    
## NMF Learns interpretable parts
Example: NMF learns interpretable parts
Word-frequency array articles (tf-idf)
20,000 scientific articles (rows)
800 words (columns) 

# 800 selected words and we have the frequency of appeareance in the 20 000 articles.

To huge to store so dimension reduction : NMF --> 10 dimensions.


print(articles.shape) 
(20000, 800)
from sklearn.decomposition import NMF 
nmf = NMF(n_components=10) 
nmf.fit(articles)
NMF(n_components=10)
print(nmf.components_.shape) 
(10, 800) 
# Compare to the 20 000 rows, we have now only 10 rows !!! magic !!


EACH ROWS are NMF components and if we plot the most frequent word of a components, it gives TOPICS !!
ex : components 1 most frequent words : species / plants / genetics / evolution / life 
     component 3 most frequent words  : education / college / university / school / prof 
    
    
For documents:
NMF components represent topics
NMF features combine topics into documents For images, NMF components are parts of images   
    
    
    
    
            #Example from DATACAMP : 
               # NMF learns topics of documents
                In the video, you learned when NMF is applied to documents, the components correspond to topics of documents, 
                and the NMF features reconstruct the documents from the topics. 
                Verify this for yourself for the NMF model that you built earlier using the Wikipedia articles. 
                Previously, you saw that the 3rd NMF feature value was high for the articles about actors Anne Hathaway and Denzel Washington. 
                
                In this exercise, identify the topic of the corresponding NMF component.
                The NMF model you built earlier is available as model, while words is a list of the words that label the columns of the word-frequency array.
                After you are done, take a moment to recognize the topic that the articles about Anne Hathaway and Denzel Washington have in common!
    
               # Import pandas
                import pandas as pd
                
                # Create a DataFrame: components_df
                components_df = pd.DataFrame(model.components_, columns = words)  # so that columns are labeled by the words.
                print(components_df.head())
                # Print the shape of the DataFrame
                print(components_df.shape)
                # output = (6, 13125) because I define my model using 6 components.
                
                # Select row 3: component
                component = components_df.iloc[3]
                
                # Print result of nlargest
                print(component.nlargest()) # returns the 5 largest
                film       0.628
                award      0.253
                starred    0.245
                role       0.211
                actress    0.186
                Name: 3, dtype: float64   
    
    
                Great work! Take a moment to recognise the topics that the articles about Anne Hathaway and Denzel Washington have in common!
    
    
    
    
## Grayscale images
"Grayscale" image = no colors, only shades of gray
Measure pixel brightness
Represent with value between 0 and 1 (0 is black) 
Convert to 2D array    
    
    
Enumerate the entries
Row-by-row
From left to right, top to bottom 
ex for an image of 3 pixel x 2 pixel 
[[0. , 0.5 , 0.2]
 [1 ,  0.2 , 0.8]]
    
# FLATEN it to fit into a single line   
    [[0. , 0.5 , 0.2, 1 ,  0.2 , 0.8]]
    
# Collection of image FLATEN --> There we can use NMF
Collection of images of the same size Encode as 2D array
Each row corresponds to an image 
Each column corresponds to a pixel
... can apply NMF!    
    
# Revert by reshaping :
import numpy as np
flat = np.array([0. , 0.5 , 0.2, 1 ,  0.2 , 0.8])
original_image = flat.reshape((2,3))
    
    
# Ploting the orignal image
from matplotlib import pyplot as plt
plt.imshow(original_image, cmap='gray', interpolation='nearest') 
plt.show()    
    
    
    
    
    
           # Example from DATACAMP
           In the following exercises, you'll' use NMF to decompose grayscale images into their commonly occurring patterns. 
           Firstly, explore the image dataset and see how it is encoded as an array.
           You are given 100 images as a 2D array samples, where each row represents a single 13x8 image.
           The images in your dataset are pictures of a LED digital display.
            
            
            # Import pyplot
            from matplotlib import pyplot as plt
            import pandas as pd
            import numpy as np
            # loading lcd-digits
            samples = np.genfromtxt("/Users/yanntapponnier/MEGA/Bio_informatics/Python/Projects/Datacamp/lcd-digits.csv", delimiter=',') 
            # Select the 0th row: digit
            digit = samples[0]
            
            # Print digit
            print(digit)
            
            # Reshape digit to a 13x8 array: bitmap
            bitmap = digit.reshape(13,8)
            
            # Print bitmap
            print(bitmap)
            
            # Use plt.imshow to display bitmap
            plt.imshow(bitmap, cmap='gray', interpolation='nearest')
            plt.colorbar()
            plt.show()
            
            
    #Creation of the function : show_as_image()
    def show_as_image(sample):
        bitmap = sample.reshape((13, 8))
        plt.figure()
        plt.imshow(bitmap, cmap='gray', interpolation='nearest')
        plt.colorbar()
        plt.show()            
            
        
        ## Running the NMF on sample set of 100 image
            ## Import NMF
            from sklearn.decomposition import NMF
            
            # Create an NMF model: model
            model = NMF(n_components = 7)
            
            # Apply fit_transform to samples: features
            features = model.fit_transform(samples)
            
            # Call show_as_image on each component
            for component in model.components_:
                show_as_image(component)
            
            # Select the 0th row of features: digit_features
            digit_features = features[0]
            
            
            # Print digit_features
            print(digit_features)     
    
    
    Here whe have printed out what looks like each components of the NMF of lcd digit !!!!
    the point is to compare the output to PCA
            
            # Import PCA
            from sklearn.decomposition import PCA
            
            # Create a PCA instance: model
            model = PCA(n_components = 7)
            
            # Apply fit_transform to samples: features
            features = model.fit_transform(samples)
            
            # Call show_as_image on each component
            for component in model.components_:
                show_as_image(component)
    
    
    
    
## Building recommender systems using NMF  
Finding similar articles
Engineer at a large online newspaper
Task: recommend articles similar to article being read by customer
Similar articles should have similar topics 
    
    
# Versions of articles
Different versions of the same document have same topic proportions
... exact feature values may be different!
E.g. because one version uses many meaningless words
 # - strong verison "Dog bites man" : dog 0.3 / bites 0,3
 # - weak version "you may have heard, unfortunately it seems that a man may have been bitten by a dog" : dog 0,03 / bitten 0,03
 
 SO COMPARING DIRECTLY THE NUMBERS DOES NOT WORK !!!
 --> but the proportion are the keep between them
 
 --> WE CAN COMPARE THE COSINE of the line
    
    
    
# COSINE similarities
   # cosine (from 0 to 1)
   # Use normalize data 
   # calculate cosine with .dot()
   
from sklearn.preprocessing import normalize 
norm_features = normalize(nmf_features)
# if that article as an index 23
current_article = norm_features[23,:] 
similarities = norm_features.dot(current_article)  # .dot method to calculate cosine similarities
print(similarities) 
    
# DataFrames and labels
Label similarities with the article titles, 
using a DataFrame Titles given as a list: "titles"

import pandas as pd
norm_features = normalize(nmf_features) 
df = pd.DataFrame(norm_features, index=titles) 
current_article = df.loc['Dog bites man'] 
similarities = df.dot(current_article) 
print(similarities.nlargest())
# output is the 5 first with best cosine 
    # meaning the articles with titles containing the same topic even with different words !
    


            # Datacamp example :
                # Perform the necessary imports
                import pandas as pd
                from sklearn.preprocessing import normalize
                
                # Normalize the NMF features: norm_features
                norm_features = normalize(nmf_features)
                
                # Create a DataFrame: df
                df = pd.DataFrame(norm_features, index = titles)
                
                # Select the row corresponding to 'Cristiano Ronaldo': article
                article = df.loc['Cristiano Ronaldo']
                
                # Compute the dot products: similarities
                similarities = df.dot(article)

                # Display those with the largest cosine similarity
                print(similarities.nlargest())
                Cristiano Ronaldo                1.0
                Franck Ribéry                    1.0
                Radamel Falcao                   1.0
                Zlatan Ibrahimović               1.0
                France national football team    1.0
                dtype: float64




                    #In this exercise and the next, 
                    you'll' use what you've' learned about NMF to recommend popular music artists! 
                    You are given a sparse array "artists" whose rows correspond to artists and whose columns correspond to users. 
                    The entries give the number of times each artist was listened to by each user.
    
                    In this exercise, build a pipeline and transform the array into normalized NMF features.
                    The first step in the pipeline, MaxAbsScaler, transforms the data so that all users have the same influence on the model,
                    regardless of how many different artists they've' listened to. 
                    In the next exercise, you'll' use the resulting normalized NMF features for recommendation!

                    # Perform the necessary imports
                    from sklearn.decomposition import NMF
                    from sklearn.preprocessing import MaxAbsScaler, Normalizer
                    from sklearn.pipeline import make_pipeline
                    
                    # Create a MaxAbsScaler: scaler
                    scaler = MaxAbsScaler() # allow to scale the user by their own number of listen artist. each user will have the same weight (scale = var = 1)
                    
                    # Create an NMF model: nmf
                    nmf = NMF(n_components= 20)
                    
                    # Create a Normalizer: normalizer
                    normalizer = Normalizer()
                    
                    # Create a pipeline: pipeline
                    pipeline = make_pipeline(scaler,nmf,normalizer)

                    # Apply fit_transform to artists: norm_features
                    norm_features = pipeline.fit_transform(artists)


                    Suppose you were a big fan of Bruce Springsteen - which other musical artists might you like? 
                    Use your NMF features from the previous exercise and the cosine similarity to find similar musical artists.
                    A solution to the previous exercise has been run, so norm_features is an array containing the normalized NMF features as rows.
                    The names of the musical artists are available as the list artist_names.
                    # Import pandas
                    import pandas as pd
                    
                    # Create a DataFrame: df add the 500 artist names as row index
                    df = pd.DataFrame(norm_features, index = artist_names)
                    
                    # Select row of 'Bruce Springsteen': artist
                    artist = df.loc['Bruce Springsteen']
                    
                    # Compute cosine similarities: similarities using .dot method
                    similarities = df.dot(artist)
                    
                    # Display those with highest cosine similarity
                    print(similarities.nlargest())
                    Bruce Springsteen    1.000
                    Neil Young           0.956
                    Van Morrison         0.872
                    Leonard Cohen        0.865
                    Bob Dylan            0.859








#### Linear Classifier in Python ----------------------------------------------------
import sklearn.datasets
from sklearn.neighbors import KNeighborsClassifier 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.svm import SVC
from sklearn.linear_model import SGDClassifier

# MY SUMMARY
# Logistic regression in sklearn:
linear_model.LogisticRegression()

    #Key hyperparameters in sklearn:
        C #(inverse regularization strength) 
        penalty # (type of regularization) 
        multi_class # (type of multi-class)

    

# SVM in sklearn:
svm.LinearSVC() # for linear SVM
svm.SVC() # for kernel SVM
     
    # Key hyperparameters in sklearn:
        C #(inverse regularization strength)
        kernel #(type of kernel)
        gamma # apply only to rbf, inverse RBF smoothness)


#Logistic regression:
    - Is a linear classifier
    - Can use with kernels, but slow
    - Outputs meaningful probabilities
    - Can be extended to multi- class
    - All data points affect fit L2 or L1 regularization
         

#Support vector machine (SVM):
    - Is a linear classifier
    - Can use with kernels, and fast
    - Does not naturally output probabilities
    - Can be extended to multi- class
    - Only "support vectors" affect fit
    - Conventionally just L2 regularization





 

# transformation using "get_features()
get_features('text that youi want to extract meaning)"
The get_features('blablabla') function appears to be part of a code context, 
likely related to natural language processing (NLP) or machine learning. 
This function likely extracts features from the input review1 to be used in further analysis, 
such as sentiment analysis, classification, or other text processing tasks. 

- Text Preprocessing
- Feature Extraction Techniques (including tf_idf)
- Additional Features (complex scores like "Sentiment Scores:")




#### Chapter 1 Applying logistic regression and SVM
## REMIDER
    # Ex of dataset
    import sklearn.datasets
    newsgroups = sklearn.datasets.fetch_20newsgroups_vectorized() 
    X, y = newsgroups.data, newsgroups.target
    X.shape
     (11314, 130107)
    y.shape
    (11314,)
    
    # Fit/ predict
    from sklearn.neighbors import KNeighborsClassifier 
    knn = KNeighborsClassifier(n_neighbors=1) # instantiate
    knn.fit(X,y) # Fit
    y_pred = knn.predict(X) # Predict
    
    # Model evaluation
    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(X, y)
    knn.fit(X_train, y_train) 
    knn.score(X_test, y_test) # Score = Accurary by default for Knn
    0.6662
    
    
    
## Applying logistic regression and SVM 
logistic regression is a linear classifier

    #Ex : with built in wine dataset
    import sklearn.datasets
    wine = sklearn.datasets.load_wine() # It is a BUNCH object with data / target / target_names
    from sklearn.linear_model import LogisticRegression 
    lr = LogisticRegression()
    lr.fit(wine.data, wine.target)
    lr.score(wine.data, wine.target)
    0.9991 # accuracy
    
    # Confidence/proba of predicting the good category for each class
    lr.predict_proba(wine.data[:1])
    array([[9.966e-01, 2.740e-03, 6.787e-04]])
    # Meaning that it is super good for category 1 :0.9966, not good for cat 2 and 3 : 0,027 and 0,00067
    
--> SEE IN CHAPTER 3  for SUPPORT VECTOR MODEL SVM
  #linearSVC : Linear Support Vector Classifier 
  import sklearn.datasets
  wine = sklearn.datasets.load_wine()
  from sklearn.svm import LinearSVC
  svm = LinearSVC()
  svm.fit(wine.data, wine.target) 
  svm.score(wine.data, wine.target)
  0.95
  
  # We can use non lienar SVC
  import sklearn.datasets
  wine = sklearn.datasets.load_wine() 
  from sklearn.svm import SVC
  svm = SVC()
  svm.fit(wine.data, wine.target)
  svm.score(wine.data, wine.target)
  0.708
  
  #Model complexity review:
  Underfitting: model is too simple, low training accuracy 
  Overfitting: model is too complex, low test accuracy
  
    
    
## Linear Decision Boundaries : what is linear in a linear classifier ?
Linear model = Linear boundaries between classes
    Can be line in 2D, plan in 3D or hyper-plan in 4D or nD....

Non linear model =Non linear boudaries
    
    
    
    # Ex classifier and boundaries
    from sklearn.linear_model import LogisticRegression
    from sklearn.svm import SVC, LinearSVC
    from sklearn.neighbors import KNeighborsClassifier
    import numpy as np
    
    


    #loading dataset wine
    import sklearn.datasets
    wine = sklearn.datasets.load_wine()
    X = wine.data
    y = wine.target
    
    # Define the classifiers
    classifiers = [LogisticRegression(),SVC(), LinearSVC(), KNeighborsClassifier() ]
    
    # Fit the classifiers
    for c in classifiers:
        c.fit(X,y)
    
    # Plot the classifiers
    plot_4_classifiers(X, y, classifiers)
    plt.show()
    --> ex for ploting the border: https://scikit-learn.org/stable/auto_examples/svm/plot_iris_svc.html
 
    
 
#### Chapter 2 Loss functions
## Linear classifiers: prediction equations
Mathematical Concepts
np.array multiplication
x = np.arange(3)
x
 array([0, 1, 2])
y = np.arange(3,6) 
y
 array([3, 4, 5])
# Multipling x*y is multiplying each value index by index
x*y
 array([0, 4, 10])

#Dot product : sum of the multiplication 'x @ y'
np.sum(x*y)
14
x@y
14
x@y is called the dot product of x and y , and is written x ⋅ y.


# Linear classifier prediction
raw model output = coefficients ⋅ features + intercept
                        a x                +    b
                        
Linear classifier prediction: compute raw model output, check the sign
if positive, predict one class
if negative, predict the other class


Logisitic reg and SVM have different '.fit' method but the same '.predict' function
 

  #ex with real data
  How LogisticRegression makes predictions (cont.)
  
  lr.coef_ # to have access to the coef
  lr.coef_@ X[10] # to have access to the actual dotprocut coef feature, here for the 11th entry of X 
  
    lr.coef_ @ X[10] + lr.intercept_ # raw model output
    array([-33.78572166]) 
    # as the result is negative, the model predict that this dot (X[10]) is classify as class 0 
    lr.coef_ @ X[20] + lr.intercept_ # raw model output
    array([ 0.08050621])
    # as the result is positive, the model predict that this dot (X[20]) is classify as class 1





# What is a loss function ?
All model want to minimism something...

you will test many parameters (coef and intersect) and select the one that minimism the most something.
Loss function = penalty score you will attribute to any model version.

# Least squared : the square lost ONLY FOR REGRESSION (quantitative)
scikit-learn's LinearRegression minimizes a loss: n
  ∑(true ith target value − predicted ith target value)2 i=1

Minimization is with respect to coefficients or parameters of the model.
Note that in scikit-learn model.score() isn't necessarily the loss function.

Loss function = penalty score you will attribute to any model version.
.fit() is the function that will minimis the loss of the model

.fit() is fiting the model to the data (help choosing the best version)
.score() is tel us how good we are doing it (help quantifying how much it is)

Most of the time in models the 2 are the same metrics



# Squared loss does not work for classifiers because prediction on CATEGORIES !!!
# The 0-1 LOSS
Squared loss not appropriate for classification problems (more on this later).
A natural loss for classification problem is the number of errors.
This is the 0-1 loss: 
    'it's' 0 for a correct prediction
    '1 for an incorrect prediction
    
By summing the prediction on ALL data prediction we can have the best

But this loss is hard to minimize! (for logistic regression and SVM it is note how it is done in practice, there is a clever way)


# Function of minimization 
from scipy.optimize import minimize 
minimize(np.square, 0).x
Try to minimize the 'square funtion', you predict 0 


        #Ex DATACAMP of loss function
        # The squared error, summed over training examples
        def my_loss(w):
            s = 0
            for i in range(y.size):
                # Get the true and predicted target values for example 'i'
                y_i_true = y[i]
                y_i_pred = w@X[i]
                s = s + (y_i_true-y_i_pred)**2
            return s
        
        # Returns the w that makes my_loss(w) smallest
        w_fit = minimize(my_loss, X[0]).x
        print(w_fit)
        
        # Compare with scikit-learn's LinearRegression coefficients
        lr = LinearRegression(fit_intercept=False).fit(X,y)
        print(lr.coef_, lr.fit_intercept)



# Loss function diagramm
WE ARE FITING A MODEL BY MINIMIZING THE LOSS
by changing the loss function the model is fited deferently.

# It is stupid to have a least square funtion as a loss function for classifier !!!
Using a 'least square' as a classifier does not make sens because we have high value of loss even for correct answer but far away from the prediction value
with 'least square' we have high penality a soon a we shift from the expected value (from both side)

For classifier, only  sign matters positive or negative

'Logistic' is a smooth log-shaped curved
'SVM' is a hinge (straight line then horizontal after a certain number --> that way we do not have penalty when we are correct.

# Mathematical functions for logistic and hinge losses
def log_loss(raw_model_output):
   return np.log(1+np.exp(-raw_model_output))

def hinge_loss(raw_model_output):
   return np.maximum(0,1-raw_model_output)

# Create a grid of values and plot
grid = np.linspace(-2,2,1000)

plt.plot(grid, log_loss(grid), label='logistic')
plt.plot(grid, hinge_loss(grid), label='hinge')
plt.legend()
plt.show()






                    #Ex DATACAMP of loss function
                    
                    # The squared error, summed over training examples
                    def my_loss(w):
                        s = 0
                        for i in range(y.size):
                            # Get the true and predicted target values for example 'i'
                            y_i_true = y[i]
                            y_i_pred = w@X[i]
                            s = s + (y_i_true-y_i_pred)**2 # HERE WE CALCULATE THE SQUARED DISTANCE OF predicted vs actual value
                        return s
                    
                    # Returns the w that makes my_loss(w) smallest
                    w_fit = minimize(my_loss, X[0]).x
                    print(w_fit)
                    
                    # Compare with scikit-learn's LinearRegression coefficients
                    lr = LinearRegression(fit_intercept=False).fit(X,y)
                    print(lr.coef_, lr.fit_intercept)




                    # The logistic loss, summed over training examples
                    def my_loss(w):
                        s = 0
                        for i in range(y.size):
                            raw_model_output = w@X[i]
                            s = s + log_loss(raw_model_output * y[i]) # Here it is logistic regression:  np.log(1+np.exp(-raw_model_output))
                        return s
                    
                    # Returns the w that makes my_loss(w) smallest
                    w_fit = minimize(my_loss, X[0]).x
                    print(w_fit)
                    
                    # Compare with scikit-learn's LogisticRegression
                    lr = LogisticRegression(fit_intercept=False, C=1000000).fit(X,y)
                    print(lr.coef_)



#### Chapter 3 Logistic regression
## Logistic regression and regularization
Regularization is penalizing large coeficient

Globaly a regularization is adding a terme in the loss function to do something (penalizing large coeficient)
As a result, we can loose efficiency / accuracy of the model on the Train set 
BUT generaly we performe better on Test set !!

model Overfited to the train data CANNOT generalise on Test data : accuracy 0.99 and 0.5 = overfitted !!!
Model regulirized, not optimal for train data but CAN generalised better : accuracy 0.8 and 0.88 = nice !!! 

Small 'C'   C = 0.01 # Strong regularization
Large 'C'   C = 100  # weak regularization



## L1 and L2 regularization
For Linear regression we use Lasso and Ridge
Outside LinearRegression, we use L1 and L2 
Lasso = linear regression with L1 regularization
Ridge = linear regression with L2 regularization


lr_L1 = LogisticRegression(solver='liblinear', # here we use this solver because the default one is not compatible with 'l1' regularisation
                           penalty='l1') 
lr_L2 = LogisticRegression() # penalty='l2' by default

lr_L1.fit(X_train, y_train)
lr_L2.fit(X_train, y_train)
 plt.plot(lr_L1.coef_.flatten())
 plt.plot(lr_L2.coef_.flatten())


L1 eq to LASSO regularization

it put a lot of feature coef to 0
—> meaning that it ignore that feature to be predictive in the model !!!
the Highest the coef, the more important the feature is in the prediction;

BECAUSE the prediction[i] is the sum of each feature value [i] * model_curve

So because of large coef, here feature 10 and 23 are the 2 most important



        # Ex : DATACAMP
        # Train and validaton errors initialized as empty list
        
        train_errs = list()
        valid_errs = list()
        
        # Loop over values of C_value
        for C_value in [0.001, 0.01, 0.1, 1, 10, 100, 1000]:
            # Create LogisticRegression object and fit
            lr = LogisticRegression( C = C_value)
            lr.fit(X_train, y_train,)
            
            # Evaluate error rates and append to lists
            train_errs.append( 1.0 - lr.score(X_train, y_train,) )
            valid_errs.append( 1.0 - lr.score(X_valid, y_valid,) )
            
        # Plot results
        plt.semilogx(C_values, train_errs, C_values, valid_errs)
        plt.legend(("train", "validation"))
        plt.show()
        
        --> # CF image TRAIN VS VALID in the folder
        C = 0.01 is the best !!!



        # DATACAMP ex :
        # HERE We'll search for the best value of C using scikit-learn's GridSearchCV()
        # Specify L1 regularization
        lr = LogisticRegression(solver='liblinear', penalty = 'l1')
        
        # Instantiate the GridSearchCV object and run the search
        searcher = GridSearchCV(lr, {'C':[0.001, 0.01, 0.1, 1, 10]})
        searcher.fit(X_train, y_train)
        
        # Report the best parameters
        print("Best CV params", searcher.best_params_)
        
        # Find the number of nonzero coefficients (selected features)
        best_lr = searcher.best_estimator_
        coefs = best_lr.coef_
        print("Total number of features:", coefs.size)
        print("Number of selected features:", np.count_nonzero(coefs))
        
        
        # Output:
        Best CV params {'C': 1} # best parameters
         
        Total number of features: 2500
        Number of selected features: 1219 # We have discarded 1281 feature !!!
        
        
        
        
        # DATACAMP ex : 
        # Identifying the most positive and negative words
        In this exercise we'll' try to interpret the coefficients of a logistic regression fit on the movie review sentiment dataset. 
        The model object is already instantiated and fit for you in the variable lr.

        In addition, the words corresponding to the different features are loaded into the variable vocab.
        For example, since vocab[100] is "think", that means feature 100 corresponds to the number of times the word "think" appeared in that movie review.
        
        # Get the indices of the sorted cofficients
        inds_ascending = np.argsort(lr.coef_.flatten()) 
        inds_descending = inds_ascending[::-1]
        
        # Print the most positive words
        print("Most positive words: ", end="")
        for i in range(5):
            print(vocab[inds_descending[i]], end=", ")
        print("\n")
        
        # Print most negative words
        print("Most negative words: ", end="")
        for i in range(5):
            print(vocab[inds_ascending[i]], end=", ")
        print("\n")
        
        # Output
        Most negative words: favorite, superb, noir, knowing, excellent, 
        Most positive words: worst, disappointing, waste, boring, lame, 

        

        
## Logistic regression and probabilities
before it was HARD decision,
Here it is probabilistic decision with confidence.
        
The smaller C, the greater the regularization.
    Coef are smaller 
    Including INTERCEPT
    Max probability decreases (in the corner)
    —> means the model is less over-confidente 
    —> less overfitted.     
            
slope = ratio of coef
confidence = magnitude of coef (hypothenus generated by 2 vector = pytagore)            
  

  
# How the probability is computed ?

It comes from the raw model output
--> "S" Shape curve,
the further away from 0 the greater the proba


        # Ex DATACAMP
        # Set the regularization strength
        model = LogisticRegression(C=0.1)
        
        # Fit and plot
        model.fit(X,y)
        plot_classifier(X,y,model,proba=True)
        
        # Predict probabilities on training points
        prob = model.predict_proba(X)
        print("Maximum predicted probability", np.max(prob))
        
        
        # Ex 2
        lr = LogisticRegression()
        lr.fit(X,y)
        
        # Get predicted probabilities
        proba = lr.predict_proba(X)
        
        # Sort the example indices by their maximum probability
        proba_inds = np.argsort(np.max(proba,axis=1))
        
        # Show the most confident (least ambiguous) digit
        show_digit(proba_inds[-1], lr)
        
        # Show the least confident (most ambiguous) digit
        show_digit(proba_inds[0], lr)







## Multiclass Logistic Regression
# ONE-VS-REST VS Multimodal classifier

Combining binary classifiers with ONE-VS-REST

# Doing it manually 
  lr0.fit(X, y==0) # fiting the lr function to X when y equal the category 0
  lr1.fit(X, y==1) # fiting the lr function to X when y equal the category 1
  lr2.fit(X, y==2) # fiting the lr function to X when y equal the category 2
  
# get raw model output 
lr0.decision_function(X)[0]
6.124
lr1.decision_function(X)[0]
-5.429
lr2.decision_function(X)[0]
-7.532

--> to make a decision, we take tha MAXIMUM output (max confidence) --> we can say that X[0] is class 0

# Doing it automatically
lr = LogisticRegression(multi_class='ovr') # OVR = One-VS-Rest
 lr.fit(X, y)
lr.predict(X)[0]
0
       




'One-vs-rest:' # standard in SVM
fit a binary classifier for each class
predict with all, take largest output
pro: simple, modular
con: not directly optimizing accuracy
common for SVMs as well can produce probabilities



"Multinomial" or "softmax": # standard in neural network
fit a single classifier for all classes
prediction directly outputs best class
con: more complicated, new code
pro: tackle the problem directly
possible for SVMs, but less common
can produce probabilities



## Model coefficients for multi-class
  lr_ovr = LogisticRegression(multi_class='ovr') 
  lr_ovr.fit(X,y)
lr_ovr.coef_.shape
(3,13)
lr_ovr.intercept_.shape
(3,)
# --> It have a 3 group of 13 coef, 1 per fearture times 3 class  + 3 intercept


# "Multinomial" or "softmax":
lr_mn = LogisticRegression(multi_class="multinomial") 
lr_mn.fit(X,y)
lr_mn.coef_.shape
(3,13)
lr_mn.intercept_.shape
(3,)



                # ex datacamp 
                # Fit one-vs-rest logistic regression classifier
                lr_ovr = LogisticRegression(multi_class= 'ovr')
                lr_ovr.fit(X_train, y_train)
                
                print("OVR training accuracy:", lr_ovr.score(X_train, y_train))
                print("OVR test accuracy    :", lr_ovr.score(X_test, y_test))
                
                # Fit softmax classifier
                lr_mn = LogisticRegression(multi_class= 'multinomial')
                lr_mn.fit(X_train, y_train)
                
                print("Softmax training accuracy:", lr_mn.score(X_train, y_train))
                print("Softmax test accuracy    :", lr_mn.score(X_test, y_test))
                 # here 1 single pack but of course same size.    

                OVR training accuracy: 0.9955456570155902
                OVR test accuracy    : 0.9644444444444444
                Softmax training accuracy: 1.0
                Softmax test accuracy    : 0.9688888888888889

                

                # Print training accuracies
                print("Softmax     training accuracy:", lr_mn.score(X_train, y_train))
                print("One-vs-rest training accuracy:", lr_ovr.score(X_train, y_train))
                
                # Create the binary classifier (class 1 vs. rest)
                lr_class_1 = LogisticRegression(C=100, multi_class= 'ovr')
                lr_class_1.fit(X_train, y_train==1)
                
                # Plot the binary classifier (class 1 vs. rest)
                plot_classifier(X_train, y_train==1, lr_class_1)


                

                Instead of using LinearSVC, we'll now use scikit-learn's SVC object, 
                which is a non-linear "kernel" SVM (much more on what this means in Chapter 4!). 
                Again, your task is to create a plot of the binary classifier for class 1 vs. rest.



#### Chapter 4 Support Vector Machines or SVM
Summary of Datacamp

    Non-linear Separability: You saw how a dataset that isn't linearly separable in its original space can become separable in a transformed feature space.
    For example, by squaring each feature, points close to (0,0) become distinguishable from those farther away, 
    allowing a linear SVM to classify them accurately.
    
    Kernel Trick: The lesson introduced the concept of kernels, which allow SVMs to operate in a high-dimensional feature space
    without explicitly computing the coordinates of the data in that space. This is computationally efficient and powerful for handling complex datasets.
    
    RBF Kernel: You explored the Radial Basis Function (RBF) kernel, a popular choice for SVMs, 
    which can handle cases where the relationship between class labels and attributes is non-linear. 
    The RBF kernel effectively creates a complex, high-dimensional boundary to separate classes.
    Hyperparameter Tuning: The importance of tuning SVM hyperparameters, like C for regularization and gamma for the RBF kernel, 
    was emphasized. You learned that gamma controls the smoothness of the decision boundary, and through exercises, 
    you practiced finding optimal values using GridSearchCV.

Here's a snippet of code you worked with, demonstrating how to search for the best hyperparameters using GridSearchCV:

# Instantiate an RBF SVM
svm = SVC()

# Instantiate the GridSearchCV object and run the search
parameters = {'C':[0.1, 1, 10], 'gamma':[0.00001, 0.0001, 0.001, 0.01, 0.1]}
searcher = GridSearchCV(svm, parameters)
searcher.fit(X_train, y_train)

# Report the best parameters and the corresponding score
print("Best CV params", searcher.best_params_)





model.support_ # give you access to the "support vector"

## Support Vector
SVM are also linear classifier that use Hinge as loss function (where logistic reg use logistic curve, as loss function)

L2 regularisation by default


Because of the Hinge, the curve is flat after a certain point
--> NO PENALITY in the loss function after this point.

SO if we remove point that goes beyond, it does not change the model.
They are not used to fit the model !!


# IN summary asupport vector is :
Support vector are all the examples, observation that are taking into account !!
(only the one that are in the non flat part of the hinge loss function 
 - close the boundaries
 - miss classifiyed

    Support vector: a training example not in the flat part of the loss diagram
    
    Support vector: an example that is incorrectly classified or close to the boundary

    If an example is not a support vector, removing it has no effect on the model (because his loss is already 0 !!!)

    Regularisation define the wideness of the zone to take into account arround the bouundarie

    Having a small number of support vectors makes kernel SVMs really fast
    --> beacause time increase with observation/example taken into account, so number of support vectors, 
    AND NOT increasing with total observation/example


    SVM maximize the margin :
        margin = distance from observation (support vectors) and the class line
        cutting line for classes is equaly distante from observation of both class



        # ex datacamp
        # Train a linear SVM
        svm = SVC(kernel="linear")
        svm.fit(X,y)
        plot_classifier(X, y, svm, lims=(11,15,0,6))
        
        # Make a new data set keeping only the support vectors
        print("Number of original examples", len(X))
        print("Number of support vectors", len(svm.support_))
        X_small = X[svm.support_]
        y_small = y[svm.support_]
        
        # Train a new SVM using only the support vectors
        svm_small = SVC(kernel="linear")
        svm_small.fit(X_small,y_small)
        plot_classifier(X_small, y_small, svm_small, lims=(11,15,0,6))


        Here, training the model with ALL data or only the support vectors (extracted after fitting)
        give exactly the same results.
        
        

## Kernel SVM
Finding non linear boundaries from Linear model !!!

If we transform the axis (square the value for example)
--> in that new plot, the 2 groups are separable by a line
--> back in the original axis, is creates an Elipse.

'Linear boundaries (in transform axis) can create NON lineare shape in orignial'

# Kernel SVM : allow feature transformation

SVC (gamma = 1,       # gamma = smoothness
     kernel = 'rbf',  #  'rbf' is default = radial basic function
     C=100 ) 
     
kernel = type of transformation of feature (axis)
        rbf = default

Gamma is hyperparameter that define smoothness of boundaries : 
    how tight to the group the boundarie is
    Smaller gamma = smoother
    ex : gamma = 2 cercle the dot --> 100% accuracy on train data but probably very bad for generalisation !! OVERFITTED
    
    
    
    
            # Ex : DATACAMP
            # Instantiate an RBF SVM
            svm = SVC()
            
            # Instantiate the GridSearchCV object and run the search
            parameters = {'gamma':[0.00001, 0.0001, 0.001, 0.01, 0.1]}
            searcher = GridSearchCV(svm, parameters)
            searcher.fit(X,y)
            
            # Report the best parameters
            print("Best CV params", searcher.best_params_)
            Best CV params gamma : 0.001
     

            

            # the same but fine tunning C and Gamma
            # Instantiate an RBF SVM
            svm = SVC()
            
            # Instantiate the GridSearchCV object and run the search
            parameters = {'C':[0.1, 1, 10], 'gamma':[0.00001, 0.0001, 0.001, 0.01, 0.1]}
            searcher = GridSearchCV(svm, parameters)
            searcher.fit(X_train,y_train)
            
            # Report the best parameters and the corresponding score
            print("Best CV params", searcher.best_params_)
            print("Best CV accuracy", searcher.best_score_)
            
            # Report the test accuracy using these best parameters
            print("Test accuracy of best grid search hypers:", searcher.score(X_test, y_test))

            Best CV params {'C': 1, 'gamma': 0.001}
            Best CV accuracy 0.9988826815642458
            Test accuracy of best grid search hypers: 0.9988876529477196
     



## Comparing Logistic Regression and SVM
#Logistic regression:
    - Is a linear classifier
    - Can use with kernels, but slow
    - Outputs meaningful probabilities
    - Can be extended to multi- class
    - All data points affect fit L2 or L1 regularization
         

#Support vector machine (SVM):
    - Is a linear classifier
    - Can use with kernels, and fast
    - Does not naturally output probabilities
    - Can be extended to multi- class
    - Only "support vectors" affect fit
    - Conventionally just L2 regularization



# Logistic regression in sklearn:
linear_model.LogisticRegression()

    #Key hyperparameters in sklearn:
        C #(inverse regularization strength) 
        penalty (type of regularization) 
        multi_class (type of multi-class)

    

# SVM in sklearn:
svm.LinearSVC() # for linear SVM
svm.SVC() # for kernel SVM
     
    # Key hyperparameters in sklearn:
        C #(inverse regularization strength)
        kernel #(type of kernel)
        gamma # apply only to rbf, inverse RBF smoothness)



# Stochastic Gradient Decent Classifier

SGDClassifier : scales well to large datasets

from sklearn.linear_model import SGDClassifier
logreg = SGDClassifier(loss='log_loss') # like logisitic reg
linsvm = SGDClassifier(loss='hinge') # like SVM

SGDClassifier hyperparameter alpha is like 1/C
     

      # Ex DATACAMP
      # We set random_state=0 for reproducibility 
        linear_classifier = SGDClassifier(random_state=0)
        
        # Instantiate the GridSearchCV object and run the search
        parameters = {'alpha':[0.00001, 0.0001, 0.001, 0.01, 0.1, 1], 
                     'loss':['hinge', 'log_loss']}
        searcher = GridSearchCV(linear_classifier, parameters, cv=10)
        searcher.fit(X_train, y_train)
        
        # Report the best parameters and the corresponding score
        print("Best CV params", searcher.best_params_)
        print("Best CV accuracy", searcher.best_score_)
        print("Test accuracy of best grid search hypers:", searcher.score(X_test, y_test))


     






#### Introduction to deep Learning with PyTorch  ----------------------------------------------------
### MY SUMMARY
import torch
import torch.nn as nn


## Tensor Attribute

tensor.shape # shape of the data
tensor.dtype # type of data
tensor.device # on which device it is loaded : CPU / GPU








#### Chapter 1 Introduction to PyTorch, a Deep Learning Library
MAIN DIFF : Hand-crafted features VS raw data...
Traditional machine learning: relies on hand-crafted feature engineering
Deep learning: enables feature learning from raw data

BUT super large dataset to train is required !!!


PyTorch, build on numpy --> userfriendly and used for reseach.




#importing with PyTorch
PyTorch import in Python

import torch PyTorch supports
image data with torchvision 
audio data with torchaudio 
text data with torchtext

## Tensors :
Tensors: the building blocks of networks in PyTorch

#Can be Loaded from list
import torch
lst = [[1, 2, 3], [4, 5, 6]] 
tensor = torch.tensor(lst)

# from NumPy array
np_array = np.array(array)
np_tensor = torch.from_numpy(np_array)

# --> Like NumPy arrays, tensors are multidimensional representations of their elements


## Tensor Attribute

tensor.shape # shape of the data
tensor.dtype # type of data
tensor.device # on which device it is loaded : CPU / GPU


## Operation like numpy array
a = torch.tensor([[1, 1], [2, 2]])
b = torch.tensor([[2, 2], [3, 3]])

#Addition / subtraction / Multiplication element wise
a + b
a - b
a * b


Transposition
Matrix multiplication Concatenation
Most NumPy array operations can be performed on PyTorch tensors





## Creating our first neural network
the goal is to create a neural network or 2 layer : 3 neurones in entry and 2 in output.
We want linear function in between them

import torch.nn as nn




## Create input_tensor with three features
input_tensor = torch.tensor( [[0.3471, 0.4547, -0.2356]])
        # This represent 

# Define our first linear layer
Linear nn are "fully connected" : there is linear 'arrow' function between all neurones from 1 layer to the next
nn.linear # will apply a linear relation between connection of neurones.

linear_layer = nn.Linear(in_features=3,  # 3 neurone in entry
                         out_features=2) # 2 in output

# Pass input through linear layer
output = linear_layer(input_tensor) print(output)
tensor([[-0.2415, -0.1604]]
       
       
       # each nn will have .weight and .bias
       linear_layer.weight
        Parameter containing: 
            tensor([[-0.4799, 0.4996, 0.1123],
                    [-0.0365, -0.1855, 0.0432]],
                   requires_grad=True)
            
       linear_layer.bias
        Parameter containing: 
            tensor([0.0310, 0.1537],
            requires_grad=True)
        
# the real operation : if linear
output = weight@input + bias

'@' dot multiplication =  matrix multiplication + addition


## Stacking layers with nn.Sequential()
 # Create network with three linear layers
model = nn.Sequential( 
    nn.Linear(10, 18), # 1 layer of 10 connected to 18
    nn.Linear(18, 20), # 2 layer of the previous 18 connected to the 20
    nn.Linear(20, 5)   # 3 layer of the previous 20 connected to output 5
)

There is input 10, 2 hiden layers 18 - 20 and output  5

            # Running the model
            print(input_tensor)
            tensor([[-0.0014, 0.4038, 1.0305, 0.7521, 0.7489, -0.3968, 0.0113, -1.3844, 0.8705, -0.9743]])
            
            # Pass input_tensor to model to obtain output
            output_tensor = model(input_tensor) 
            
            print(output_tensor)
            tensor([[-0.0254, -0.0673, 0.0763,0.0008, 0.2561]], grad_fn=<AddmmBackward0>)


#### Chapter 2 Training Our First Neural Network with PyTorch
#### Chapter 3 Neural Network Architecture and Hyperparameters
#### Chapter 4 Evaluating and Improving Models




     




