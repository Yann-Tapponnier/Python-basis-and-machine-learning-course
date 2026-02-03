#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jan  2 19:04:31 2023

@author: Yann Tapponnier
"""

#### Short cuts ##### 
run line = fn + F9
[ ] = alt + shift + 5
{ } = alt + 5



#### General tips and tricks
can sep 2 command on the same line by    ;
range(start_int, stop_int) #by default starts a 0 and generate a seq of int that stop à stop_int
    range(6) #gives 0,1,2,3,4,5


  ####f-string:
      #An f-string is created by prefixing a string with the letter f or F and enclosing the expressions inside {} within the string.
      name = "Alice"
      age = 30
      print( f"Hello, my name is {name} and I am {age} years old.")
                
        #You can use a print() statement with an f-string to output the feature and the performance, for example, 
        print(f"F1-score for {feature}: {feature_performance}")    







#### Summary / to keep in mind ###
conda install package_name
pip intall package_name #(if working in python)

import package_name
conda import pakage_name.subpackage
from package_name import function

import numpy as np
import pandas as pd

np_array : COERCION TRUE --> 1 and FALSE --> 0

type() --> give the type of the variable
np.2d.shape = give the number of row/col


#pandas dataframe
df.shape #(rows,columns)
df.index #Describe index
df.columns #Describe DataFrame columns
df.info() #Info on DataFrame
df.head() # print 5 firsts lines

df.count() #Number of non-NA values
df.name.unique() # works on pd series returns the unique entry of a table // nice to do it on a column and get the length with len
df.["col_name1", "col_name2"].value # Returns the values in a numpy Array of the selected columns
df.drop("col_name1", axis = 1).value # returns the values in a numpy array EXCEPT the columns (axis = 1 ) that you have dropped (deleted)
df.describe()# Returns ALL basic stats (count, mean, median, std quartiles, etc...)
 
#basic operation on dataframe
df.sum() #Sum of values
df.cumsum() #Cummulative sum of values
df.min()/df.max() #Minimum/maximum values
df.idxmin()/df.idxmax() #Minimum/Maximum index value
df.describe() #Summary statistics
df.mean() #Mean of values
df.median() #Median of values

np.arrange (start, stop, step) # generate list from start to stop by the step
np.linspace (start, stop , nb_step) # generate equivalently spaced number list

np.where (df['col'] == 'name', remplace by blabla, blibli) 
    # Convert genre to a binary feature
    music_df["genre"] = np.where(music_df["genre"] == "Rock", 1, 0) # np.where : where genre is Rock write 1 instead, otherwise write 0

#Subseting
 using [[ ]]  double brakets  or Single []
     # single [] gives and pandas.series as an outpout , like a list --> required to subset
     # double [[]] gives a regular dataframe as an output
     
   #colum subseting as pandas Series
     pd_df.col_name # as pd.series
     pd_df['col_name']
     pd_df.loc[:, 'col_name'] 
     pd_df.iloc[:, 2]
     
     # as df
     pd_df[['col_name', 'col_name2']] # Select) the col name directly !!!!!!!
     pd_df.loc[: , ['col_name']]
     pd.df.iloc[: , [1]]
     
   # row as series
       pd_df[1:4] # select row index 1 to 3 : row 2 to 4
       pd_df
       
   # Ultimate loc iloc
       pd_df.loc[["lab_row"] , ['col_name']]
 
# Import saving document
    #Save
    df_name.to_csv('df_output_name.csv', index=False  )
    #Save to somewhere
    df_name.to_csv('/Users/yanntapponnier/Desktop/df_output_name.csv', index=False  )


cars.columns
a = cars['country']
b = cars[['country']]
c = cars.country



other :
    import pickle
# Load the .pkl file
with open('filename.pkl', 'rb') as f:
    loaded_object = pickle.load(f)


#### Datacamp Introduction to Python -------------------------------------------------------
    #### Chapter 1 ATTRIBUTE VS METHODS
    np_array.shape # is an ATRIBUTE and have NOT brackets
    list1.count("b") # is an METHODS of list and HAVE brackets

            Substraction
            np_array [row_index , col_index]
            
            np_positions == "GK" # give back True /False list
            np_positions != "GK"    # Can be use to subset
            
            aa = np_name[ np_positions == "GK"]
            OR
            GK_index = list_name.index("GK")
            aa = np_name[GK_index]


    my_dict = {
       "key1":"value1",
       "key2":"value2",
    }



#### Basic Calculation ####
+ - / *
** --> Exponation
% Modulo: %. returns the remainder --> ex: 18 % 7 = 4.

##### Variable and type ###

type() --> give the type of the variable
    int : interger
    float: is a Real Number with integer and decimal part
    bool: True or False
    str: String


    print(a+b+"daaa") --> #--> Pythonis too cool !!daaa NO SPACE !!
    print (a,b , "daaa", sep=' ') #--> Python is too cool !! daaa

to print both text and number you need to covert the number in str.
print (a,b , "daaa" , str(year))
print("I said " + "Hey "*2 + "Hey!")

you can  convert :string into numbers
pi = "3.141617" # type = str
Pi = float(pi) #I made it a float number from a string !!!

#### Chapter 2 Python List ###
equivalent to list in R

list1 = [5 , 4, 7]
list2 = ["a" , "b" , "c"]
lists = [list1 , list2] --> # it is a list of list !!!

    #### Slicing List ###
    List1[included,excluded] #the start index is included and the end index is excluded
    list1[0] # INDEX start at 0
    list1[-1] # start backward from the end (-1 beeing the last one)
    list1[0:2] # from 0 included to 2 EXCLUDED !!! output : 2 elements
    list1[2:] or [:4] # from 2 to the end // from the begining to 4 excluded
    list1[:] #all of it
    
    lists[1][-1] # in list of list you can reslice in the selected list.
    
    #### List manipulation
    Modifying  : list1[2] = new_entry # remplace the 3rd number of the list (second index).
    Adding : list1 + [8,10, 12] # add thing at the end of the list
    deliting = del(list1[2]) # delete element index 2 (element 3) 
    
    Copying list !!!!! DIFFERENT FROM R !!! 
    x = ["a" ,"b", "c"]
    y = x # include x into y....
    # modifiting y is also modifiying x !!!
    
    #creating a copy requires :
    z = list(x)  
    z = x [:]
    # here z is a independant copy of X !!!



#### Chapter 3 Fonctions ####
max()
min()
round(number , how many decimal you want) # default = 0 decimal
pow(base, exponation) #power of : do base**exponation // Have a 3rd argument : %modulo

help() or ? #before a function() ex : help(round) --> give info on round
len() #length
sorted(..., key= , reverse = F) # ascending #Key = CUSTOMIZED ORDER #reverse = T Descending order


    #### Methods ####
    METHODS IS FUNCTIONS THAT BELONG TO OBJECTS
    Methods are called by adding name_of_object .method
    list1.index("a") --> 0 # return the index of the entry 
    list1.count("b") # returns the number of time there is my entry
    
    str Methods
    string_name.capatilized() --> #capitalized the firts letter
    string_name.remplace("a", "b") --> #remplace the "a" in str by "b"
    
    .index work on list and str
    .remplace only on str
    name_str.upper() --> # UPPERCASE
    name_str.count("str_u_want_to_count") # count the number of time you found your selection 
    append()# that adds an element to the list it is called on
    remove() #that removes the first element of a list that matches the input
    reverse() # that reverses the order of the elements in the list it is called on.
        
        ### examples
            # Create list areas
            areas = [11.25, 18.0, 20.0, 10.75, 9.50]
    
            # Print out the index of the element 20.0
            print(areas.index(20.0)) --> # 2
    
            # Print out how often 9.50 appears in areas
            print(areas.count(9.50)) --> # 1
    
    
    #### Packages
    import name_of_package
    import name_of_package as custom_short_name
    refert to function as : name_of_the_package.function
    
    from name_of_package import name_of_function --> # import only a function of the package
    
    from scipy.linalg import inv as my_inv # import the function inv(), which is in the linalg subpackage of the scipy package.
    
   
    
#### Chapter 4 NumPy ####
https://numpy.org/doc/stable/reference/generated/numpy.concatenate.html
# summary

a.shape # dimension of array
len(a)
b.ndim #Number of array dimensions
e.size #Number of array elements
b.dtype #Data type of array elements
b.dtype.name #Name of data type
b.astype(int) #Convert an array to a different type


#Operation on numpy array
a.concatenate # Concatenate function that preserves input masks.
array_split #Split an array into multiple sub-arrays of equal or near-equal size.
split #Split array into a list of multiple sub-arrays of equal size.
hsplit # Split array into multiple sub-arrays horizontally (column wise).
vsplit # Split array into multiple sub-arrays vertically (row wise).
dsplit # Split array into multiple sub-arrays along the 3rd axis (depth).
stack #Stack a sequence of arrays along a new axis.
block #Assemble arrays from blocks.
hstack #Stack arrays in sequence horizontally (column wise).
vstack #Stack arrays in sequence vertically (row wise).
dstack #Stack arrays in sequence depth wise (along third dimension).
column_stack # Stack 1-D arrays as columns into a 2-D array.

np.transpose() # flip the table --> transpose col and row

# Reshape explained
np.reshape(n_row,n_col) # reshape the np.array in a table with whatever number of col and row compatible to inital table
    ex : np.shape = (6,1) can become (3,2) (2,3) (1,6) 
    so reshape(-1,1) transform a (1,6) or (6,) to (6,1) / # (6,) beeing a flat 1D np

    # ex : Reshape to a column vector
        # Original 1D array
        array = np.array([1, 2, 3, 4, 5, 6])
        # Reshape to a column vector
        reshaped_array = array.reshape(-1, 1)


Numeric Python
--> Intéret: on ne peut pas faire d'opération sur des listes !
    heigt / weight**2 does NOT work if they are 2 lists
    BUT it automatically work if it is 2 numpy array and will do it for each number !

#to install numpy : 
    pip3 install numpy
    conda install numpy #if in anaconda
to call it :
    numpy.array([1,2,3])
    import numpy as np # then refer to it as np
    Ex : 
        np_heights = np.array([1.54,1.65,1.87])
        np_weights = np.array([64,80,94])
        BMI_total = np_weights/np_heights**2
        print(BMI_total)             
        

# 
allow calculation throught arrays : Numpy Arra
np.array are a type of number having its own method
np.array are list that you can execute calculation element by element.
like np.height * np.weight --> do multiply each number of a list by a number of the other list 1 by 1.
Only work with np.array and not with list...

ATTENTION : 
    python.list + python_list = twice the entry added after each other.
        python_list + python_list --> 1,2,3,1,2,3
    np.array + np.array = add the numbers inside  
        python_list=[1,2,3] ; numpy_array = np_array([1,2,3])

## BE CAREFUL OF TYPE COERCION
YOU CANNOT HAVE MULTIPLE TYPE() IN AN NP_ARRAY.
if multiple type in the np.array --> it will transforme the bool and string in string for ex...:
    bool + int --> Bool coerced in int : TRUE --> 1 and FALSE --> 0
Operator have DIFFERENT effect on python array and numpy.array
         
     
     # Subseting identical from numpy array and python list 
     To subset both regular Python lists and numpy arrays, you can use square brackets:

        x = [4 , 9 , 6, 3, 1]
        x[1] #--> 9
        import numpy as np
        y = np.array(x)
        y[1] #9
        
        For numpy specifically, you can also use boolean numpy arrays:
        high = y > 5 # high = [False  True  True False False]
        y[high] 

     
     ex : BMI = np.weight/height**2
         # to subset the array like R
         BMI >23 --> give boolean : true,false,false,true
         so you can subset it directly :
         BMI[BMI>23]    

        ### SUBSETING
            # Print out the weight at index 50
                print(np_weight_lb[50])
            
            # Print out sub-array of np_height_in: index 100 up to and including index 110
                print(np_height_in[100:111])
                
                
                
 #### 2D numpy array
 numpy.ndarray = n dimension array 
 ATTENTION still only 1 type --> other are coerced
 
 np.2d.shape = give the number of row/col
 
 np.2d is an array (table)
 np.2d [n index row , n index col]
 np.2d [0][2]  # it select the first row then the element 3 (having index 2)
 np.2d [0 , 2]  #= idem as R
 np.2d [0 , 2:] # 1st row from  2 to the end col
 np.2d [: , 2: ] # all row / all col after 3rd
 

        #Calcuation on nd array
         ex : # Import numpy package
                import numpy as np
                np_mat = np.array([[1, 2],
                                   [3, 4],
                                   [5, 6]]) # array of 3 row 2 col
                np_mat * 2                  # multiply each number by 2 (as it is a simgle value)
                np_mat + np.array([10, 5])  # Add 10, 5 to each row (as it have 2 col)
                np_mat + np.array([[10],    # Add 10, 5, 0 to each col (as it have 3 row)
                                    [5],
                                    [0]])
                np_mat + np_mat             # Add each value of each cell (as it have the same number of row and col)
 
#### Numpy Basic statistics
np.mean(np_name[:, 1]) # mean of 
np.median(np_name[:, 0])
np.std(np_name[:, 0])

np.sort()
np.sum()

np.corrcoef(np_name[:, 1], np_name[:, 0]) # calculate correlation between 2 cols here
np.random.normal() # Mean , SD , n Sample) , n decimal rounded


#Generating random data :
    height = np.round(np.random.normal(1.75, 0.20, 5000), 2) # Mean , SD , n Sample) , n decimal rounded
    weight = np.round(np.random.normal(60.32, 15, 5000), 2)
    np_city = np.column_stack((height, weight)) 
 

     # exercice :
        # Print mean height (first column)
        avg = np.mean(np_baseball[:,0])
        print("Average: " + str(avg))
        
        
np_positions == "GK" # give back True /False list for beeing goal Keeper
np_positions != "GK"    # Can be use to subset
gk_heights = np_heights[np_positions == 'GK']



#### Datacamp python Intermediate cours  -------------------------------------------------
#### Chapter 1 Matplotlib - pyplot 
# works better with numpy array

# reminder of different plots
plt.show() # to actually plot the graph
plt.clf() # to clean the data of the ongoin plot and beeing able to plot another one.
 
plt.plot() # line plot
plt.scatter () # scatter plot

#Axis Adaptation
plt.xscale('log') # x axis in log scale 


  # plot
    import matplotlib.pyplot as plt
    plt.plot(x,y)
    plt.show() # to show
    plt.clf() # 
    
    plt.scatter(x,y, 
                 s=dat_size,  # s argument stands for SIZE. allow to plot the size of the dot according ot a variable (ex : population)
                 c = col      # c : for color
                 alpha = 0.8) # opacité between 0 and 1
    
    #Axis Adaptation
    plt.xscale('log') # x axis in log scale 

     # Histogramm
    To explore the data / to see the distribution
    
    plt.hist(x, #x  is the data to plot
             bins= n) # Bins is the lenght of the division of your axis (the widness of the bar 
                        #ex :10 bins on percentage means 10 histrogramm of 10%)
                        #By default = 10
    
    # customization
    plt.xlabel('blabla')
    plt.ylabel()
    plt.title()
    
    plt.yticks([n0,n1,n2,n3....nn], # value of Y axis / from n to nn
               [a,b,c,d,e,...,x])  # LABEL of Y value / giving a second list of the same lenght transform it as labels
    
            ex : # Definition of tick_val and tick_lab
                    tick_val = [1000, 10000, 100000]
                    tick_lab = ['1k', '10k', '100k']
                    
                    # Adapt the ticks on the x-axis
                    plt.xticks(tick_val,
                                tick_lab)
    plt.text() # add text on the graph at the right place if it correspond to something !
    plt.grid(True) # add grid on the graph
            

#### Chapter 2 Dictionnaries part1 
### list VS dictionary
both select/remove/add with []
List --> indexed by rank value
dictionnary --> indexed by unique key name
    # the point of a dictionnary is to retreive a VALUE by a unique KEY
  
  #Entry should be unique 
    my_dict = {
        "key1":"value1",
        "key2":"value2"
    }
    
    my_dict["key1"] # ---> Will give the value1 as an output
    'key1' in my_dict # --> will answer true or false !
    
    my_dict.key() # It will return the list of "key entry
      #exemple
        continents = {
            'Asia':'red',
            'Europe':'green',
            'Africa':'blue',
            'Americas':'yellow',
            'Oceania':'black'
        }
        
        continents.keys() # It will return the list of "key" entry
        
    ### opération on Dictionnaries
        #adding and deleting entry
            continents["antartica"] = 'white'
            continents ["antartica"] = "orange" #keeps the last entry because each key is unique
            "antartica" in continents # --> gives True if it exist
            del(continents["antartica"])
        
    # Dictionary of dictionaries
        europe = { 'spain': { 'capital':'madrid', 'population':46.77 },
                   'france': { 'capital':'paris', 'population':66.03 },
                   'germany': { 'capital':'berlin', 'population':80.62 },
                   'norway': { 'capital':'oslo', 'population':5.084 } }
        
        # Print out the capital of France
        europe['france']['capital']
        
        # Create sub-dictionary data
        italy ={'capital':'rome', 'population':59.83}
        
        # Add data to europe under key 'italy'
        europe['italy'] = italy
        
        # Print europe
        print (europe)


#### Pandas part 1 
Pandas is built on NumPy to handle dataframe - containing different types of data
each row is observation
each col is variable

we can construct it from dictionnary and transform it as panday df but ineficient !
df_name = pd.DataFrame(my_dict)
    df_name.index = row_label_list #add row labels

                    #ex :
                        # Pre-defined lists
                        names = ['United States', 'Australia', 'Japan', 'India', 'Russia', 'Morocco', 'Egypt']
                        dr =  [True, False, False, False, True, True, True]
                        cpc = [809, 731, 588, 18, 200, 70, 45]
                        
                        # Import pandas as pd
                        import pandas as pd
                        
                        # Create dictionary my_dict with three key:value pairs: my_dict
                        my_dict ={
                                'county' : names,
                                'drives_rigth' : dr,
                                'cars_per_cap': cpc
                        }
                        
                        # Build a DataFrame cars from my_dict: cars
                        cars = pd.DataFrame(my_dict)
                        
                        # Print cars
                        print(cars)
            #add row labels
            df_name.index = row_label_list
            df_name.columns = col_lable_list

    ###Import CSV
    df_name = pd.read_csv("..." , index_col = n) # n is the col containing the row labels 


    #### Select and subsect in dataframe ---
        #index and select in pd DataFrame
            using [[ ]]  double brakets 
                # single [] gives and pandas.series as an outpout , like a list
                # double [[]] gives a regular dataframe as an output
            pd_df[['col_name', 'col_name2']] # Select) the col name directly !!!!!!!
            pd_df[1:4] # select row index 1 to 3 : row 2 to 4
    
        ### loc and iloc
            loc : label based
            iloc : index based
                pd_df.loc [['row1','row2'], ["col1","col2"]] # row 1 et 2 / col 1 et 2
                pd_df.loc [['row1','row2']] # row 1 et 2 / All col
                pd_df.loc [:,["col1","col2"]] # All row / col 2 et 2
            
                pd_df.iloc[[1,2]] #row index 1 et 2 / all col
                pd_df.iloc[[1,2],[1,2]] #row index 1 et 2 / col 1 et 2
                pd_df.iloc [:,[1,2]] # All row / col 2 et 2
    
             #exemple : 
                # Import cars data
                import pandas as pd
                cars = pd.read_csv('cars.csv', sep=";", index_col = 0)
                
                # Print out drives_right column as Series
                print(cars.loc[:,'drives_right'])
                print(cars.columns) # index 2
                print(cars.iloc[:, 2])
                
                # Print out drives_right column as DataFrame
                print(cars.loc[:, ['drives_right']])
                print(cars.iloc[:, [2]])
                
                # Print out cars_per_cap and drives_right as DataFrame
                print(cars.loc[:, ['cars_per_cap',"drives_right"]])


#### Chapter 3 : Comparison operator
        Comparison operator are operator that compare 2 value and generate a boolean as an output --> True or False
        
        < # Strictly inferior
        > # Strictly superior
        <= # inferior
        >= # superior
        == # Equal
        != # Different
        
        Keep in mind that :
            "Blabla" != "blabla" # String are CASE sensitive
            True == 1
            False == 0
            'blabla' < "clacla" # it compare the letter as alphabetical order

        When asking : name_array < 23 --> in reallity it create a array of the same size and compare each entry 1 by 1 
        --> output is an array of Bool that you use as index to subset the array !!!
        # --> ex:
                my _house[my_house <= your_house)]

            #ex : 
                import numpy as np
                    my_house = np.array([18.0, 20.0, 10.75, 9.50])
                    your_house = np.array([14.0, 24.0, 14.25, 9.0])
                    
                    # my_house greater than or equal to 18
                    print(my_house >= 18)
                    
                    # my_house less than your_house
                    print(my_house <= your_house)



        #### Boolean Operators
        and #intersection (both need to be True to give True as an output)
        or #union
        not # exception
        
        #if you want to use it on np_array you need to use logical_
        np.logical_and(bmi>23 , bmi<25)
        np.logical_or()
        np.logical_not()
        
        
        
        
        ### if else elif
        if condition : #if confition is True --> do expression AND STOPS THERE !!!
            expression
        elif condition2 : # if confitoin1 is False it check condition2 and do expression2 if it is True
            expression2
        else :
            expression3 # if both condition 1 and 2 are False it do expression 3
            
            # ex : 
                x = 5
               if x % 2 == 0 : # x modulo 2, modulo gives the rest of the division
                print("x est pair")
        
        else # if condition is False do else
        
            # ex : 
                x = 5
               
                if x % 2 == 0 : 
                    print("x est pair")
            
                else : 
                    print("x est impair")
           
            # ex
            x = 7
          if x % 2 == 0 : 
              print("x est pair")
              
          elif x % 3 == 0 :
              print ('x est divisible par 3')
              
          else : 
              print("n'est pas divisible par 2 ou 3")          
        
        
            #ex : 
                area = 10.0
                    if(area < 9) :
                        print("small")
                    elif(area < 12) :
                        print("medium")
                    else :
                        print("large")

        #### Filtering Pandas dataframe (subest dataframe using boolean)
            import pandas as pd
            cars = pd.read_csv('cars.csv', index_col = 0, sep= ";")
            print(cars)
            
            df_name = pd_df [ pd_df['observation_to_select_name'] >= 4] #boolean can be different as well as the cut off value
            
                #ex :
                    # Import cars data
                    import pandas as pd
                    cars = pd.read_csv('cars.csv', sep=";", index_col = 0)
                    
                    # Extract drives_right column as Series: dr
                    dr = cars['drives_right'] == True
                            #NOTE : if you use [[]] it generate a pandas dataframe and you CANNOT use it to subset !
                            # Using [ ] the output is a pandas serie that can be used to subset
                        
                    # Use dr to subset cars: sel
                    sel = cars[dr]
                    
                    #Or directly in one line
                    sel = cars[cars['drives_right'] == True ]
                    
                    # Print sel
                    print(sel)
                
                # other example 
                    import numpy as np
                    
                    # Create medium: observations with cars_per_cap between 100 and 500
                    cpc = cars ["cars_per_cap"] 
                    between = np.logical_and ( cpc >=100 , cpc <=500)
                    medium = cars[between]
                    
                    # Or in 1 line
                        medium = cars [logical_and ( cars ["cars_per_cap"] >=100 , cars ["cars_per_cap"] <=500)]
                    
                    print(medium)

#### Chapter 4 loops 
    #### While loops
    while condition : 
        expression
     
        # ex  
            x = 1
            while x < 4 :
                print(x)
                x = x + 1
             
        # Code the while loop
        offset = 8
            while offset !=0 :
                print('correcting...')
                offset = offset -1
                print (offset)
                
        # Initialize offset
        offset = -6
        
        # Code the while loop
        while offset != 0 :
            print("correcting...") # do not forget the 4 space of the "expression" 
            if offset > 0 :
              offset = offset-1
            else : 
              offset = offset +1   
            print(offset)
            
            
    #### For loops 
    for var in seq : 
        expression # "for each variable in the sequence : execute "expression"
        
        #ex : 
            fam = [1.73, 1.68, 1.71, 1.89]
            for height in fam : 
                print(height) # do not forget the 4 space of the "expression"
                # here you name height but it could have been blabla....
                # Python undestand that it is the var composing the seq, here each var of the list.
        
        #ENUMARATE()
         enumerate(seq) # allow to interogate multiple var in the seq
        for var1, var2, enumerate (seq) : # for each var1 and var2 in the seq 
            expression

            fam = [1.73, 1.68, 1.71, 1.89]
            for index, height in enumerate(fam) :
                print("person " + str(index) + ": " + str(height))
            
                # ex : areas list
                areas = [11.25, 18.0, 20.0, 10.75, 9.50]
                
                # Change for loop to use enumerate() and update print()
                for index , area in enumerate (areas) : # for a list the ORDER you call var is important, the st will be the index what ever the name is 
                      print( "room " + str(index+1) + ":" + str(area)) # #and the second will be the actuall data / because the list contains only that !
                                                                         # index+1 because index starts at 0 hahahah !!!
        
        
        
        # ACCESS TO EACH ELEMENT OF LIST OF LIST
            house = [["hallway", 11.25],  # house is list of list
             ["kitchen", 18.0], 
             ["living room", 20.0], 
             ["bedroom", 10.75], 
             ["bathroom", 9.50]]
             
            # Build a for loop from scratch
            for room in house : # Here 1 element of house gives you ["hallway", 11.25]
                print( 'the ' + str(room[0]) + ' is ' + str(room[1])) # you access it by calling only a part of it : room[0]
        
        
       
       
      ### LOOPS on data structures part 1 
       # Dictionnaries 
           for key, value in my_dict.items() :  # the name key and val does not matter BUT the ORDER is critical, the 1st get the KEY and the 2nd returns the VALUE
                   print(key + '......' + str(value))
        # Numpy Arrays
           #1D
           for x in my_np_array : #Does it for each value 
           for val in np.nditer(my_np_array) : #Does it for each cell value of n dimintion // nditer = "n" "dimention" iteration
        
        
        #be carefull : Dictionnaries requires a .method and numpy arrays a function ()
        
        BE CAREFULL the ORDER is CRUTIAL !!
        ## for a list enumarates() 1st is index, 2nd is value 
        ## for a dictionnaries .items() 1st get the KEY and 2nd returns the VALUE
        ## for a np.array np.nditer() returns all variables
        
            #Ex :                
                # For loop over np_height  1Dimension
                for height in np_height :
                    print( str(height) + ' inches')
                
                # For loop over np_baseball 2Dimension
                for x in np.nditer(np_baseball) :
                    print(x)
        
        
        ### LOOPS on data structures part 2 DATAFRAMES--------
         for loop + iterrows() : #gives label, row content
         apply() #does the same !
        
        # pandas DATAFRAME and .iterrows() method
          for lab, row in brics.iterrows() : # the method .iterrows reports to 1st row labels, 2nd row content
                  exression...               # at each iteration it generates a panda serie (lab + row content)
        
        
          for lab, row in brics.iterrows() :
                 print(row['col_name']) # report each cell value of an variable (column) 
        
            #ex : 
            for lab, row in cars.iterrows() : #
                print(str(lab) + ": " + str(row['cars_per_cap'])) # report the row label + 1 col value = 1 variable = "cars_per_cap"
                # output is US: 806 RUS:200 
        
            # Hugo showed you how to add the length of the country names of the brics DataFrame in a new column:
            for lab, row in brics.iterrows() :
                brics.loc[lab, "name_length"] = len(row["country"])
            # Adding a new column with COUNTRY name in capitale using method .upper()   
            # Code for loop that adds COUNTRY column
                for lab, row in cars.iterrows() :
                    cars.loc[lab, 'COUNTRY'] = str.upper(row['country'])
                    # cars.loc['COUNTRY'] = str.upper(row['country']) #print a new row with COUNTRY in capitales
                    # cars.loc[:, 'COUNTRY'] = str.upper(row['country']) # print a new col with 1 COUNTRY name that changes at each iteration --> you end up with EGYPT the last name of the array
        
        # .apply method : equivalent to for + iterrows()
         .apply (function_name)
            #ex : Create a new col 'name_length" and full it for each lab the length of the country_name you can find in var 'country'
                for lab, row in brics.iterrows() :
                    brics.loc[lab, "name_length"] = len(row["country"])
                
                brics["name_length"] = brics["country"].apply(len) # Create a new col 'name_length" and full it excountry name after apply len function (output is lenght of the entry)
        
            #ex : 
                for lab, row in cars.iterrows() :
                    cars.loc[lab, "COUNTRY"] = row["country"].upper()
                
                cars["COUNTRY"] = cars['country'] .apply(str.upper)
            
        
#### Chapter 5 Random numbers
np.random.seed(123) # choose a seed to ensure reproducibility
np.random.rand() # by default generat a float between 0 and 1
    # pseudo random number generator because it start with a seed and generate the number from mathematical formula
    #  if you choose the seed it will always be the same random number afer !!
np.random.randint(min_int_included, max_int_excluded)
    np.random.randint(4,8) # can generate 4,5,6,7. 8 is excluded
    
    #Ex : simulation of throwing a dice Twice
            import numpy as np
            np.random.seed(123) # because of the seed the 1st throw will always be 6
            
            # Use randint() to simulate a dice
            print(np.random.randint(1,7))
            
            # Use randint() again
            print(np.random.randint(1,7))


    ### Random walk 
     it the record of the many iteration of and random generator
     .append() #use append to register the result of each new dice throw 
     list_name.append(result_of_the_dice)
     
         ### does not goes below zero
         max(arg1,arg2) #return the biggest of the 2
             step = max(0,step) #if step goes bellow O it return ther other 0, if bigger it returns step
             
             
             
    ### Distribution 
    the point here is to gather the final "step" we reach after 100 dice through 
    --> we need to simulate it 10 000 time and plot the result to determin how many time we have reached the step 60 = Last floor of the empire state bulding
    
    # Here we want to plot the progress among the step of 5 parallele random_walk of 100 dice throw.
        import numpy as np
        import matplotlib.pyplot as plt
        np.random.seed(123)
        
        # initialize and populate all_walks
        all_walks = []
        for i in range(5) : # repetition of 5 paralelle time 100 dice trhow
            random_walk = [0]
            for x in range(100) :
                step = random_walk[-1]
                dice = np.random.randint(1,7)
                if dice <= 2:
                    step = max(0, step - 1)
                elif dice <= 5:
                    step = step + 1
                else:
                    step = step + np.random.randint(1,7)
                random_walk.append(step)
            all_walks.append(random_walk) # appending the 5 parallele random_walk
        
        # Convert all_walks to NumPy array: np_aw
        np_aw = np.array(all_walks) # transforming in np_array to transpose it later
        
        # Plot np_aw and show
        plt.plot(np_aw)
        np_aw.shape # (5,101) 5row and 101 col
        
        # Clear the figure
        plt.clf()
        
        # Transpose np_aw: np_aw_t
        np_aw_t = np.transpose(np_aw)
        
        # Plot np_aw_t and show
        plt.plot(np_aw_t)
        plt.show()
            


 ######### What are the odds that you'll reach 60 steps high on the Empire State Building?
     # Create and plot np_aw_t
         np_aw_t = np.transpose(np.array(all_walks))

        # Select last row from np_aw_t: ends
        ends = np_aw_t[-1,:]
        
        # Plot histogram of ends, display plot
        plt.hist(ends)
        plt.show()
        
        
      #how many time on the 500 iteration we reached the 60floor
      win = ends[ends >= 60] 
      len(win) # 392
      
      #calculating the %
      succes_chances = (len(win) /500) *100

      print(succes_chances) # 60.8%


### Final simulation to answer the initial question    
# What are the odds that you'll reach 60 steps high on the Empire State Building?
    np.random.seed(123)    
    all_walks = []
    for i in range(500) :
        random_walk = [0]
        for x in range(100) :
            step = random_walk[-1]
            dice = np.random.randint(1,7)
            if dice <= 2:
                step = max(0, step - 1)
            elif dice <= 5:
                step = step + 1
            else:
                step = step + np.random.randint(1,7)
    
            # Implement clumsiness
            if np.random.rand() <= 0.005 :
                step = 0
    
            random_walk.append(step)
        all_walks.append(random_walk)
    
    # Create and plot np_aw_t
    np_aw_t = np.transpose(np.array(all_walks))
    plt.plot(np_aw_t)
    plt.show()      
    
    # Select last row from np_aw_t: ends
    ends = np_aw_t[-1,:]
    
    
    # Plot histogram of ends, display plot
    plt.clf()
    plt.hist(ends)
    plt.show()     
    
    #how many time on the 500 iteration we reached the 60floor
    win = ends[ends >= 60] 
    len(win) # 392
    
    #calculating the %
    succes_chances = (len(win) /500) *100

    print(succes_chances) # 78.4%


#### Datacamp project netflix short movies -------------------------------------------
**Netflix**! What started in 1997 as a DVD rental service has since exploded into one of the largest entertainment and media companies.

Given the large number of movies and series available on the platform, it is a perfect opportunity to flex your exploratory data analysis skills and dive into the entertainment industry. 
Our friend has also been brushing up on their Python skills and has taken a first crack at a CSV file containing Netflix data. They believe that the average duration of movies has been declining. 
Using your friends initial research, you'll delve into the Netflix data to see if you can determine whether movie lengths are actually getting shorter and explain some of the contributing factors, if any.

You have been supplied with the dataset `netflix_data.csv` , along with the following table detailing the column names and descriptions. 
This data does contain null values and some outliers, but handling these is out of scope for the project. Feel free to experiment after submitting!

## The data
### **netflix_data.csv**
| Column | Description |
|--------|-------------|
| `show_id` | The ID of the show |
| `type` | Type of show | 
| `title` | Title of the show |
| `director` | Director of the show |
| `cast` | Cast of the show |
| `country` | Country of origin |
| `date_added` | Date added to Netflix |
| `release_year` | Year of Netflix release |
| `duration` | Duration of the show in minutes |
| `description` | Description of the show |
| `genre` | Show genre |




# Importing pandas and matplotlib

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Start coding!
netflix_df = pd.read_csv('/Users/yanntapponnier/MEGA/Bio Informatics/Python/Cours/Datacamp/Netflix bootcamp/netflix_data.csv') 
# print(netflix_df.head())

# removing TV show
netflix_type = netflix_df['type'] # [] single to extract it as pandas serie because unique works only on serie not on DF
#print(netflix_type.unique()) # "TV Show" "Movie" : aim to see what to remove

#netflix_subset
boolean = netflix_df['type'] == 'Movie'
# print(boolean.head())

#actually subseting
netflix_subset = netflix_df[boolean]
# print(netflix_subset.loc[:, :'type'].head()) #double check with a .head after a loc and a [:,'type'] selection

# reducing column
netflix_movies = netflix_subset[["title", "country", "genre", "release_year", "duration"]] #[[]] to extract a pd_df
#print(netflix_movies.head())
#print(netflix_movies.shape) #5377 observation

#extracting short movies <60min
short_movies = netflix_movies[netflix_movies['duration'] < 60] #I use the boolean with [] single to obtain a pd.series to of boolean to subset the netflix_movie dataframe.
#print(short_movies.head())
#print(short_movies.shape) #(420, 5) observation

# assigning color to each catergories for futur representation
colors = [] # creating an empty list to .append()
for label , row in netflix_movies.iterrows(): # iterrows needs row_label + row_content --> then you ask for each row content the boolean you want !! here row['genre'] works because it have been splited in series you do not need to ask for a column 
    if row['genre'] == "Children":
        colors.append("blue") 
        
    elif row ['genre'] == 'Documentaries':
        colors.append("green")
        
    elif row ['genre'] == 'Stand-Up':
        colors.append("grey")
    
    else:
        colors.append("red")

print(len(colors))
        
# print(colors[:10])

# ploting the genre to see its influance on duration
x= netflix_movies[ "release_year"]
y= netflix_movies["duration"]

fig = plt.figure(figsize= (12,8))

plt.scatter(x,y, 
                 c = colors)     # c : for color
plt.xlabel('Release year')
plt.ylabel("Duration (min)")
plt.title("Movie Duration by Year of Release")
plt.show()

answer = 'no'






#### datacamp python data science toolbox part 1 -----------------------------------------
#### Chapter 1 user defined functions
  #starts with "def" and ends with "return"
def function_name (var1, var2) :
    """ "docstrings describe what the function does"""
    output = var1**var2
    return output
    
    
    

    Parameters
    ----------
    var1 : int
    var2 : int

    Returns
    -------
    int of Var1 to the power of var2 results.


     
