#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Apr  4 11:24:55 2024

@author: yanntapponnier
"""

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