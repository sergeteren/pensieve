# -*- coding: utf-8 -*-
"""
Created on Tue Feb 18 08:28:40 2020

@author: homka
"""
#
#number = 15
#number = abs(int(number))
#i = -1
#square = False
#while i <= number**(0.5):
#    i += 1
#    print(f'i: {i}, square: {number**(0.5)}')
#    if i*i == number:
#        square = True
#        break
#if square:
#    print('The square root of', number, 'is', i, '.')
#else:
#    print('', number, 'is not a perfect square.')
        
    
    
number = 15
number = abs(int(number))
i = -1

while i <= number**(0.5):
    i += 1
    print(f'i: {i}, square: {number**(0.5)}')
    check = i*i == number
    if check==True:
        square = True
        break
    else:
        square = False
        
if square:
    print('The square root of', number, 'is', i, '.')
else:
    print('', number, 'is not a perfect square.')