a= function_name(2,2)
        

BE CAREFULL
print() # retruns a NOTYPE
return # returns a value of the type of your data.

# Define shout with the parameter, word
def shout(word):
    """Return a string with three exclamation marks"""
    # Concatenate the strings: shout_word
    shout_word = str(word) + '!!!'

    # Replace print with return
    return  shout_word # return all to return a value

# Pass 'congratulations' to shout: yell
yell = shout('congratulation')

# Print yell
print(yell)


## TUPLES
#like list but define with () instead of []
#order are not mutable = meaning not modifiable after creation
 
    #ex : TUPLES
        even_number = (2,4,6)
        even_number[0] = 3 # FAILLED !!! not possible
        
        # LIST
        even_number = [2,4,6]
        even_number[0] = 3 # work, it have been modifyed
        


# Define shout with parameters word1 and word2
def shout(word1,word2):
    """Concatenate strings with three exclamation marks"""
    # Concatenate word1 with '!!!': shout1
    shout1 = str(word1) + '!!!'
    
    # Concatenate word2 with '!!!': shout2
    shout2 = str(word2) + '!!!'
    
    # Concatenate shout1 with shout2: new_shout
    new_shout = shout1+shout2 # -----------------------------> here the 2 words are fused and they cannot be separated after the output !!
    
    # Return new_shout
    return new_shout

