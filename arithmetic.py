# basic variable assignment
newfriends = 0

# Augmented assignment operator
newfriends  += 2

print(newfriends)

# It also works with subtraction
gaming_friends = 12

gaming_friends -= 3
print(gaming_friends)

# Can also be used for multiplication, division etc.
lifelong_friends = gaming_friends + 10
lifelong_friends *= newfriends

print(lifelong_friends)

# Assuming that I have $50 dollars
money = 10
# If I spent ½ of my money, how much would I have ?
money /= 2

# Augment assignment can also be used for exponents
money **= 2
print(money)

# Modulos is essentially dividing my current 'money' by 3
# But only returning the remainder of the calculation
# This is fairly useful for determining if a number is even or odd

remainder = money % 2
print(remainder)