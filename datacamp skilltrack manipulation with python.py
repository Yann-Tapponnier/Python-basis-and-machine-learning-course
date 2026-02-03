#!/usr/bin/env python3hhhhhhbbbbbbbbbbbbbbbbbbbn
# -*- coding: utf-8 -*-
"""
Created on Mon Apr  8 15:02:08 2024

@author: yanntapponnier
"""

https://app.datacamp.com/learn/skill-tracks/data-manipulation-with-python

#### Ressources :
    https://pandas.pydata.org/docs/user_guide/reshaping.html
    
    

Course : data-manipulation-with-python


#### Datacamp Data manipulation with Pandas ---------------------------------------------
#### Chapter 1 introduction to pandas

import pandas as pd

#Methods and attribute of pandas
.head() # vizuallistaion of 5 first line with col name
.info() # More info : col names / types / size etc but no vizualisation
.shape # (n_row, n_col)
.describe() # summary statistics (count is the number of non missing value
.values # all values in 2D  array

.columns # all colnames (index)
.index # all row numbers (index)





###*``
jkk, sorting and subsetingiukkkkk
# Sorting
.sort_values(["col_name1", "col_name2"], ascending = True) #

#Subseting columns
df_name['col_name'] #subseting 1 col as a serie
df_name[['col_name']] # subseting 1 col as a df
df_name[['col_name1, col_name2']]  # outside brackets subset a dataframe, inside brackets represent a list of string (here the col_names)
    # equivalent to
    selection = ['col_name1, col_name2']
    df_name[selection] # it is like there is the double brackets


   # ex: Sort homelessness by region, then descending family members
   homelessness_reg_fam = homelessness.sort_values(['region', 'family_members'], ascending = [True, False])
   # here we specify a serie of True, False of the same length of the list of col_names we wanted to sort.
   
   
# Subseting rows
df_name['col_name1'] < 50 # output boolean (true or false) --> subset row of the col 1 beeing under 50
df_name [df_name['col_name1'] <50 ] # subseting the df by usind the list of boolean !!

    #combination and / or  --> & / |
    # --> add parantheses to separate the 2 arguments  () & () 
    df_name [condition 1 & condition 2]
    df_name [(df_name['col_name1'] < 50) & (df_name['col_name2'] == 'brown') ]
    df_name [(df_name['col_name1'] < 50) | (df_name['col_name2'] == 'brown') ]
    
    # Equivalent to
    small_size = df_name['col_name1'] < 50
    eye_color = df_name['col_name2'] == 'brown'
    
    df_name[small_size & eye_color]
    
    # .isin() (remplace multiple 'or')
       # select by all the value in a list
       df_dark_eye = df_name[ df_name ['color'].isin(['black', 'brown']) ]




### New columns : ransforming, mutating, and feature engineering.
#Adding a new column from same df_operation
df_name['new_col_name'] = df_name['col_name1']+ df_name['col_name2'] # it create an new col with the addition of the existing "col_name1" and 2


        #ex : 
        
        # Create indiv_per_10k col as homeless individuals per 10k state pop
        homelessness["indiv_per_10k"] = 10000 * homelessness["individuals"] / homelessness["state_pop"]
        
        # Subset rows for indiv_per_10k greater than 20
        high_homelessness = homelessness[ homelessness['indiv_per_10k'] > 20 ]
        
        # Sort high_homelessness by descending indiv_per_10k
        high_homelessness_srt = high_homelessness.sort_values ('indiv_per_10k', ascending = False)
        
        # From high_homelessness_srt, select the state and indiv_per_10k cols
        result = high_homelessness_srt[['state','indiv_per_10k' ]]
        
        # See the result
        print(result)





#### Chapter 2 Summary Statistics
### Statistical Methods
.mean() # calculate the mean
df_name['col_name'].mean() # calculate the mean of a column

.sum()
.median()
.mod()
.min()
.max()
.var()
.std()
.quantile()
    .quantile(0.25) #return the 25th quantile 

.agg(function_name1) # you can execute a function and apply it to the table/column of your choice
    df_name['col_name'].agg(function_name)
    def iqr(column):
    return (column.quantile(0.75) , column.quantile(0.25))
    
    df_name["col_name"].agg(iqr) # will return the quantile 25 and 75 of the entire column
    
.agg([function_name1, function_name2])
    df_name[["col_name1", "col_name2"]].agg([iqr,fun2])

.cumsum() # output is a list with cumulative sum after each value of the column (1st is the 1st number itself and last the total sum)
.cummin() # print a list of number with min value encounter so far, updated with the new min at each new cell
.cummax() # print a list of number with max value encounter so far, updated with the new min at each new cell
.cumprod()
                   

### Counting 
.drop_duplicates(subset = ['col_name1', "col_name2"]) # take the unique entry corresponding to 1 or multiple column
 # BE CAREFULL : unique() takes only 1 serie in account but here we can specify multpile column as an entry
 # ex : I want the unique dogs the vet have in her database
     #just by name it is not sufficient because multiple dogs are called by the same name !!!
     dogs.drop_duplicates(subset = ['name', 'date_of_birth', 'owner_name']) #--> much better !
         #ex: Subset the rows where is_holiday is True and drop duplicate dates
         holiday_dates = sales[sales['is_holiday'] == True ].drop_duplicates(subset = 'date')

