# -*- coding: utf-8 -*-
"""
Created on Thu Feb  6 18:10:34 2020

@author: Julia
"""
#import pdb
#
#class Cal(object):
#    # pi is a class variable
#    pi = 3.142
#
#    def __init__(self, radius):
#        # self.radius is an instance variable
#        self.radius = radius
#
#    def area(self):
#        return self.pi * (self.radius ** 2)
#
#a = Cal(32)
#a.area()
## Output: 3217.408
#a.pi
## Output: 3.142
#a.pi = 43
#a.pi
## Output: 43
#
#b = Cal(44)
#b.area()
## Output: 6082.912
#b.pi
## Output: 3.142
#b.pi = 50
#b.pi
## Output: 50
#
#print(a.pi)
#pdb.set_trace()


#
#class SuperClass(object):
#    superpowers = []
#
#    def __init__(self, name):
#        self.name = name
#
#    def add_superpower(self, power):
#        self.superpowers.append(power)
#
#foo = SuperClass('foo')
#bar = SuperClass('bar')
#foo.name
## Output: 'foo'
#
#bar.name
## Output: 'bar'
#
#foo.add_superpower('fly')
#print(bar.superpowers)
## Output: ['fly']
#
#print(foo.superpowers)
## Output: ['fly']

class GetTest(object):
    def __init__(self):
        self.info = {
            'name':'Yasoob',
            'country':'Pakistan',
            'number':12345812
        }

    def __getitem__(self,i):
        return self.info[i]

foo = GetTest()

print(foo['name'])
# Output: 'Yasoob'

print(foo['number'])
# Output: 12345812