# Pass 'congratulations' and 'you' to shout(): yell
yell = shout('congratulations', 'you')

# Print yell
print(yell)





# Define shout_all with parameters word1 and word2
def shout_all(word1,word2):
    
    # Concatenate word1 with '!!!': shout1
    shout1 = str(word1) + '!!!'
    
    # Concatenate word2 with '!!!': shout2
    shout2 = str(word2) + '!!!'
    
    # Construct a tuple with shout1 and shout2: shout_words
    shout_words = ( shout1 , shout2)  # ----------------------> here I have created a tuples so I can could out the outuput word I want by index !!
    

    # Return shout_words
    return shout_words

# Pass 'congratulations' and 'you' to shout_all(): yell1, yell2
yell0 = shout_all('congratulations', 'you')
yell1 = shout_all('congratulations', 'you')[0]
yell2 = shout_all('congratulations', 'you')[1]

# Print yell1 and yell2
print(yell0)
print(yell1)
print(yell2)







#### Automatique counting using dictionnaries on Twiter
# Import pandas
import pandas as pd

# Import Twitter data as DataFrame: df
df = pd.read_csv('tweets.csv')

# Initialize an empty dictionary: langs_count
langs_count = {}

# Extract column from DataFrame: col
col = df['lang']

# Iterate over lang column in DataFrame
for entry in col:

    # If the language is in langs_count, add 1
    if entry in langs_count.keys(): 
      # .keys return the list of keys of the dictionnary
      # if entry exist in langs_count.keys
      #  "blabla" in my_dict --> will answer True or false, it is a question to dictionnaries
      # if true you will execute : add en entry with key : "entry" and value +1
        langs_count[entry] += 1
    # Else add the language to langs_count, set the value to 1
    else:
        langs_count[entry] = 1

