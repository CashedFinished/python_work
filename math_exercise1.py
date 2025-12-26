import math

# Where going to prompt the user to provide us with a radius of a circle
radius_circum = float(input("What is the radius of the circle in question? : "))

# Circumference is calculated by multiplying 2 * 'pi' * 'radius'
# We can then use the 'round' function to round the circumference to a given decimal place
circumference_calc  =  2 * math.pi * radius_circum
print(f"The circumference is : {round(circumference_calc, 2 )}cm ")
# The calculation for area = 'pi' * 'radius²'
radius  = float(input("What is the radius of the circle: "))
area = math.pi * (pow(radius, 2))
print(f"The area of the circle is {round(area,2)}cm² ")