.value_counts() # count the number of each entry in a columns
.value_counts(sort= True) # count the number of each entry in a columns and sort the output
.value_counts(normalize = True) # gives the proportion of each entry instead of the counts




### Gouped summary statistics
.groupby('col_name') # allow to generate all the groupe by this variable.
    # SUUUUUPER pouwerfull when combined with .agg and statistics.
    df_name.groupby(['col_of_grouping_by1','col2'])['col_to_make_stats_on'].agg([fun1,fun2,stat3])
        #Ex:
        dogs.groupby('color')['weight'].agg(mean) 
        dogs.groupby(['color','breed'])[['weight', 'height']].agg([mean,std,max,min])
        # it will automatically calculate the stats mean std max min of the weight and height of the dog by categories of color and subclass breed !!!
# when used with multiple measure variables, it represent it as branches or sub-categories



### Pivot Tables
# it is another way to calculate group summary statistics
.pivot_table(values = 'col_to_make_stats_on',
              index = 'col_of_grouping_by') # default = mean

df_name.pivot_table (values = 'col_to_make_stats_on',
                      index = 'col_of_grouping_by',
                      aggfunc = median) # or multiple [mean, median]

df_name.pivot_table(values = 'col_to_make_stats_on',
                      index = 'col_of_grouping_by',
                      columns = 'col_of_grouping_2', # reprsentation  will be the columns of the output table...
                      aggfunc = median,
                      fill_value = 0, # to replace NA by some value. here 0
                      margins = True )  # creat a last column with mean of the total columns and rows.











#### Chapter 3 Slicing and indexing Dataframes 
### Explicit indexes
.columns # all colnames (index)
.index # all row numbers (index)

.set_index('col_name') # move a col  to name index (row_name)
.reset_index() # do the opposit, the name_index become again a col
    .reset_index(drop = True) # delete the name_index instead of making it a col
.loc['index_col_name1'] # .loc allow to select by row name or index !!!
    loc[['index_col_name2', 'index_col_name2']]

.set_index(['index_col_name1', 'index_col_name2']) # set index in multi layer. index_col_name2 in nested in index_col_name1 = 2 is a sub category of 1.
    .set_loc[["index_col_name1_1","index_col_name1_2"]] # select  rows from multiple index category 1
    .set_loc[["index_col_name2_1","index_col_name2_2"]] # select rows from multiple index category 2
    .set_loc[[("index_col_name1_1", "index_col_name2_1"), ("index_col_name1_2", "index_col_name2_2")]] # TUPLE !! here you specify tuple to select on both index at once.

.sort_index() # sort outer to inner level to ascending
    .sort_index(level = ['index_col_name2' , 'index_col_name1'], ascending = [True, False]) # here forced to sort from inner then outer, in ascending then descending order.
                                                                                # so in that case the col_name2 (inner) will be ascending (True) and col_name1 (outer) Descending (False)
    #ex :
        # Index temperatures by country & city
        temperatures_ind = temperatures.set_index(['country', 'city'])
        # List of tuples: Brazil, Rio De Janeiro & Pakistan, Lahore
        rows_to_keep = [('Brazil', 'Rio De Janeiro'),('Pakistan', 'Lahore')]
        # Subset for rows to keep
        print(temperatures_ind.loc[rows_to_keep])
        
    # BE CAREFUL !!!!
    It violate tidy format : index do not have their own col
    syntaxe is different from the rest of dataframe !! more complexe
    
    
    
    
    
### Slicing and subseting using .loc & .iloc
Slicing : .loc['first':'last']
YOU CAN ONLY SLICE IF : sorted !! .sorted_index()
                        unique entry !!! # --> ex : index = country with multiple city. 
                                         # the entry country will be multiple so you cannot sort on it alone
                                         #Double indexing : country / city, now you can because each line is a unique combinaison of both !!!
                        
                        
Be carefull : loc syntax is different !!
    list_name[1:3] # 1 is the 2nd element and 3 is the 4th not included !!!!
    df_name.loc['AAAA':'RRRRR'] # Both are included !!! 
    df_name.loc[] DOES NOT WORK TO SLICE ON INNER LEVEL 
    WORST !!!!! NO ERROR MESSAGE
    
df_name.loc['AAAA':'RRRRR'] #slicing row_name
df_name.loc[: , 'col_name1':'col_name2'] # all rows and from col1 to col2
df_name.loc[["index1:index2"], ['col_name1':'col_name2']]
    
    # case of multiple level : tuple then col_name
    df_name.loc[("labrador", "brown"): ('rotweiler', 'black'), 'col_name1':'col_name2')
    
    # case of date as index
    df_name.loc["2014-08-25" : "2015-09-31"] # specific dates
    df_name.loc['2014' : "2015"] # PARTIAL date works !!! from all 2014 to all 2016
    df_name.loc['2013-04' : "2015-03-14"] # you can be partial as you want.
        #BE CAREFULL : partial dates DO NOT WORK with boolean. '2014' means 2014-01-01 only !!!!
        temperatures_bool = temperatures[(temperatures['date'] >= '2010-01-01') & (temperatures['date'] <= '2011-12-31')]

