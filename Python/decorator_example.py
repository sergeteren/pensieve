# -*- coding: utf-8 -*-
"""
Created on Thu Feb  6 11:46:30 2020

https://www.programiz.com/python-programming/decorator
"""

#def first(msg):
#    print(msg)    
#
#first("Hello")
#print('1') 
#second = first
#print('2') 
#second("Hello")
#print('3') 






def inc(x):
    return x + 1

def dec(x):
    return x - 1

def operate(func, x):
    result = func(x)
    return result

operate(inc,3)
operate(dec,3)