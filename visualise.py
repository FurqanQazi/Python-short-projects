import numpy as np
import matplotlib.pyplot as mt


def lineorscatter():

    x1 = [10,20,30,40,50]
    x = [15,25,35,45,55]
    y1 = [1,2,1,4,2]
    y = [2,1,5,3,2.5]

    mt.scatter(x,y, color = 'blue') #for dots 
    mt.plot(x,y, color = 'blue') # for line
    mt.scatter(x1,y1, color = 'red') #for dots 
    mt.plot(x1,y1, color = 'red') # for line
    mt.xlabel('X-axis') #name of x axis 
    mt.ylabel('Y-axis') #name of y axis 
    mt.title('My first line graph')
    mt.show()  # to display the graph without it, it wont display like print 
lineorscatter()
#---------------------------------------------------------------------------------------------------#

def bar():
    Sales = ['Car Sales', 'Bike Sales', 'EV sale', 'Miscellaneous']
    Worth = [1000000, 400000, 750000, 300000]

    mt.bar(Sales, Worth)
    mt.xlabel('Vehicle Categories')
    mt.ylabel('Value')
    mt.title('2024 Sales')
    mt.show()

#---------------------------------------------------------------------------------------------------#

def piechart():
    Sale = ['car Sales', 'sports car sales', 'Bike Sales', 'EV sale', 'Miscellaneous']
    percentile = [20,40, 25, 10, 5]

    mt.pie(percentile, labels=Sale, autopct='%1.1f%%')
    mt.title('2024 Sales')
    mt.show()