# .iloc[]
BE CAREFULL it is index : starts at 0 and last NOT included !!!
df_name.iloc[1:4, 4:5] # row index then col index 
df_name.iloc[1:4] # only rows
df_name.iloc[:, 4:5] # only columns



### Working with pivot table
#to convert a date_column strings to datetime value and extrat component
df['date_column'] = pd.to_datetime(df['date_strings'])

df_name["column"].dt.component  # To have access to date component 
    df_name['date'].dt.year
    df_name['month'] = df_name['date'].dt.month # create a column 'month' filled with the month coming from 'date' (format : 1 form January etc)

# subset and slice the pivot table as usual !! super powerfull because row and col are both informative.
df_pivot_name['index_name1':'index_name2', 'col_name1' : 'col_name2']

# The statisitcs can be calculated vertically or horizontaly : accross "index" or accross "columns". 
df_pivot_name.mean(axis = "index" ) or "columns" # 

        # Usefull exemple : 
            import pandas as pd
            temperatures = pd.read_csv('temperatures.csv', index_col=(0))
            
            # Add a year column to temperatures
            temperatures['year'] = temperatures["date"].dt.year 
            
            # Pivot avg_temp_c by country and city vs year
            temp_by_country_city_vs_year = temperatures.pivot_table (values = 'avg_temp_c', index = ['country','city'], columns = 'year')
                #here index are multiple level : country (outer) city (inner) VS year (columns newly created !)
            print(temp_by_country_city_vs_year)
            
            # Subset for Egypt, Cairo to India, Delhi, and 2005 to 2010
            temp_by_country_city_vs_year.loc["Egypt" : 'India']
            temp_by_country_city_vs_year.loc[("Egypt", 'Cairo'): ('India', 'Delhi'), 2005 : 2010]   


# The statisitcs can be calculated vertically or horizontaly : accross "index" or accross "columns". 
df_pivot_name.mean(axis = "index" ) or "columns" # 
            
# Get the worldwide mean temp by year
            mean_temp_by_year = temp_by_country_city_vs_year.mean(axis = 'index')
            
            # Filter for the year that had the highest mean temp
            print(mean_temp_by_year[mean_temp_by_year == mean_temp_by_year.max()])
            
            # Get the mean temp by city
            mean_temp_by_city = temp_by_country_city_vs_year.mean(axis = 'columns')
            
            # Filter for the city that had the lowest mean temp
            print(mean_temp_by_city[mean_temp_by_city == mean_temp_by_city.min()])






#### Chapter 4 creating and visualizing pandas dataframe
import matplolib.pyplot as plt
you can add customisation (title = 'blabla') or later
plt.title('blablabla')


# reminder of different plots
plt.show() # to actually plot the graph
plt.clf() # to clean the data of the ongoin plot and beeing able to plot another one.

df_name.plot() # line plot by default
df_name.scatter () or df_name.plot(kind = "scatter")
df_name.hist()
    df_name['col_name'].hist(bins = 10)

df_name.plot(x = 'col_name_to_plot_on_x_axis'
             y = 'col_name_to_plot_on_x_axis'
             kind= 'bar', 'scatter' , 'line'
             tittle = 'blablablabla',
             rot = 45 , # rotation of the x-label
             alpha = 0.8, # transparency between 0 and 1  
             )
#Axis Adaptation
plt.xscale('log') # x axis in log scale 

plt.xlabel('blabla')
plt.ylabel()
plt.title()
 
plt.yticks([n0,n1,n2,n3....nn], # value of Y axis / from n to nn
           [a,b,c,d,e,...,x])  # LABEL of Y value / giving a second list of the same lenght transform it as labels
plt.xticks(tick_val,
           tick_lab)
                 
plt.text() # add text on the graph at the right place if it correspond to something !
plt.grid(True) # add grid on the graph   
plt.legend(['a_serie', 'b_serie'])   
    

# we can cumulate plot and customization plt.blabla  until plt.show()
df_name['col_name1'].plot(kind = hist)  
df_name['col_name2'].plot(kind = hist)
plt.legend(['a_serie', 'b_serie'])  
plt.show

                    ex : # Get the total number of avocados sold on each date
                         import matplotlib.pyplot as plt
                         import pandas as pd
                         import pickle
                             # Load the .pkl file
                             with open('avoplotto.pkl', 'rb') as f:
                                avocados = pickle.load(f)
                        
                         nb_sold_by_date = avocados.groupby('date')['nb_sold'].sum()
                         nb_sold_by_date.plot() #lineplot of total sell per day
                         plt.show()
                         
                        
                        # weird pick in the data, I want to isolate the pattern (weekend ? fest ? )
                        avocados_date = avocados
                        avocados_date['date'] = pd.to_datetime(avocados_date['date']) # transform date from string to datetime format
                         
                         avocados_date['month'] = avocados_date['date'].dt.month # creat a new col with month to group by or pivot table
                         avocados_date['year'] = avocados_date['date'].dt.year # creat a new col with month to group by or pivot table
                         
                         #Pivot table per month to see if there is a monthly perturbation
                         a_d_p = avocados_date.pivot_table(values = 'nb_sold', index= 'month' ) #pivot table cumulate the month of each years !!
                         a_d_p.plot()
                         plt.show()
                         
                         #Spliting year by year because it took the mean of each months of all years 
                         a_d_p2 = avocados_date.pivot_table(values = 'nb_sold', index= 'month', columns='year' ) #pivot table cumulate the month of each years !!
                         a_d_p2.plot()
                         plt.show()
                         
                         # checking with max to see if the mean did not attenuate the phenomenen
                         a_d_p3 = avocados_date.pivot_table(values = 'nb_sold', 
                                                            index= 'month', 
                                                            columns='year',
                                                            aggfunc = max,
                                                            margins = True)
                         print(a_d_p2)
                         print(a_d_p3)
                         a_d_p3.plot()
                         plt.show()


    #Course ex : 
        # Modify bins to 20
        avocados[avocados["type"] == "conventional"]["avg_price"].hist(alpha=0.5 , bins = 20)
        # Modify bins to 20
        avocados[avocados["type"] == "organic"]["avg_price"].hist(alpha=0.5, bins = 20)
        # Add a legend
        plt.legend(["conventional", "organic"])
        # Show the plot
        plt.show()
                            




