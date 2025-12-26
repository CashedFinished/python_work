# Python has built-in functions for several math equations

x = 3.14
y = -4
z = 5

# A function to round floats to the nearest whole number.
result = f"If x is = 3.14, then the nearest whole number is >> {round(x)} <<."

print(result)

# It's also a function for measuring absolute values
# Meaning the distance a number is from 0, on the number-line.
abs_value = f"If y = -4 then the absolute value of y is >> {abs(y)} <<. "
print(abs_value)

# A function for calculating base numbers x exponents
# The first argument is the base, the second is the exponent.
exponents = f"5³ is = {pow(5,3)}."
print(exponents)

# A function to determine the largest number of given range of variables/integers.
max_value = f"{max(x,y,z)}"
print(max_value)

# Also a function to determine the smallest number of given range of variables/integers.
min_value = f"{min(x,y,z)}"
print(min_value)
