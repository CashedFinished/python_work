import math

a = float(input("What is the dimensions of side A: "))
b = float(input("What is the dimensions of side B: "))

c = math.sqrt(pow(a, 2) + pow(b, 2))

print(f"Side C is = {round(c, 2)}")