### Missing value
.isna() # return a boolean df with True or False if is miss a value.
.isna().any() # return true of false per variable (col)
.isna().sum() # As True = 1 return the number of NaN per variable (col) 

.dropna() # delete the line containing NA : BE CAREFULLL if it miss too many!!
.fillna(0) # remplace missing value with 0





### Creating Dataframe
#from a list of dictionnary
df is built row by row
# ex: each key will be the col_name to add the value in.
    list_of_dict = [
        { 'name' : 'Brian',
          'sex' : 'male',
          'height' : 1.85,
          'weight' : 80.9
            },
        
        {'name' : 'Sonya',
         'sex' : 'female',
          'height' : 1.65,
          'weight' : 60.7
            }
         ]
df_name = pd.DataFrame(list_of_dict)


#from a dictionnary of list
df is built column by column
#ex : each key will be the col_name, values are list representing all the value of the col at once.
    dict_of_list = {
        'name' : ['Brian','Sonya'],
        'sex' : ['male','female'],
        'height' : [1.85,1.65],
        'weight' : [80.9, 60.7]
        }

df_name = pd.DataFrame(dict_of_list)


### Reading and creating CSVs
#reading
df_name = pd.read_csv('path/name.csv', 
                      sep = ',',
                      index_col=(0))
df_name.to_csv('path/name.csv',
               sep= ",",
               )




#### Reshaping data with pandas --------------------------------------------------------
#### Chapter 1 introduction to data reshaping

### wide and long data format
Shape is the way data are stored : human readable != suitable for statistical analysis

# WIDE FORMAT : interested in EACH OBSERVATION  and all variable
classical dataframe : row = observation / col = variable
# Only 1 row for 1 observation. 
--> Can contain missing value / Na
--> Good for human readability
--> no repetition

# LONG FORMAT : interested in EACH VARIABLE of observation
# multiple row per observation, 1 row per variable
--> allow to have multiple level indexing then 1 variable
--> NO missing value. (because if there is no value, there is 1 line less for that observation.)
--> better for statistics
--> Tidy data / better summarize / Key:value pairs
    --> PERFECT for advanced graphics analysis (tidyverse to ggplots2)


# Transposing
.transpose()
invert Rows and columns

 #ex : set 'name' as index, keep only height and weight then transpose.
     fifa_transpose = fifa_players.set_index('name')[['height', 'weight']].transpose()




### Pivot
#from long to wide :
    # relation between 2 variable
    # time serie
    # operation requiering var to be unique

    # Index/column pair must be unique


.pivot(index = , columns = , values =  )
# what will be the index / columns and values
.pivot(index = , columns = , values = ['record1', 'record2']) # it will creat a hierachical column index
--> If you do not specify the values, it will take it all
        #ex : of output hierachical column index
        
            fifa_pivot = fifa_no_rep.pivot(index ='name', columns = 'movement', values= ['overall','attacking']) 
            
                                        overall                  attacking                 
            movement          dribbling passing shooting dribbling passing shooting
            name                                                                   
            Cristiano Ronaldo        89      82       93        84      83       89
            L. Messi                 96      92       92        88      92       70

# .drop in case of duplicate row
.drop(5, axis = 0 or 'index') # drop row 6th with index 5
.drop(2, axis = 1 or 'columns')# drop col 3th with index 5




### Pivot Tables = summaries statistics
.pivot_table(index='futur_row', # can be multi level [futur_row', 'sub_category']
             columns='futur_col',# can be multi level [futur_col', 'sub_category']
             values='measures', 
             aggfunc= function ,# default function = mean
             margin = True ) # apply the function to each row and col of the output pivot_table

            aggfunc = 'count' # COUNT the number of entry in the category ! nice to have an effectif

# How to choose between pivot and pivot tables : 
    - Does the entry table have multiple index/column pair?
    - Multi index ?
    - Do I need summary statistics ?

--> If you do not specify the values, it will take it all




#### Chapter 2 Converting Between Wide and Long Format 
### Reshaping with melt : From wide to long

OUTPUT of melt is 3 columns: 
    id_vars = index in single or muliple level
    variable melted
    values