# Print the populated dictionary
print(langs_count)


# Define count_entries function !!!
def count_entries(df, col_name):
    """Return a dictionary with counts of 
    occurrences as value for each key."""

    # Initialize an empty dictionary: langs_count
    langs_count = {}
    
    # Extract column from DataFrame: col
    col = df[col_name]
    
    # Iterate over lang column in DataFrame
    for entry in col:

        # If the language is in langs_count, add 1
        if entry in langs_count.keys():
            langs_count [entry] +=1
        # Else add the language to langs_count, set the value to 1
        else:
            langs_count [entry] = 1 

    # Return the langs_count dictionary
    return langs_count

# Call count_entries(): result
result = count_entries(tweets_df, 'lang')

# Print the result
print(result)






#### Chapter 2 Scope in user define function 
Global scope : the name of a variable is accessible anytime
Locale scope : the name of a variable is accessible only inside a function
built in : it is the name of built-in function


#the best practice could be to add : 
    global  #: before a variable that we can have outside
    local  #: before a variable that we will use only inside the function

#if num is define outide (globaly)
 num = 5   
    
def func1():
    num = 3
    print(num)

def func2():
    global num # ---> this will impact the variable outiside the function that are called "num"
    double_num = num * 2
    num = 6
    print(double_num)

func1() #returns 3 # num outside stays 5
func2() #returns 10 then num outside become 6


