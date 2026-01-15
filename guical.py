from glob import glob
import math 
from tkinter import * 
from numpy import number
from pyparsing import col 
from sympy import re 


rooot = Tk()
rooot.title('Calculator')

e = Entry(rooot, width = 35, borderwidth = 5)
e.grid(row = 0, column= 0, padx=10, pady = 10)

rooot.mainloop()