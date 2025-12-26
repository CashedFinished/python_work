import random

from import_math import highest

#print(help(random))

low = 1
high = 100

options = ('rock', 'paper', 'scissors')

cards = ['2', '3', '4', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

# This method will automatically shuffle the 'cards'-list.
# Attempting to cast this 'shuffle' variable from this will result in none.
random.shuffle(cards)

option = random.choice(options)
number = random.randint(low,high)
print(cards)