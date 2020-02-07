# -*- coding: utf-8 -*-
"""
Created on Thu Feb  6 18:42:18 2020

@author: Julia
"""
#
#add = lambda x,y:x+y
#print(add(3,5))

#a = [(1, 2), (4, 1), (9, 10), (13, -3), (2,8)]
#a.sort()
#print(a)


def Cap(l):
    return l.capitalize()

def Low(l):
    return l.lower()

txt = "ZzxfrGrEEre"

c = list(map(Cap, txt))
print(c)

def fahrenheit(T):
    return ((float(9)/5)*T + 32)
def celsius(T):
    return (float(5)/9)*(T-32)
temp = (36.5, 37, 37.5,39)

F = map(fahrenheit, temp)
C = map(celsius, F)
print(F)