### Builtins function --> need to be imported !!
import builtins
dir(builtins) #visualize all the builtins functions



#### chapter 3 nested Functions
When refer to a variable_name python search it in LEGB
Local
Enclosing function (if nested)
Global
Builtins

global var_name # refers to a Glabally define var (outside the function)
nonlocal var_name # refers to a var that is in the enclosing function. ex : define in the mother function for exemple



# Define three_shouts
def three_shouts(word1, word2, word3):
    """Returns a tuple of strings
    concatenated with '!!!'."""

    # Define inner
    def inner (word):
        """Returns a string concatenated with '!!!'."""
        return word + '!!!'

    # Return a tuple of strings 
    return (inner(word1), inner(word2), inner(word3)) # By calling as an outuput the result of the inner function, you write it only 1 times !!!

# Call three_shouts() and print
print(three_shouts('a', 'b', 'c'))






# Idea of CLOSURE : creating a function that creats a function at its first use
    #you need to close the outer function to fill the inner.

    # Define echo
    def echo(n):
        """Return the inner_echo function."""
    
        # Define inner_echo
        def inner_echo(word1):
            """Concatenate n copies of word1."""
            echo_word = word1 ** n
            return echo_word
    
        # Return inner_echo
        return inner_echo
    
    # Call echo: twice 
    twice = echo(2) # here we provide the n of the outer function
    
    # Call echo: thrice
    thrice = echo(3)
    
    # Call twice() and thrice() then print
    print(twice('bye'), thrice('hello')) # as the outer function is close, the var we provide fill here the inner var.
    
    
    #powering function of 
    def powering (n) :
        """ will power the var to the power of n"""
        def inner_power (x) :
            """ define the var "x" to be powered"""
            y = x ** n
            return y
    
        return inner_power 
    
    square = powering(2)
    square(2) #return 4
    
    cube = powering(3)
    cube(2) #return 8
    
    
    magnitude = powering(10)
    magnitude(2) # returns 1024
    
    
    word = "hello"
    echo = word + word

            # the use of global and nonlocal arguments
            
            # Define echo_shout()
            def echo_shout(word):
                """Change the value of a nonlocal variable"""
                
                # Concatenate word with itself: echo_word
                echo_word = word*2
                
                # Print echo_word
                print(echo_word)
                
                # Define inner function shout()
                def shout():
                    """Alter a variable in the enclosing scope"""    
                    # Use echo_word in nonlocal scope
                    nonlocal echo_word # if not precised here, the shout function will crash because it does not know echo_word
                    
                    # Change echo_word to echo_word concatenated with '!!!'
                    echo_word = str(echo_word) + '!!!'
                
                # Call function shout()
                shout()
                
                # Print echo_word
                print(echo_word)
            
            # Call function echo_shout() with argument 'hello'
            echo_shout('hello')
            
            
            
            #HERE the inner shout modifies the global echo word adding the !!!
            # BUUUUUUT the print refers to the local echo_shout which is hello
            echo_word = 'bye'
            # Define echo_shout()
            def echo_shout(word):
                """Change the value of a nonlocal variable"""
                
                # Concatenate word with itself: echo_word
                echo_word = word*2
                
                # Print echo_word
                print(echo_word)
                
                # Define inner function shout()
                def shout():
                    """Alter a variable in the enclosing scope"""    
                    # Use echo_word in nonlocal scope
                    global echo_word # if not precised here, the shout function will crash because it does not know echo_word
                    
                    # Change echo_word to echo_word concatenated with '!!!'
                    echo_word = str(echo_word) + '!!!'
                
                # Call function shout()
                shout()
                
                # Print echo_word
                print(echo_word)
            
            # Call function echo_shout() with argument 'hello'
            echo_shout('hello')



    # default arguments 
    
    def power (x, n=1): #here we are expecting "x" mandatory, and 'n' that will be 1 if not specified
        """it will calculate x to the power of n
            by default, n=1"""
        y = x**n
        return y
    
    power(2,10) #1024
    power(2)   # 2



    ## Flexible arguments : * or **
    
    The "*" means single flexible arguments : numeric or strings or whatever...
    The "**" means flexible keyword arguments, where kwargs is a dictionnary
    
    # flexible arguments : *args 
    def sum_all(*args): x
        """sum all arguments provided"""
        total = 0 # prime the var
        
        for number in args :
            total += number
            
        return total
    
    sum_all(1,2,3,4) #10 !!

    # flexible arguments : **kwargs keyword arguments 
    def print_all(**kwargs):
        """Print out key-value pairs in **kwargs."""
        
        # Print out the key-value pairs
        for key, value in kwargs.items():
            print(key + ": " + value)


        # Define report_status
        def report_status(**kwargs):
            """Print out the status of a movie character."""
        
            print("\nBEGIN: REPORT\n")
        
            # Iterate over the key-value pairs of kwargs
            for key, value in kwargs.items():
                # Print out the keys and values, separated by a colon ':'
                print(key+ ": " + value)
        
            print("\nEND REPORT")
        
        # First call to report_status()
        report_status(name='luke', affiliation="jedi", status="missing")
        
        # Second call to report_status()
        report_status(name='anakin', affiliation="sith lord", status='deceased')



 
    
 

#### Chapter 4 Lambda Functions 
Quick and dirty way to code functions
NOT stored in environnement !!

function_name = (lambda arg1, arg2 : expression of arg1 arg2)
map(functtion, iterable) --> iterable # apply a function to each value of the seq
filter(function_condition, iterable) --> filtered iterable # apply a function that returns True or False to each value of the seq and filter out the FALSE condition
reduce(function, sequence[, initial]) -> value) # from functools import reduce

help(reduce)
# map function !!
    map(functtion, seq) # apply a function to each value of the seq
    
    # --> output in map format --> need to be transformed as a list to be readable
    result = map(functtion, seq)
    l_result = list(result) 
    
# Original function
def echo_word(word1, echo):
    """Concatenate echo copies of word1."""
    words = word1 * echo
    return words

#Lambda version it is the same as lambda version
echo_word = (lambda word1, echo : word1*echo)


        #ex : mapfunction
                # the probleme here is that I want to use map but it requires a FUNCTION !!!
                # but the function that concatenate an item with !!! does not existe !!! 
                # SO by calling lambda there, we can autogenerate a temporary function. 
                # same trick as FUN in R in apply !!!
                
                # Create a list of strings: spells
                spells = ["protego", "accio", "expecto patronum", "legilimens"]
                
                # Use map() to apply a lambda function over spells: shout_spells
                shout_spells = map(lambda item : str(item) + '!!!', spells)
                
                # Convert shout_spells to a list: shout_spells_list
                shout_spells_list = list(shout_spells)
                
                # Print the result
                print(shout_spells_list)
                
        
        
        #ex 2 : filter()
                # Create a list of strings: fellowship
                fellowship = ['frodo', 'samwise', 'merry', 'pippin', 'aragorn', 'boromir', 'legolas', 'gimli', 'gandalf']
                
                # Use filter() to apply a lambda function over fellowship: result
                result = filter(lambda member :  len(member)>6, fellowship)
                
                # Convert result to a list: result_list
                result_list = list(result)
                
                # Print result_list
                print(result_list)
        
        
        
        
        #Ex 3 : reduce() 
                from functools import reduce
        
                # reduce() concatenate 
                result = reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])
                print(result)  # Output: 15
                
                        
                # Define a list of numbers
                numbers = [1, 2, 3, 4, 5]
                
                # Use reduce() to find the product of all numbers in the list
                product = reduce(lambda x, y: x * y, numbers)
                
                print("Product of all numbers:", product) #output 120


