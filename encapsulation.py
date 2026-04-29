# -*- coding: utf-8 -*-
"""
Created on Mon Feb 10 19:38:48 2020

https://www.programiz.com/python-programming/object-oriented-programming
"""



class Computer:

    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("Selling Price: {}".format(self.__maxprice))

    def setMaxPrice(self, price):
        self.__maxprice = price

c = Computer()
c.sell()

# change the price
print("change __maxprice directly")
c.__maxprice = 1000
c.sell()

# using setter function
c.setMaxPrice(1000)
c.sell()




class Computer:

    def __init__(self):
        self._maxprice = 900

    def sell(self):
        print("Selling Price: {}".format(self._maxprice))

    def setMaxPrice(self, price):
        self._maxprice = price

c = Computer()
c.sell()

# change the price
print("change __maxprice directly")
c._maxprice = 1000
c.sell()

# using setter function
c.setMaxPrice(1000)
c.sell()
