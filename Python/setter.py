# -*- coding: utf-8 -*-
"""
Created on Mon Feb 10 13:41:36 2020

@author: Julia
"""

class Person():
    def __init__(self, frst_name, last_name):
        self.frst_name = frst_name
        self.last_name = last_name
    @property
    def full_name(self):
        return '%s %s' % (self.frst_name, self.last_name)
    @full_name.setter
    def full_name(self, name):
        frst, last = name.split(' ')
        self.frst_name = frst
        self.last_name = last
        
customer = Person('Mary', 'Lou')

print(customer.full_name)
print(customer.last_name)

customer.full_name = 'Mary Schmidt'
customer.last_name

print(customer.full_name)
print(customer.last_name)