#### Error and Exeption
    #Error types
    it exists many tips of error
    TypeError
    IndexError
    NameError
    
    
    ## Try-Except
    you can add a try-except entry in the function
    try : # is the normal way to proceed
    except :  #is runned when there is something wrong --> place here the error message
    
    
    # Define shout_echo
        def shout_echo(word1, echo=1):
            """Concatenate echo copies of word1 and three
            exclamation marks at the end of the string."""
        
            # Initialize empty strings: echo_word, shout_words
            echo_word = str()
            shout_words = str()
               
        
            # Add exception handling with try-except
            try:
                # Concatenate echo copies of word1 using *: echo_word
                echo_word = word1 * echo
        
                # Concatenate '!!!' to echo_word: shout_words
                shout_words = echo_word + '!!!'
            except:
                # Print error message
                print("word1 must be a string and echo must be an integer.")
        
            # Return shout_words
            return shout_words
        
        # Call shout_echo
        shout_echo("particle", echo="accelerator") #fails !!
     


        ## raise
        # added after a if condition to raise the error message and precise the condition
            
        # Define shout_echo
            def shout_echo(word1, echo=1):
                """Concatenate echo copies of word1 and three
                exclamation marks at the end of the string."""
            
                # Raise an error with raise
                if echo <1:
                    raise ValueError('echo must be greater than or equal to 0')
            
                # Concatenate echo copies of word1 using *: echo_word
                echo_word = word1 * echo
            
                # Concatenate '!!!' to echo_word: shout_word
                shout_word = echo_word + '!!!'
            
                # Return shout_word
                return shout_word
            
            # Call shout_echo
            shout_echo("particle", echo=5)



                # Define count_entries()
                def count_entries(df, col_name='lang'):
                    """Return a dictionary with counts of
                    occurrences as value for each key."""
                    
                    # Raise a ValueError if col_name is NOT in DataFrame
                    if col_name not in df.columns:
                        raise ValueError ('The DataFrame does not have a ' + col_name + ' column.')
                
                    # Initialize an empty dictionary: cols_count
                    cols_count = {}
                    
                    # Extract column from DataFrame: col
                    col = df[col_name]
                    
                    # Iterate over the column in DataFrame
                    for entry in col:
                
                        # If entry is in cols_count, add 1
                        if entry in cols_count.keys():
                            cols_count[entry] += 1
                            # Else add the entry to cols_count, set the value to 1
                        else:
                            cols_count[entry] = 1
                        
                        # Return the cols_count dictionary
                    return cols_count
                
                # Call count_entries(): result1
                result1 = count_entries(tweets_df, 'lang')
                
                # Print result1
                print(result1)

    ## Tips to substrat in 3 loops the letters from  a cell from a df
    
    tweets_df # is a pd_df
     text =   tweets_df['text'] # subset a col as serie
     first_tweet = text[1] # subset an observation
     first_letter = text[1][0:2] #subset the 2 first letter of 
    
    # Here I subset the 2 first letter of each text of the tweets
    # Select retweets from the Twitter DataFrame: result
    result = filter(lambda x : x[0:2] == 'RT' , tweets_df['text'])
    
    # Create list from filter object result: res_list
    res_list = list(result)
    
    # Print all retweets in res_list
    for tweet in res_list:
        print(tweet)




#### Datacamp Python data science toolbox part 2 --------------------------------
####introduction to iterators

    #theory about iterable and iterator !
    iterable objet (string, seq, list, dictionnary...) have all à ".iter" method
    under the hood, a for loop is calling the .iter, transform the itarable object in iterator object 
    you can call the first with next()
    and reapply next() to call the next !!!
    
    you can call all element of the iterator at once using (*iterator_name)



        # ex : 
            # Create a list of strings: flash
            flash = ['jay garrick', 'barry allen', 'wally west', 'bart allen']
            
            # Print each list item in flash using a for loop
            for i in flash :
                print(i)
            
            
            # Create an iterator for flash: superhero
            superhero = iter(flash)
            
            # Print each item from the iterator
            print(next(superhero))
            print(next(superhero))
            print(next(superhero))
            print(next(superhero))


    ## Range() and iter()
    range() does not actually create the list; instead, 
    it creates a range object with an iterator that produces the values until it reaches the limit you specify

    
    iter() creats a iterable object.
    range() does not create iterator directly.
    
    iter(range()) #creates a iterable object
    
    
        # Create an iterator for range(3): small_value
            small_value = iter(range(3))

            # Print the values in small_value
            print(next(small_value))
            print(next(small_value))
            print(next(small_value))

        # Create a range object: values
        values = range(10,21)
        
        # Print the range object
        print(values) #Output range object !
        
        # Create a list of integers: values_list
        values_list = list(values) # now it is a list of the actuall int
        
        # Print values_list
        print(values_list)
        
        # Get the sum of values: values_sum
        values_sum = sum(values) # sum works on the 'range object'
        
        # Print values_sum
        print(values_sum)


        
    ## Enumerate() and ZIP() and (*...)
    enumerate() # return a enumerate object as a tuple index-value
                # NOT readable --> NEED to be list() to read it.
                # you can unpack it using 
                    for index,value in enumerate(iterable_object, start= n) : # start remplace to 0 index by "n" you specify
                        print(index,value)
    zip() # creats a tuple of any number of iterable object you provide.
          # returns a zip object which is an iterator of tuple (bound values) : 
          # NOT readable --> NEED to be list() to read it.
                  Blabla= zip(list1,list2,list3) --> tuples of (list1_value1,list2_value1,list3_value1) , ()(list1_value2,list2_value2,list3_value2)
                 #you can unpack :
                     for val1,val2,val3 in zip(blabla) :
                         print(val1,val2,val3)
                         
                     #Or unpack directly using "*"
                     print(*blabla) #note that print(*) exhauste the z1 object --> need to be recreated !!
                     # unpack directly in 3 list !!!
                     list1, list2, list3 = zip(*blabla)    
                         
                         
                         
        ##Enumerates ex: 
            # Create a list of strings: mutants
            mutants = ['charles xavier', 
                        'bobby drake', 
                        'kurt wagner', 
                        'max eisenhardt', 
                        'kitty pryde']
            # Create a tuples : enum_mutant
            mutant_enum = enumerate(mutants)
            print(mutant_enum) # FAILED because enumerate object --> need to be listed to be visible !!!
            
            # Create a list of tuples: mutant_list
            mutant_list =  list(enumerate(mutants)) # I use enumerate() to return tuples index-value then list() it.
            
            # Print the list of tuples
            print(mutant_list)
            
            # Unpack and print the tuple pairs
            for index1,value1 in enumerate(mutants) :
                print(index1, value1)
            
            # Change the start index
            for index2, value2 in enumerate(mutants, start =1):
                print(index2, value2)


        ## zip ex:
            mutants = ['charles xavier', 'bobby drake', 'kurt wagner', 'max eisenhardt', 'kitty pryde']
            aliases =  ['prof x', 'iceman', 'nightcrawler', 'magneto', 'shadowcat']
            powers  = ['telepathy', 'thermokinesis', 'teleportation', 'magnetokinesis', 'intangibility']
        
            #create a mutant zip 
            mutant_zip = zip(mutants, aliases,powers)
            print(mutant_zip) # FAILED because enumerate object --> need to be listed to be visible !!!

            # Create a list of tuples: mutant_data
            mutant_data = list(zip(mutants, aliases,powers))
            
            # Print the list of tuples
            print(mutant_data)
            
            # Unpack the zip object and print the tuple values
            for value1,value2,value3 in mutant_zip:
                print(value1, value2, value3)
            
            #Unpack the zip object and print the tuple values
            for value1,value2,value3 in mutant_zip:
              print(str(value1) + " / " + str(value2) + " / " + str(value3))


                    # Create a zip object from mutants and powers: z1
                    z1 = zip(mutants, powers)
                    
                    # Print the tuples in z1 by unpacking with *
                    print(*z1) # print(*) exhauste the z1
                    
                    # Re-create a zip object from mutants and powers: z1
                    z1 = zip(mutants, powers)
                    
                    # 'Unzip' the tuples in z1 by unpacking with * and zip(): result1, result2
                    result1, result2 = zip(*z1)
                    
                    # Check if unpacked tuples are equivalent to original tuples
                    print(result1 == mutants)
                    print(result2 == powers)





    #### Using iterators to load large files into memories
    when the data are to big to be loaded you can work on chunk
    pd.read_csv('name.csv', chunksize = 1000 ) # here you load the chunck of the csv so 1000 lines.
                
       # as read_csv is an iterable object you can do a for loop to do operation on a particular column for ex.
            # Initialize an empty dictionary: counts_dict
            counts_dict = {} 
            
            # Iterate over the file chunk by chunk
            for chunk in pd.read_csv("tweets.csv", chunksize = 1000):
            
                # Iterate over the column in DataFrame
                for entry in chunk['lang']:
                    if entry in counts_dict.keys():
                        counts_dict[entry] += 1
                    else:
                        counts_dict[entry] = 1
            
            # Print the populated dictionary
            print(counts_dict)
    
            #generalisation
                # Define count_entries()
                def count_entries(csv_file, c_size, colname):
                    """Return a dictionary with counts of
                    occurrences as value for each key."""
                    
                    # Initialize an empty dictionary: counts_dict
                    counts_dict = {}
                
                    # Iterate over the file chunk by chunk
                    for chunk in pd.read_csv(csv_file, chunksize = c_size):
                
                        # Iterate over the column in DataFrame
                        for entry in chunk[colname]:
                            if entry in counts_dict.keys():
                                counts_dict[entry] += 1
                            else:
                                counts_dict[entry] = 1
                
                    # Return counts_dict
                    return counts_dict
                
                # Call count_entries(): result_counts
                result_counts = count_entries('tweets.csv', 10,'lang')