df_name.melt (id_vars = ['col_name1', 'col_name2']) # identifier Variables : will become the multilevel indexes
# like this ALL THE OTHER VAR will be MELTED in the VARIABLE column
# then all the corresponding value in value column

df_name.melt(id_vars = ,
             value_vars = ['col_name3', 'col_name4'], # if you specify the var of interest to be MELTED, it will discard the other !!
             var_name = "futur_colname_of_variable_melted", # specify the futur col_name you want // IF not specified, it will melt ALL the remaining columns
             value_name = 'futur_colname_of_value' )   # specify the futur col_name you want


                  #Ex:
                    #Original df
                    print(books_gothic)
                    # Assign the name number to the new column containing the values
                    books_ratings = books_gothic.melt(id_vars=['title', 'authors', 'publisher'], 
                                                      value_vars=['rating', 'rating_count'], 
                                                      var_name ='feature', 
                                                      value_name='number')
        
                    # Print books_ratings
                    print(books_ratings)



### Wide to long function
allow to keep multiple value_column !!!

pd.wide_to_long(df='df_name' , 
                stubnames = 'commun_part_of_the_colname1, 2 n', #prefix or part of the name in commun of the columns you want to melt the value of / ex weight inthe case of weight_2020 weight_2021
                i= "col_name_unique_id", # column you want to use as a unique identifier / index
                j= "name_new_col",  #to store suffix of part that differs of / ex year in case of weight_2019, weight_2020
                sep ='_', # by default = nothing, separator between prefix and sufix : '_' in case of weight_2020
                suffix = '\w+') # by default suffix= numerical / here '\w+' means that the suffix is word.

It will melt the columns that have the same 'stubnames'together
It will copie/multiply the 'i' column

                    #Ex:
                        #originale DF
                        print(books_brown)
                        # Specify that wide columns have a suffix containing words
                        the_code_long = pd.wide_to_long(books_brown, 
                                                        stubnames=['language', 'publisher'], 
                                                        i=['author', 'title'], 
                                                        j='code', 
                                                        sep='_', 
                                                        suffix='\w+')
                        
                        # Print the_code_long
                        print(the_code_long)




# Save the index
#in case the index is important, you can save it deplacing it in a column.
    books_hunger.reset_index(drop=False, inplace=True)


### Working with string columns
##spliting
df_name['col_name'].str.split (':') # it will split the string using ':' --> return a list 2 part (before after the ':') for each row.
df_name['col_name'].str.split (':').str.get(0) # return the 1st element of the newly generated list / before the ':'
df_name['col_name'].str.split (':', expand = True) # return dataframe with 2 column before and after the split ':'

    # add to the original df :
    df_name[['col_name1-1','col_name1-2' ]] = df_name['col_name1'].str.split(':', expand = True) # add in col1-1, 1-2 the content of dataframe generated by spliting the string contained in col_name1
 
        
## Concatenate : .cat()
df_name['col_name1_1'].str.cat(df_name['col_name1_2'], sep=' ') #concatenate the str of col1_1 and 1_2 using sep' '
                    # return the list of fused str.
    #add to the original df
    df_name['col_name1']  = df_name['col_name1_1'].str.cat(df_name['col_name1_2'], sep=' ')

#doing it on the index :.index
    .index.split()
    #get a multilevel index directly
    df_name.index = df_name.index.str.split('-', expand=True) #because expand return df with 2 col of str (before after the split symbol)
    
    .index.cat()
    #add the string of the index to the str of a col
    df_name.index = df_name.index.str.cat(df_name['col_name'], sep='-') # concat the index-col-name str. ex : tittle-year/title-subtitle



