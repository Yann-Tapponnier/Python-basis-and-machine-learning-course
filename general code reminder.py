 #!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Apr  4 14:26:43 2024

@author: yanntapponnier
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jan  2 19:04:31 2023

@author: Yann Tapponnier
"""

#### Short cuts ##### 
run line = fn + F9
[ ] = # alt + shift + 5
{ } = # alt + 5
& = and
| = or # shift + alt + L
\ = # Alt + Shift + / --> continu the code on the line below

#### General tips and tricks
import os
os.getcwd() # Get working directory
os.chdir("/chemin/vers/nouveau/repertoire")


can sep 2 command on the same line by    ;
range(start_int, stop_int) #by default starts a 0 and generate a seq of int that stop à stop_int --> need to be list to be readable
    list(range(6)) #gives 0,1,2,3,4,5

a = "Bla" * 3 # returns blablabla
x +=1 # Incremental by 1 the var x  equivalent to x = x+1 in a forloop

# Open a connection to the file in the working directory then you can execute what you want without loading the file if too big
with open('world_dev_ind.csv') as file_connected:
   file_connected.readline() # using the method readline() it allow to read a line of the connected document without loading it.
    
   
.split("-") # split for ex a list (Anne-lise) --> ("Anne", 'lise') 
    
np.repeat(x , times = 2)
test = np.repeat(['a','b'] , [2,4]) # differnetial repetition : output a,a,b,b,b,b
    
#### Summary / to keep in mind ###

import numpy as np
import package_name
conda import pakage_name.subpackage

np_array : COERCION TRUE --> 1 and FALSE --> 0

type() --> give the type of the variable
np.2d.shape = give the number of row/col

map(functtion, seq) # apply a function to each value of the seq

# Tips to count using groupby + agg([])
df_count = df_name.groupby('col').agg({'col_containing_value_to_count':'count'})




#pandas dataframe
df.shape #(rows,columns)
df.index #Describe index
df.columns #Describe DataFrame columns
df.info() #Info on DataFrame

df.count() #Number of non-NA values
df.name.unique() # works on pd series returns the unique entry of a table // nice to do it on a column and get the length with len

#basic operation on dataframe
df.sum() #Sum of values
df.cumsum() #Cummulative sum of values
df.min()/df.max() #Minimum/maximum values
df.idxmin()/df.idxmax() #Minimum/Maximum index value
df.describe() #Summary statistics
df.mean() #Mean of values
df.median() #Median of values

df.isna() # returns bool
df.isna().sum() # returns number of na (because True = 1)
df.isnull() # returns boolean when null



df.count() # counts the number of entry
df.['col_name'].value_counts() # count the number of entry PER each value !!
df.groupby('col_name').agg({'col_name2' : 'counts'}) #by applying  Groupby + agg(dict) you will have the COUNTS of entry for each groupby categories !!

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


#Concatenate multiple tiny dataframe into a big one (paste news rows below the other)
# Concatenate DataFrame chunk to the end of data: add new line of df_chunk into bigger table data
    data = pd.concat([data, df_chunk])  #in aa loop
    data = pd.concat([df_chunk1, df_chunk2,df_chunk3])
    
    
    
#### Loops in structures
BE CAREFULL the ORDER is CRUTIAL !!
## for a list enumarates() 1st is index, 2nd is value 
## for a dictionnaries .items() 1st get the KEY and 2nd returns the VALUE
## for a np.array np.nditer() returns all variables
## for a pd.dataframe .iterrows() 1st row_label and 2nd row content

for i in range(100):
for value in list_name () :
for index ,value in enumerates(list_name):
for key in my_dictionnary.key () :
for key, value in my_dictionnary.items():
for value in np.diter(np_array_name) :
for col_name in pd_df :
for row_label, row_content in pd_df_iterrows():
 pd_df.apply(function_name) # equivalent to for + .iterrows
 
 
 
 
 
 
 # Define count_entries()
 def count_entries(df, *args):
     """Return a dictionary 
     counts the occurence of each entry of a specific col of a df.
     key = unique entry in the col
     value = number of time they appear
     you can enter as many 'col_name' as you want at once"""
     
     
     #Initialize an empty dictionary: cols_count
     cols_count = {}
     
     # Iterate over column names in args
     for col_name in args: #to each i in the TURPLE args
     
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
 


#### merge and concat 
df1.merge(df1, on = 'ref_col', how = 'inner') # merge 2 df depending on the ref col
pd.concact([df1,df2,df3] , axis = 0) # paste multiple table on the top of each other (vertical = 0) or side by side (horizontal = 1) 
 
#### Query 
df_name.query( 'col_name1 == "facebook" and financial <= 90')