# Print result_counts
print(result_counts)








##### Chapter 2 List comprehension -------------------
#general summary
var_name = [output expression  for iterator variable in iterator] # list comprehension
var_name = [ output expression for iterator variable in iterable if predicate expression ] # conditionnal list comprehension
var_name = [ output expression if predicate expression else other expression for iterator variable in iterable ]  # if-else conditionnal list comprehension
dict_name = {key : value for iterator variable in iterator} # dictionnary comprehension

    #for better readability of the code, you can come to the line
    var_name = [ output expression 
                if predicate expression 
                else other expression 
                for iterator variable 
                in iterable ]


colapse the for loops in 1 line of code
 var_name = [output expression  for iterator variable in iterator]

    #ex : we want the first letter of each name of that list
    doctor = ['house', 'cuddy', 'chase', 'thirteen', 'wilson']
    output = [doc[0] for doc in doctor] #store in output, the 1st letter(doc[0]) for each entry of doctor
    
    # Create list comprehension: squares
    squares = [i**2 for i in range(10)] #squares are the squares of each element (i) of the list given by range from 0 to 10 (excluded).


### NESTED list comprehension
     var_name = [  [output expression]  for iterator variable in iterator]
     #here the output expression is a [list-comprehension] it self

     matrix_1D = [row for row in range(5)] #this generate a 1D matrix with 0,1,2,3,4
     matrix_2D = [[row for row in range(5)] for col in range(4)] # Now I use the first entry as the output of the second list-comprehension
     # Print the matrix
     for row in matrix:
         print(row)



    #### Advenced comprehension  : conditionnal and dictionnary
        #conditionnal comprehension
        var_name = [ output expression for iterator variable in iterable if predicate expression ]
        var_name = [ output expression if predicate expression else other expression for iterator variable in iterable ] 
            
            
            #ex: 
                # Create a list of strings: fellowship
                fellowship = ['frodo', 'samwise', 'merry', 'aragorn', 'legolas', 'boromir', 'gimli']
                
                # Create list comprehension: new_fellowship
                new_fellowship = [member for member in fellowship if len(member)>=7]
                    #I want the member for each memeber in fellowship if there name length is >=7 letter
                
                # Print the new list
                print(new_fellowship)



            # ex: if-else --> you need to finish by the loop. here it print '' (empty space) if there is no name
                new_fellowship = [member if len(member) >=7 else str('') for member in fellowship]
                
        # dictionnary comprehension
            dict_name = {key : value for iterator variable in iterator}
                    
                # Create a list of strings: fellowship
                    fellowship = ['frodo', 'samwise', 'merry', 'aragorn', 'legolas', 'boromir', 'gimli']
                    
                    # Create dict comprehension: new_fellowship
                    new_fellowship = {member : len(member) for member in fellowship}
                    
                    # Print the new dictionary
                    print(new_fellowship)
                




    #### generators expression and yield in function
      The list generator is EXACTLY the same thing than a list comprehension
      juste remplace [] by ()
      The difference it that it does not produce or store the list until you call for it one by one with next() !!
      It rather procude a generator object that can be called
      Required with huge number / data...
      
      lazy evaluation concept : using only chunk of info at once !!
      
      
      
      var_name = (output expression  for iterator variable in iterator)
          
              #ex:
                  # Create generator object: result
                    result = (num for num in range(30))
                    
                    # Print the first 5 values
                    print(next(result))
                    print(next(result))
                    print(next(result))
                    print(next(result))
                    print(next(result))
                
                    # Print the rest of the values
                    for value in result:
                        print(value)
                    
                # ex2:
                    # Create a list of strings: lannister
                    lannister = ['cersei', 'jaime', 'tywin', 'tyrion', 'joffrey']
                    
                    # Create a generator object: lengths
                    lengths = (len(person) for person in lannister )
                    
                    # Iterate over and print the values in lengths
                    for value in lengths:
                        print(value)


        ### yield in Functions
        yield # in a function does exactly the same thing a generator
        on the contrary to return, it generates the result only when you ask it
        it generates an generator object that you can ask by a for loop

            #ex : 
                # Create a list of strings
                lannister = ['cersei', 'jaime', 'tywin', 'tyrion', 'joffrey']
                
                # Define generator function get_lengths
                def get_lengths(input_list):
                    """Generator function that yields the
                    length of the strings in input_list."""
                
                    # Yield the length of a string
                    for person in input_list:
                        yield len(person)
                
                # Print the values generated by get_lengths()
                for value in get_lengths(lannister):
                    print(value)
                
                
                
    #### Wrapping the list comprehension and generators
    tweets_df = pd.read_csv('tweets.csv' , index_col = 0)
    df = tweets_df
    # Extract the created_at column from df: tweet_time
    tweet_time = df['created_at']

    # Extract the clock time: tweet_clock_time
    tweet_clock_time = [entry[11:19] for entry in tweet_time ] # the time stamp is the 12th to 19th letter of the string in the col
    
    # Print the extracted times
    print(tweet_clock_time)
    

    #I want the tweet only when they end in 19 sec
    tweet_clock_time = [entry[11:19] 
                         for entry 
                         in tweet_time 
                         if entry[17:19] == '19']  # be carefull here it is not the number 19 because it is time stamp, it is a string !!!! so I used '19' instead of 19







#### datascience toolbox 2 Chapter 3 case study 

feature_names = ['CountryName', 'CountryCode', 'IndicatorName', 'IndicatorCode', 'Year', 'Value']
row_vals = ['Arab World', 'ARB', 'Adolescent fertility rate (births per 1,000 women ages 15-19)', 'SP.ADO.TFRT', '1960', '133.56090740552298']

#Idea : zip 2 list and dict() them to creat automatically a dictionnary !!!
    # Zip lists: zipped_lists
    zipped_lists = zip(feature_names,row_vals)
    
    
    # Create a dictionary: rs_dict
    rs_dict = dict (zipped_lists)
    
    # Print the dictionary
    print(rs_dict)


# Idea : automatise the process in a function
        # Define lists2dict()
        def lists2dict(list1, list2):
            """Return a dictionary where list1 provides
            the keys and list2 provides the values."""
        
            # Zip lists: zipped_lists
            zipped_lists = zip(list1, list2)
        
            # Create a dictionary: rs_dict
            rs_dict = dict(zipped_lists)
        
            # Return the dictionary
            return rs_dict
        
        # Call lists2dict: rs_fxn
        rs_fxn = lists2dict(feature_names, row_vals)
        
        # Print rs_fxn
        print(rs_fxn)


# Now row_lists contains list fo lists (multiple rows of the df)
#feature_names style the header of the df.
#Idea creation of comprehensive to generate a dictionnary bounding many times features name with each row content
row_vals = [['Arab World', 'ARB', 'Adolescent fertility rate (births per 1,000 women ages 15-19)', 'SP.ADO.TFRT', '1960', '133.56090740552298'], ['Arab World', 'ARB', 'Age dependency ratio (% of working-age population)', 'SP.POP.DPND', '1960', '87.7976011532547'], ['Arab World', 'ARB', 'Age dependency ratio, old (% of working-age population)', 'SP.POP.DPND.OL', '1960', '6.634579191565161'], ['Arab World', 'ARB', 'Age dependency ratio, young (% of working-age population)', 'SP.POP.DPND.YG', '1960', '81.02332950839141'], ['Arab World', 'ARB', 'Arms exports (SIPRI trend indicator values)', 'MS.MIL.XPRT.KD', '1960', '3000000.0'], ['Arab World', 'ARB', 'Arms imports (SIPRI trend indicator values)', 'MS.MIL.MPRT.KD', '1960', '538000000.0'], ['Arab World', 'ARB', 'Birth rate, crude (per 1,000 people)', 'SP.DYN.CBRT.IN', '1960', '47.697888095096395'], ['Arab World', 'ARB', 'CO2 emissions (kt)', 'EN.ATM.CO2E.KT', '1960', '59563.9892169935'], ['Arab World', 'ARB', 'CO2 emissions (metric tons per capita)', 'EN.ATM.CO2E.PC', '1960', '0.6439635478877049'], ['Arab World', 'ARB', 'CO2 emissions from gaseous fuel consumption (% of total)', 'EN.ATM.CO2E.GF.ZS', '1960', '5.041291753975099'], ['Arab World', 'ARB', 'CO2 emissions from liquid fuel consumption (% of total)', 'EN.ATM.CO2E.LF.ZS', '1960', '84.8514729446567'], ['Arab World', 'ARB', 'CO2 emissions from liquid fuel consumption (kt)', 'EN.ATM.CO2E.LF.KT', '1960', '49541.707291032304'], ['Arab World', 'ARB', 'CO2 emissions from solid fuel consumption (% of total)', 'EN.ATM.CO2E.SF.ZS', '1960', '4.72698138789597'], ['Arab World', 'ARB', 'Death rate, crude (per 1,000 people)', 'SP.DYN.CDRT.IN', '1960', '19.7544519237187'], ['Arab World', 'ARB', 'Fertility rate, total (births per woman)', 'SP.DYN.TFRT.IN', '1960', '6.92402738655897'], ['Arab World', 'ARB', 'Fixed telephone subscriptions', 'IT.MLT.MAIN', '1960', '406833.0'], ['Arab World', 'ARB', 'Fixed telephone subscriptions (per 100 people)', 'IT.MLT.MAIN.P2', '1960', '0.6167005703199'], ['Arab World', 'ARB', 'Hospital beds (per 1,000 people)', 'SH.MED.BEDS.ZS', '1960', '1.9296220724398703'], ['Arab World', 'ARB', 'International migrant stock (% of population)', 'SM.POP.TOTL.ZS', '1960', '2.9906371279862403'], ['Arab World', 'ARB', 'International migrant stock, total', 'SM.POP.TOTL', '1960', '3324685.0']]
        
        # Print the first two lists in row_lists
        print(row_lists[1])
        print(row_lists[2])
        
        # Turn list of lists into list of dicts: list_of_dicts
        list_of_dicts = [lists2dict(feature_names, sublist) for sublist  in row_lists]
        
        # Print the first two dictionaries in list_of_dicts
        print(list_of_dicts[1])
        print(list_of_dicts[2])