# .cat with a list
    #we can use the .cat with a col + external list of same number of element...
    df_name['col_name1']  = df_name['col_name1'].str.cat(new_list, sep=' ')
        ex : add serial number
        seq = np.repeat(str(range(1:3), n_times)
            df['gene'] = df['col1'].str.cat(seq,sep='_') # add 1 2 3 to each gene like it is the 3 replicates.


    #ex :
        # Concatenate the title and subtitle separated by "and" surrounded by spaces
        hp_books['full_title'] = hp_books['title'].str.cat(hp_books['subtitle'], sep =" and ") 
        
        # Split the authors into writer and illustrator columns
        hp_books[['writer', 'illustrator']] = hp_books['authors'].str.split('/', expand=True) 
        
        # Print hp_books
        print(hp_books)




    #ex : final
        # Split main_title by a colon and assign it to two columns named title and subtitle 
        books_sh[['title', 'subtitle']] = books_sh['main_title'].str.split(':', expand=True)
        
        # Split version by a space and assign the second element to the column named volume 
        books_sh['volume'] = books_sh['version'].str.split(' ').str.get(1)
        
        # Drop the main_title and version columns modifying books_sh
        books_sh.drop(['main_title', 'version'], axis=1, inplace=True)
        
        # Reshape using title, subtitle and volume as index, name feature the new variable from columns starting with number, separated by undescore and ending in words 
        sh_long = pd.wide_to_long(books_sh,stubnames='number',
                                    i=['title', 'subtitle','volume'],
                                    j='feature',sep='_',suffix='\w+')
        
        # Print sh_long 
        print(sh_long)



#### Chapter 3 stacking and unstacking dataframe
### Reshape dataframe index
###Set multilevel index 

# Using columns
df_name.set_index (['col_name1','col_name2'], inplace=True) # inplace = modify directly the original df,
    # inplace means that you modify the original df directly
    df_name2 = df_name1.set_index = (['col_name1','col_name2'], inplace = False) # save the modif in df2 without altering df1 

# Using list of list (array)
new_array = [['yes', 'no', 'yes'], ['no', 'yes', 'yes']] 
 df_name.index = pd.MultiIndex.from_arrays(new_array, names=['outer_name', 'inner_name']) # it will be the col_index_name
 
     # Ex for index and column
     #First we generate the multi level indexing for index and columns separtly
     index = pd.MultiIndex.from_arrays([['Wick', 'Wick', 'Shelley', 'Shelley'],
                                    ['John', 'Julien', 'Mary', 'Frank']], # generate the multiIndex 
                       names=['last', 'first'])                           # names = is an attribute of the MiltiIndex function
     
     columns = pd.MultiIndex.from_arrays([['2019', '2019', '2020', '2020'],
                                      ['age', 'weight', 'age', 'weight']],
                         names=['year', 'feature'])
     #then we associate it with the data
     patients = pd.DataFrame(data, index=index, columns=columns) #associate it to the data
     patients
                 year        2019        2020
                 feature  age weight  age weight
           last    first
           Wick     John   25     68   26     72
                  Julien   31     72   32     73
        Shelley     Mary   41     68   42     69
                   Frank   32     75   33     74
        



### .stack() : from column to index
# By default : Take the inner-most level of column to add it at the inner-most index level / can be just col name !!
# level of origine and destination can be set.


df_stacked = df_name.stack()
df_stacked = df_name.stack(level = 0) # 0 beeing the outer-most
df_stacked = df_name.stack(level = 'index_level_name')

            Ex :
                # Predefined list to use as index
                new_index = [['California', 'California', 'New York', 'Ohio'], 
                             ['Los Angeles', 'San Francisco', 'New York', 'Cleveland']]
                
                # Create a multi-level index using predefined new_index
                churn_new = pd.MultiIndex.from_arrays(new_index, names=['state', 'city'])
                
                # Assign the new index to the churn index
                churn.index = churn_new
                
                # Reshape by stacking churn DataFrame
                churn_stack = churn.stack()
                
                # Print churn_stack
                print(churn_stack)


### Unstaking : .unstack() from index to column
.unstack() # the inner-most index level move a the inner-most column level
.unstack(level = 0 or 1 or n)
.unstack (level = 'index_level')

#.stack() et .unstack()  sort the data
.unstack ().sort_index(ascending = False) # by default it sort ascending the stack argument



### Rearangin multiple levels at once
# swap work only on the same "side" indexing --> index VS index or col_name/col_name
.swaplevel(0,2)
.swaplevel("index_name1", "index_name2")
.swaplevel('col_index1','col_index2')

# Multi stack and unstack at once :
    # you juste need to specify a list.
    # Number / 'name'
.stack(level = [0,2] axis= 1)
.unstack(level = ["balbal",'bloo'] axis= 0) 



### Handaling missing data when stacking
#Particlualy true when unstacking !
.unstack(level = , fill_value = '0' / 'blabala' ) # you can specify the filing value

BE CAREFULL

.stack (dropna = False)  # by default the .stack have dropna = True !!
.stack(dropna =False ).fillna(0)





#### chapter 4 Advanced Reshaping 
### reshaping and combining data
we can apply the stats we want after a reshaping :
    
    print(obesity)
    # Unstack the first level (year) and calculate the mean of the columns
    obesity_general = obesity.unstack(level=0).mean(axis=1) # output will be the mean of columns (axis 1) so the mean per year after unstacking
    obesity_general = obesity.unstack(level=[1,2]).mean(axis=1) # by unstacking (sex/year = 1,2) it remains only country. mean in that case will return the mean per country

.diff(axis = 1,  # allow to calculate the diff between 2 columns
      period = 2)# allow to calculate the diff between 2 columns separated by 1 other  : 1 VS 3 and 2 VS 4


# application in serie 
    median_obesity = obesity.stack().median(axis =1).unstack()
        # here stack() will transfert the most inner level on col in index 
            #then calculate the median of col (axis=1)
                # then you unstack the result and present the median in wide table
            


    # Stack country level, group by country and get the mean
    obesity_mean = obesity.stack(level='country').groupby('country').mean()





#### Transforming a list-like column 
.explode() / .merge()

list-like column is a columns where the value are list of value

#.explode()
. explode() #allow to explode / split the value in multiple rows
df_name['col_name'].explode() # output = pd serie with all value  BUT the original index are kept

#.merge()
.merge() #merge will merge a new column line by line)
cities_explode = cities['zip_code']
cities[['city', 'country']].merge(cities_explode,    #merge will merge a new column line by line
                                  left_index=True,   # left_index = True : means to keep the index from df on the left
                                  right_index=True)  # right_index = True : means that you need to keep the index from the added column also

#Or we can do it directly without merging !!!
df_name = df_name.explode('col_name') 

#exemple : zip code is now column of ',' coma-separated values

.str.split(',') # split strings and return Dataframe !
.assign() #allow to assign value to column

cites.assign(zip_code=cities['zip_code'].str.split(',')).exploded('zipcode') # now they are on a column based you can exploded to row 


### Regarding nested data in dataframe
JSON format = Java-Scripts Object Notation
--> nice to read and easy for machine to generate !!!
--> nice for API and data-interchage format
writing looks like dictionnary

# if to complex structure :
from pandas import json_normalize
json_normalize(df_name) # it flaten the data into a dataframe
     col_name.sub_col # the nested data are represented by '.'

json_normalize(df_name, 
               sep ='_', # choose the sep you want to indicate the nested level
               record_path = 'name', # when multi nested level, you specify the level you want to break the data
               meta = ['name1','name2'] # tels which col you want to add after your record_path. --> the rest will be droped.
               ) 

# complexe nested dataframe structures
json.loads() #convert a json str to a python dict
books = collection['books'].apply(json.loads).apply(pd.Series) # first you transform the str to python dict then convert it again in pd.series
    collection = collection.
    columns='books') 
    pd.concat([collection, books], axis=1) # now you can concatenate the series in columns 

    books = collection['books'].apply(json.loads).to_list() # json.loads transform str to python dict
    books_dump = json.dumps(books) # .dumps : Convert list into a JSON
    new_books = pd.read_json(books_dump) # read.json allow with pd. to read the json format and convert it directly to a dataframe
    new_books






