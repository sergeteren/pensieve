# -*- coding: utf-8 -*-
"""
Created on Mon Feb 10 19:42:52 2020
https://www.programiz.com/python-programming/object-oriented-programming

"""

class Parrot:
    h = 10

    def fly(self):
        print("Parrot can fly")
    
    def swim(self):
        print("Parrot can't swim")

class Penguin:

    def fly(self):
        print("Penguin can't fly")
    
    def swim(self):
        print("Penguin can swim")

# common interface
def flying_test(bird):
    bird.fly()

#instantiate objects
blu = Parrot()
peggy = Penguin()

# passing the object
flying_test(blu)
flying_test(peggy)

print(blu.h)
del blu.h
print(blu.h)
flying_test(blu)