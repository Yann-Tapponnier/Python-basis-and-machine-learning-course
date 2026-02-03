#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jan  2 19:06:08 2023

@author: Yann Tapponnier
"""
Datacamp skilltrack python fundamentals
https://app.datacamp.com/learn/skill-tracks/python-fundamentals
 
#### Basic Calculation ####
"""

+ - / *
** --> Exponation
"""
##### Variable and type ###

height = 1.6
type() --> give the type of the variable
    int : interger
    float: is a Real Number with integer and decimal part
    bool: True or False
    str: String

THE OPERATORS WORK DIFFERENTLY ON DIFFERENT TYPES !!!
#"+" works on str as fusion, and on numbers as real "+"

2+3 --> 5
a = "Python" 
b = "is too cool !!"
year = 2023
print(a+b+"daaa") --> #--> Pythonis too cool !!daaa NO SPACE !!
print (a,b , "daaa", sep=' ') #--> Python is too cool !! daaa

to print both text and number you need to covert the number in str.
print (a,b , "daaa" , str(year))

you can do the reverse : 
pi = "3.141617" # type = str
Pi = float(pi) #I made it a float number from a string !!!


#### Chapter 2 : Python List ###
equivalent to list in R

list1 = [5 , 4, 7]
list2 = ["a" , "b" , "c"]
lists = [list1 , list2] --> # it is a list of list !!!


# Create list areas
areas = [11.25, 18.0, 20.0, 10.75, 9.50]

# Print out the index of the element 20.0
print(areas.index(20.0)) --> # 2

# Print out how often 9.50 appears in areas
print(areas.count(9.50)) --> # 1

#Cleaner way to write code 
house = [["hallway", hall],
         ["kitchen", kit],
         ["living room", liv],
         ["bedroom", bed ],
         ["bathroom", bath]]




#### Chapter 4  : NumPy
    # NumPy Statistics
        # Import numpy
        import numpy as np
        
        # Print mean height (first column)
        avg = np.mean(np_baseball[:,0])
        print("Average: " + str(avg))
        
        # Print median height. Replace 'None'
        med = np.median(np_baseball[:,0])
        print("Median: " + str(med))
        
        # Print out the standard deviation on height. Replace 'None'
        stddev = np.std(np_baseball[:,0])
        print("Standard Deviation: " + str(stddev))
        
        # Print out correlation between first and second column. Replace 'None'
        corr = np.corrcoef(np_baseball[:,0] , np_baseball[:,1])
        print("Correlation: " + str(corr))
        
        ex: 
            # Convert positions and heights to numpy arrays: np_positions, np_heights
            np_positions = np.array(positions)
            np_heights = np.array(heights)
            
            # Heights of the goalkeepers: gk_heights
            gk_heights = np_heights[np_positions == 'GK',]
            
            # Heights of the other players: other_heights
            other_heights = np_heights[np_positions != 'GK']
            
            # Print out the median height of goalkeepers. Replace 'None'
            print("Median height of goalkeepers: " + str(np.median(gk_heights)))
            
            # Print out the median height of other players. Replace 'None'
            print("Median height of other players: " + str(np.median(other_heights)))
            
            
#### Intermediate Chapter 1 Matplotlib

# Import numpy as np
    import numpy as np
    
    # Store pop as a numpy array: np_pop
    np_pop = np.array(pop)
    
    # Double np_pop
    np_pop = 2*np_pop
    
    # Update: set s argument to np_pop
    plt.scatter(gdp_cap, life_exp, s = pop)
    
    # Previous customizations
    plt.xscale('log') 
    plt.xlabel('GDP per Capita [in USD]')
    plt.ylabel('Life Expectancy [in years]')
    plt.title('World Development in 2007')
    plt.xticks([1000, 10000, 100000],['1k', '10k', '100k'])
    
    # Display the plot
    plt.show()



# Specify c and alpha inside plt.scatter()
   #dictionnaly for colors
 dict = {
        'Asia':'red',
        'Europe':'green',
        'Africa':'blue',
        'Americas':'yellow',
        'Oceania':'black'
    }    

    plt.scatter(x = gdp_cap, 
                y = life_exp, 
                s = np.array(pop) * 2 , # s = size of the dot
                c = col ,               # c : color
                alpha = 0.8) # alpha = opacity
    
    # Previous customizations
    plt.xscale('log') 
    plt.xlabel('GDP per Capita [in USD]')
    plt.ylabel('Life Expectancy [in years]')
    plt.title('World Development in 2007')
    plt.xticks([1000,10000,100000], ['1k','10k','100k'])
    
    # Show the plot
    plt.show()



##### Dictionnary part 1--------------------------
# Definition of countries and capital
countries = ['spain', 'france', 'germany', 'norway']
capitals = ['madrid', 'paris', 'berlin', 'oslo']

# Get index of 'germany': ind_ger
ind_ger = countries.index("germany")

# Use ind_ger to print out capital of Germany
print(capitals[ind_ger])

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


##### PANDAS -----
loc and iloc

    # Import cars data
    import pandas as pd
    cars = pd.read_csv('cars.csv', index_col = 0)
    
    # Print out observation for Japan as pd.series (1bracket)
    print(cars.loc["JPN"])
    print(cars.iloc[2])
    
    # Print out observations for Australia and Egypt as pd.df (2 brackets)
    print(cars.index)
    # index 1 and -1
    print(cars.loc[["AUS",'EG']])
    print(cars.iloc[[1,-1]])
    
    


#### Chapter 5 : building empire state building game simulator ------

    #Roll the dice. Use randint() to create the variable dice.
    #Finish the if-elif-else construct by replacing ___:
    #If dice is 1 or 2, you go one step down.
    #if dice is 3, 4 or 5, you go one step up.
    #Else, you throw the dice again. The number on the dice is the number of steps you go up.
    #Print out dice and step. Given the value of dice, was step updated correctly?

        # NumPy is imported, seed is set
        import numpy as np
        np.random.seed(123)
        
        # Starting step
        step = 50
        
        # Roll the dice
        dice = np.random.randint(1,7)
        
        # Finish the control construct
        if dice <= 2 :
            step = step - 1
        elif dice < 6 :
            step = step +1 
        else :
            step = step + np.random.randint(1,7)
        
        # Print out dice and step
        print(dice) 
        print(step)
    
    #### recording the dice throw --> random walk
        # Initialize random_walk
        random_walk = [0]
        
        # Complete the ___
        for x in range(100) :
            # Set step: last element in random_walk
            step = random_walk[x]
        
            # Roll the dice
            dice = np.random.randint(1,7)
        
            # Determine next step
            if dice <= 2:
                step = step - 1
            elif dice <= 5:
                step = step + 1
            else:
                step = step + np.random.randint(1,7)
        
            # append next_step to random_walk
            random_walk.append(step)
        
        # Print random_walk
        print(random_walk)
     
        
        ### ensuring to not goes below zero
        max(arg1,arg2) #return the biggest of the 2
            step = max(0,step) #if step goes bellow O it return ther other 0, if bigger it returns step
            
    ##### ploting the dice random_walk
        import numpy as np
        np.random.seed(123)        
        # Initialization
            random_walk = [0]
            
            for x in range(100) :
                step = random_walk[-1]
                dice = np.random.randint(1,7)
            
                if dice <= 2:
                    step = max(0, step - 1) # ensuring to not goes below zero
                elif dice <= 5:
                    step = step + 1
                else:
                    step = step + np.random.randint(1,7)
            
                random_walk.append(step)
            
            # Import matplotlib.pyplot as plt
            import matplotlib.pyplot as plt
            
            # Plot random_walk
            plt.plot(random_walk)
            
            # Show the plot
            plt.show()
            
            
    ##### Ploting 5 random walk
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
        np_aw = np.array(all_walks) # transforming in np_array to transpose it
        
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
            
            
            
            
            
   ### Adding the fall : clumsiness --> 0,5% chance of starting over from the begining
   import numpy as np
   import matplotlib.pyplot as plt
   np.random.seed(123) 
   # clear the plot so it doesn't get cluttered if you run this many times
        plt.clf()
        
        # Simulate random walk 20 times
        all_walks = []
        for i in range(20) :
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
            
            
            

###### data science toolbox1 chapter 3 : flexible argument -----------------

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






# Define count_entries()
def count_entries(df, *args):
    """Return a dictionary with counts of
    occurrences as value for each key."""
    
    #Initialize an empty dictionary: cols_count
    cols_count = {} 
    
    # Iterate over column names in args
    for col_name in df:
    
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

# Call count_entries(): result2
result2 = count_entries(tweets_df, 'lang', 'source')

# Print result1 and result2
print(result1)
print(result2)




          ##### Personal trials on for loop
          a = [1,2,3,4,5,6]
          a = list(range(1,6,1))
        
          # add 1 to each value of a and store it in b
          b = []
          for i in range(len(a)):
              b.append(a[i] + 1)
        
          print(b)  # Output: [2, 3, 4, 5, 6]
        
        
          for i in range(len(a)):
              a[i] += 1
        
          print(a)  # Output: [2, 3, 4, 5, 6]
        
        
          # I want to sum up each element of a in b
          a = [1, 2, 3, 4, 5]
          b = []
          for entry in a :
              b = b + entry # FAILLLLLLLS !!!! because b is a list and not an int !!!!
        
              b = 0  # Initialize b as an integer to hold the sum
           #Now both version works.
              for entry in a :
                  b = b + entry
              
              for entry in a:
                  b += entry
              
              print(b)  # Output: 15