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






#def inc(x):
#    return x + 1
#
#def dec(x):
#    return x - 1
#
#def operate(func, x):
#    result = func(x)
#    return result
#
#print(operate(inc,3))
#print(operate(dec,3))




#def is_called():
#    def is_returned():
#        print("Hello")
#    return is_returned
#
#new = is_called()
#
##Outputs "Hello"
#new()

#
#
#def make_pretty(func):
#    def inner():
#        print("I got decorated")
#        func()
#    return inner
#
#def ordinary():
#    print("I am ordinary")
#    
#    
#ordinary()
#print("--------------------")
#pretty = make_pretty(ordinary)
#print("====================")
#pretty()








#def smart_divide(func):
#   def inner(a,b):
#      print("I am going to divide",a,"and",b)
#      if b == 0:
#         print("Whoops! cannot divide")
#         return
#
#      return func(a,b)
#   return inner
#
#@smart_divide
#def divide(a,b):
#    return a/b
#
#print(divide(2,5))
#print(divide(2,0))


def star(func):
    def inner(*args, **kwargs):
        print("*" * 30)
        func(*args, **kwargs)
        print("*" * 30)
    return inner

def percent(func):
    def inner(*args, **kwargs):
        print("%" * 30)
        func(*args, **kwargs)
        print("%" * 30)
    return inner

@star
@percent
def printer(msg):
    print(msg)
printer("Hello")