#Idea creating a dataframe from the list_of_dictionnaries
# Import the pandas package
import pandas as pd

# Turn list of lists into list of dicts: list_of_dicts
list_of_dicts = [lists2dict(feature_names, sublist) for sublist in row_lists]

# Turn list of dicts into a DataFrame: df
df = pd.DataFrame(list_of_dicts)

# Print the head of the DataFrame
print(df.head())




        #### Generators :lazy evaluation concept using yield
        #idea : count the number of time each country is presente in the first col of the table
        #because the table is too big, you link it using 'with (without loading it)
            
            # Open a connection to the file
            with open('world_dev_ind.csv') as file:
            
                # Skip the column names
                file.readline()
            
                # Initialize an empty dictionary: counts_dict
                counts_dict = {}
            
                # Process only the first 1000 rows
                for j in range(0,1000):
            
                    # Split the current line into a list: line
                    line = file.readline().split(',')
            
                    # Get the value for the first column: first_col corresponding to the country_name
                    first_col = line[0] #as it is a line, there is no more the col_name
            
                    # If the column value is in the dict, increment its value
                    if first_col in counts_dict.keys():
                        counts_dict[first_col] += 1
            
                    # Else, add to the dict and set value to 1
                    else:
                        counts_dict[first_col] = 1
            
            # Print the resulting dictionary
            print(counts_dict)




    # Generators : lazy evaluation concept : using only chunk of info at once !!
    # IDEA : create a generator 
    # which if a function that give only 1 result at once because of "yield"
    # you can run it many times using "next()" to accumulate the result
    # or directly in a loop because it is a iterabale object
    
                        # Define read_large_file()
                        def read_large_file(file_object):
                            """A generator function to read a large file lazily."""
                        
                            # Loop indefinitely until the end of the file
                            while True:
                        
                                # Read a line from the file: data
                                data = file_object.readline()
                        
                                # Break if this is the end of the file
                                if not data:
                                    break
                        
                                # Yield the line of data
                                yield data
                                
                        # Open a connection to the file
                        with open('world_dev_ind.csv') as file:
                        
                            # Create a generator object for the file: gen_file
                            gen_file = read_large_file(file)
                        
                            # Print the first three lines of the file
                            print(next(gen_file))
                            print(next(gen_file))
                            print(next(gen_file))


                    # After creating the generator, we loop on it to extract line by line
                                # Initialize an empty dictionary: counts_dict
                                    counts_dict = {}
                                    
                                    # Open a connection to the file
                                    with open('world_dev_ind.csv') as file:
                                    
                                        # Iterate over the generator from read_large_file()
                                        for line in read_large_file(file):
                                    
                                            row = line.split(',') #breaking the row in cell
                                            first_col = row[0] # subseting the cell with "contry_name" that interest us
                                    
                                            if first_col in counts_dict.keys():
                                                counts_dict[first_col] += 1
                                            else:
                                                counts_dict[first_col] = 1
                                    
                                    # Print            
                                    print(counts_dict)







#### Using pandas read_csv iterator to stream data

#IDEA is to do the same using simply the read_csv iterator with the argument 'chunksize' to read only chunks.
# HERE you create a READER OBJECT 
# to be called 1 time with next() or many times in a loop

    # Import the pandas package
    import pandas as pd
    
    # Initialize reader object: df_reader
    df_reader = pd.read_csv('ind_pop.csv', chunksize =10)
    
    # Print two chunks
    print(next(df_reader))
    print(next(df_reader))


# IDEA here we want to extract only 2 columns and save the data (rows) only of a particular country
# we creat the reader object that we can iterate with next
#then extract the line of 'CEB' country code 
# and create a zip file of 2 col

    # Initialize reader object: urb_pop_reader
    urb_pop_reader = pd.read_csv('ind_pop_data.csv', chunksize = 1000)
    
    # Get the first DataFrame chunk: df_urb_pop
    df_urb_pop = next(urb_pop_reader)
    
    # Check out the head of the DataFrame
    print(df_urb_pop.head())
    
    # Check out specific country: df_pop_ceb
    df_pop_ceb = df_urb_pop[df_urb_pop['CountryCode'] == 'CEB']
    
    # Zip DataFrame columns of interest: pops
    pops = zip(df_pop_ceb['Total Population'], df_pop_ceb['Urban population (% of total)'])
    
    # Turn zip object into list: pops_list
    pops_list = list(pops)
    
    # Print pops_list
    print(pops_list)


# IDEA  Now that I have the Total pop and the Urban% 
# I want to use it to calculate in a 3 col the number of urban population

        # Code from previous exercise
        urb_pop_reader = pd.read_csv('ind_pop_data.csv', chunksize=1000)
        df_urb_pop = next(urb_pop_reader)
        df_pop_ceb = df_urb_pop[df_urb_pop['CountryCode'] == 'CEB']
        pops = zip(df_pop_ceb['Total Population'], 
                   df_pop_ceb['Urban population (% of total)'])
        pops_list = list(pops)
        
        # Use list comprehension to create new DataFrame column 'Total Urban Population'
        df_pop_ceb['Total Urban Population'] = [int(tup[0] * tup[1] * 0.01) for tup in pops_list] # BE CAREFULL because [] is an index, it starts at 0 !!!!
        
        # Plot urban population data
        df_pop_ceb.plot(kind='scatter', x='Year', y='Total Urban Population')
        plt.show()


# IDEA run the previous code on entier dataset
        # Initialize reader object: urb_pop_reader
        urb_pop_reader = pd.read_csv('ind_pop_data.csv', chunksize=1000)
        
        # Initialize empty DataFrame: data
        data = pd.DataFrame()
        
        # Iterate over each DataFrame chunk
        for df_urb_pop in urb_pop_reader:
        
            # Check out specific country: df_pop_ceb
            df_pop_ceb = df_urb_pop[df_urb_pop['CountryCode'] == 'CEB']
        
            # Zip DataFrame columns of interest: pops
            pops = zip(df_pop_ceb['Total Population'],
                        df_pop_ceb['Urban population (% of total)'])
        
            # Turn zip object into list: pops_list
            pops_list = list(pops)
        
            # Use list comprehension to create new DataFrame column 'Total Urban Population'
            df_pop_ceb['Total Urban Population'] = [int(tup[0] * tup[1] * 0.01) for tup in pops_list]
            
            # Concatenate DataFrame chunk to the end of data: data
            data = pd.concat([data, df_pop_ceb])
        
        # Plot urban population data
        data.plot(kind='scatter', x='Year', y='Total Urban Population')
        plt.show()





# IDEA define the function plot_pop() which takes two arguments: the filename of the file to be processed, 
#and the country code of the rows you want to process in the dataset. 

        # Define plot_pop()
        def plot_pop(filename, country_code):
        
            # Initialize reader object: urb_pop_reader
            urb_pop_reader = pd.read_csv(filename, chunksize=1000)
        
            # Initialize empty DataFrame: data
            data = pd.DataFrame()
            
            # Iterate over each DataFrame chunk
            for df_urb_pop in urb_pop_reader:
                # Check out specific country: df_pop_ceb
                df_pop_ceb = df_urb_pop[df_urb_pop['CountryCode'] == country_code]
        
                # Zip DataFrame columns of interest: pops
                pops = zip(df_pop_ceb['Total Population'],
                            df_pop_ceb['Urban population (% of total)'])
        
                # Turn zip object into list: pops_list
                pops_list = list(pops)
        
                # Use list comprehension to create new DataFrame column 'Total Urban Population'
                df_pop_ceb['Total Urban Population'] = [int(tup[0] * tup[1] * 0.01) for tup in pops_list]
                
                # Concatenate DataFrame chunk to the end of data: data
                data = pd.concat([data, df_pop_ceb])
        
            # Plot urban population data
            data.plot(kind='scatter', x='Year', y='Total Urban Population')
            plt.show()
        
        # Set the filename: fn
        fn = 'ind_pop_data.csv'
        
        # Call plot_pop for country code 'CEB'
        plot_pop(fn,'CEB')
        
        # Call plot_pop for country code 'ARB'
        plot_pop(fn,'ARB')







#### Class definition  : exemple from assessment
where def allow to creat a function, class allow to create a .method

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."

# Create an instance of the Person class
person1 = Person("Alice", 30)

# Access attributes and call methods
print(person1.name)  # Output: Alice
print(person1.greet())  # Output: Hello, my name is Alice and I am 30 years old.

In this example, Person is a class that represents a person with a name and an age. It has an __init__ method (constructor) to initialize the object with the provided name and age, and a greet method to greet the person. We create an instance person1 of the Person class and access its attributes and methods using dot notation.


class Dog :
    def __init__ (self) : #definition of the object with a self
        pass
    
    
    def bark(self): # defition of the method that do "bark"
        return :'bark,bark,bark,bark,bark...'


d = Dog() # now d is a funtion Dog() that can activate a method 'bark'
d.bark()