#### Joinning data with pandas ------------------------------------------------------
#### Chapter 1 Data merging Basics

Merging = Joinning

#Innner Join  .merge() by default will be inner-Join 
# inner-join will keep only the matching rows present in BOTH table !!! you will loose some from the right and the left df !

df_name_output = df1.merge(df2, on = 'shared_col_name') # output is 1 dataframe starting with df1 columns then df2 columns
# If 2 col have the same name, they will by attributed a suffix : col_name_x, col_name_y by default.
df_name_output = df1.merge(df2, 
                           on = 'shared_col_name',
                           suffixes  = ['_blabla','_blibli']) # you can change the suffixes added




###  One to many relationship
# one to one relationship = 1 row to 1 row --> like the inner join
# One to many = 1 row in the 1st table correspond to 1 or many rows in the second. --> generates copies of the info of 1 table.
SAME code :
df_name_output = df1.merge(df2, 
                           on = 'shared_col_name',
                           suffixes  = ['_blabla','_blibli'])
    
#ex to count the number of a category
    # Merge the licenses and biz_owners table on account
    licenses_owners = licenses.merge(biz_owners, on  = "account")
    # Group the results by title then count the number of accounts
    counted_df = licenses_owners.groupby('title').agg(count()).agg({'account':'count'}) #here groupby will generates automatically the count column
                                                                                        # .agg() will call function. butt here you ask a subset of data in a dict with 2 column only.


    df.['col_name'].value_counts()


# merging using mulitple columns
# In some case it can be source of error to like only with 1 column : ex 'name' there are homonyns
df_name_output = df1.merge(df2, 
                           on = ['shared_col_name1','shared_col_name2'],
                           suffixes  = ['_blabla','_blibli'])


# Merging multiple Dataframe
df1.merge(df2, on='col') \ # \ can be used to continu code below !!!
     .merge(df3, on='col') \
     .merge(df4, on='col')

            # ex : NICE WAY TO WRITE FILTERING CRITERIA + .loc
                # Merge the ridership, cal, and stations tables
                ridership_cal_stations = ridership.merge(cal, on=['year','month','day']) \
                							.merge(stations, on='station_id')
                
                # Create a filter to filter ridership_cal_stations
                filter_criteria = ((ridership_cal_stations['month'] == 7) 
                                   & (ridership_cal_stations['day_type'] == 'Weekday') 
                                   & (ridership_cal_stations['station_name'] == 'Wilson'))
                
                # Use .loc and the filter to select for rides
                print(ridership_cal_stations.loc[filter_criteria, 'rides'].sum())
                    #it is the same as whitout .loc 
                    print(ridership_cal_stations[filter_criteria]['rides'].sum())
                    
                    
# with 2 different col_name : 
df_name_output = df1.merge(df2, 
                            how = 'right' or 'left',
                            left_on = 'left_df_col_name1',
                            right_on = 'right_df_col_name2')               
                    
                    
                    
#### Chapter 2 Merging table with different join Types
### Left Join
# Return all row of left df + only the one that match in the right.
df_name_output = df1.merge(df2, 
           on = ['shared_col_name1','shared_col_name2'],
           suffixes  = ['_blabla','_blibli'],
           how = 'left') # here you specifies the left method. By default it will be inner join.
                    
                    
                    
                    
### Right Join
# Return all row of right df + only the one that match in the left.
df_name_output = df1.merge(df2, 
                           on = 'shared_col_name1',
                            how = 'right')
                                 
### Outer Join
#Return only the row that are NOT in commun (spe df1 + spe df2)
df_name_output = df1.merge(df2, 
                           on = 'shared_col_name',
                            how = 'outer',
                            suffixes  = ['_blabla','_blibli']) # add suffixes to the shared name col to remember the df of origine
                    
                    
                    
