import math
# A module is a file that contains functions, classes or variables.
# As projects grow, splitting code into multiple files keeps things clean.

# Importing modules will allow you to reuse existing code
# Without having to write it again from scratch

print(math.pi)

x = 9

square_root = math.sqrt(x)
print(square_root)

# Ceiling & Floor will always round a floating-point number either up (ciel) or down (floor)

y = 19.4

highest = f"The next high for y is {math.ceil(y)},"
lowest = f"the next low for y is {math.floor(y)}."
print(f"{highest} but {lowest}")


