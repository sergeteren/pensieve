# -*- coding: utf-8 -*-
"""
Created on Tue Feb 11 07:59:37 2020

https://book.pythontips.com/en/latest/map_filter.html
"""

items = [1,2,3,4,5]
squared = list(map(lambda x: x**2, items))
print(squared)


def multiply(x):
    return x*x

def add(x):
    return x+x

for i in range(5):
    value = list(map(lambda x: x(i), [add, multiply]))
    print(value)
    






number_list = range(-5,5)
less_than_zero = list(filter(lambda x: x < 0, number_list))
print(less_than_zero)




from functools import reduce
product = reduce(lambda x,y: x+y, items)
print(product)