### CROSS Join
#return a cartesian product of the tables : it distribute all entry of 1 times the other... 


                
### Merging a table to itself
You can merge a table to itself if there is some kind of :
    hierachie 
    sequelin the data.
ex : movie with column sequel --> in sequel column, the name of a new movie is there.
                    

                    
                    
    #ex : Here we merge table to place the movie in the same columns with its sequel to be able to calculate which of the 2 make more money !!
        # We merge the table on itself but aligning the id with sequel_id !!
        # It generates 2 column 'financials' with orginal movie and sequel --> you can make the difference. 
        
        # Merge sequels and financials on index id
        sequels_fin = sequels.merge(financials, on='id', how='left')
        
        # Self merge with suffixes as inner join with left on sequel and right on id
        orig_seq = sequels_fin.merge(sequels_fin, how='inner', left_on='sequel', 
                                     right_on='id', right_index=True,
                                     suffixes=('_org','_seq'))
        
        # Add calculation to subtract revenue_org from revenue_seq 
        orig_seq['diff'] = orig_seq['revenue_seq'] - orig_seq['revenue_org']
        
        # Select the title_org, title_seq, and diff 
        titles_diff = orig_seq[['title_org','title_seq','diff']]
        
        # Print the first rows of the sorted titles_diff
        print(titles_diff.sort_values('diff', ascending = False).head())
                    
                    
                    

                    
#### Merging on Index                               
#--> Work exactly the same except that you specify the name of the index instead.
# left_on, right_on works 
#  
df_name_output = df1.merge(df2, 
           on = 'index_name',  # or ['index_name1', 'index_name2] When multi level indexing
           suffixes  = ['_blabla','_blibli'],
           how = 'left', 
           right_index = True)    # specify if you want to keep the right index or not (False will keep the left index.)         
                    
                    
                    
#### Chpater 3 Advanced Merging and Concatenating
                    
##### Filtering Join
#Semi Join
Identical to Inner-join BUT returns only the left table (after filtering)            
--> Do a left join, then get the left only list (with indicator) and subset it from the total with .isin
        # Do a left join 
        df_merged = df1.merge(df2, on='Col1', 
                              how='left',
                              indicator=True) # GENERATE a column '_merge' indicating if it exist in the left / both / right
        
        # Select the id column where _merge is left_only
        list_in_left = df_merged.loc[df_merged['_merge'] == 'left_only', 'ref_col']
        
        # Get df1 not present in df2
        print(df1[df1['ref_col'].isin(list_in_left)])
                          
        
# Anti-Join (anti-semi join)
Return the row that are NOT in commun but returns only the content of left table.


  
  
  
#### Vertical concatenate
#Vertical = add new row
#Horizontal = add new col
concat( [df1, df2, df3])     # Vertical concat by default 
concat( [df1, df2, df3], 
               axis = 0,             # 0-->  vertical concact / 1--> horizontal concat
               ignore_index = True,  # if you ignore the index, it will generate index from 0 to n-1.
               keys = ["id1",'id2','id3'], # add multilevel indexing to mark the origin of 3 orgininal df. ONLY WORKS with ignore_index = False !!
               sort = True,
              # You can concat() even if colname are not all the same. it will add 'nan' values.
               join = 'inner',      # add join = 'inner' to NOT include the non commun columns
                                    # add join = 'all' to include all column                  
               ) 
  

### Verifying the integrity
merge : main error is to generate a one_to_many merge --> result is duplicates that you do not know !!!
concat : main error is duplication because row exist in both table.
  
df1.merge(df2, on ='col',
          validate = 'one_to_one') # check if the output is really corresponding to a df 'one_to_one' : if not error message.
                     'one_to_many'
                     'many_to_one'
                     'many_to_many'
  
pd.concat([df1, df2, df3],
          verify_integrity = True) # flase by default / True --> check if the is duplicat index only (no value in column)
  



#### Chapter 4 Merging Ordered and Time-Series Data
### Merge_ordered() --> particularly usefull for time serie !
# merge and order at once on the ref_col
#by default = OUTER join !! = not in commun
# can fill missing value --> nice for machine learning

pd.merge_ordered (df1,
          df2, 
          on = 'col',
          how = , # outer = default
          suffixes =,
          fill_method = 'ffill') #ffill : forward fill the missing value with the previous value in the column !





### merge_asof() --> nice for time-series
ONLY WORK on SORTED / ORDERED data
it merge like a left join on the CLOSEST VALUE of the column even if it is not exactly the same !!


pd.merge_asof(df1, df2, 
              on=['col'], # DATA MUST BE ORDERED
              suffixes=('_bla','_bli'),
              direction = 'backward' # default = closest value not greater than left table value
                          'forward' # closest value not smaller than the left table value
                          "nearest" # closest



### Selecting data from query()
.query('specify your statement !!')
df_name.query ( 'col_name <= 90') # will return all the row maching the statement
df_name.query ( 'col_name <= 90 and col_name >=12' ) # boolean works !!
df_name.query( 'col_name1 !=0 or (col_name == "BLABLA" and col_name >=12)') # combination of boolean : the and is in paranthesis( ) to specify the 'or' correctly

BE CAREFULL when specifying string you need to add the other type of ""
social_fin.query( 'company == "facebook" and financial <= 90')

















































































