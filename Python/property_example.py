# -*- coding: utf-8 -*-
"""
Created on Thu Feb  6 16:09:36 2020

https://www.programiz.com/python-programming/property
"""
#class Celsius:
#    def __init__(self, temperature = 0):
#        self.temperature = temperature
#        
#    def to_f(self):
#        return self.temperature * 1.8 +32
#
#man = Celsius()
#man.temperature = 37
#print(man.temperature)
#print(man.to_f())
#print(man.__dict__)

class Celsius:
    def __init__(self, temperature = 0):
        self._temperature = temperature

    def to_fahrenheit(self):
        return (self.temperature * 1.8) + 32

    @property
    def temperature(self):
        print("Getting value")
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if value < -273:
            raise ValueError("Temperature below -273 is not possible")
        print("Setting value")
        self._temperature = value
        
#c = Celsius(-277)
c = Celsius()
print(c.temperature)
#pdb.set_trace()