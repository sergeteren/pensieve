# -*- coding: utf-8 -*-
"""
Created on Fri Feb  7 20:10:26 2020

@author: Julia
"""

#class Car:
#    accel = 3.0
#    mpg = 25
#
#my_car = Car()
#yr_car = Car()
#my_car.accel = 5.0
#    
#print('my_car.accel = ', my_car.accel)
#print('yr_car.accel = ', yr_car.accel)
#print('my_car.mpg = ', my_car.mpg)
#print('yr_car.mpg = ', yr_car.mpg)
#
#class Dog:
#    def __init__(self, name, breed, age):
#        self.name=name
#        self.breed=breed
#        self.age=age
#        self._undies = 20
#        
#top_dog=Dog('Peggie', 'rotv', 10)
#print(top_dog._undies)



class Mammal:
    def __init__(self, name, size):
        self.name=name
        self.size=size
        
    def speak(self):
        print('my name is ', self.name)
        
    def call_out(self):
        self.speak()
        self.speak()
        self.speak()
        
class Dog(Mammal):
    def __init__(self, name, size, breed):
        super().__init__(name, size)
        self.breed=breed
    def speak(self):
        print('woff')
        
        
mam = Mammal('human', 'medium')
print(mam.call_out())

dog = Dog('sharik', 'medium','pitbull')
print(dog.call_out())
print(dog.breed)
dog.breed='breed'
print(dog.breed)