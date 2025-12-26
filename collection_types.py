# Collection = These are data-structures used to store multiple items together
# List = [] ordered & changeable. Duplicates OK
# Set = {} unordered & immutable, but Add/Remove OK. No duplicates
# Tuple = () ordered & unchangeable. Duplicates OK. FASTER
from asyncio.base_events import MAXIMUM_SELECT_TIMEOUT

fruits = ['apple', 'banana', 'coconut', 'orange'] # Each value within a collection is known as an 'element'

# You can view the attributes of a collection/ functions etc.
# By using the dir() function
#print(dir(fruits))

# print('apple' in fruits) # The 'in' operator will return a boolean (TRUE or FALSE)

#fruits[0] = ('grapes')
#for i in fruits:
#   print(i,end=' | ')

fruits.append("pineapple")

new_fruits = fruits.pop(3) # A cut & paste method of removing an item
print(fruits)              # You can re-assign the popped-item to another variable

fruits.append('ORANGE') # One method of adding to the end of a list
print(fruits)

fruits.remove("pineapple")
print(fruits)

fruits.insert(4,'Kiwi') # Another method of adding to a list, but more specific
print(fruits)

a_set = {'pepsi', 'gatorade', 'crush', 'coke'} # When printing a set of items, they will not be randomized
print(a_set)

a_set.add('sprite')
print(MAXIMUM_SELECT_TIMEOUT)
print('mountain-dew' in a_set)
a_set.remove('crush')


