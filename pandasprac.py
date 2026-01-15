import numpy as np 
import pandas as pd 
import os



d = pd.read_csv("E:\FUTURE CONNECT DATA\Python practice\Churn_modelling.csv")

print(d.head()) # first 5 rows 
print(d.tail()) # last 5 rows 

print(d.info()) 

print(d.describe())
print(d.columns) # give names of all the columns 

agee = d.sort_values('CreditScore') # sorts in ascending order 
print(agee)

print(d.Age) # specific column values 

specificdata = d[d['RowNumber'] == 10]

print(specificdata)

#create column 
d['RandomColumn'] = 'Random Data'

print(d.head(5))