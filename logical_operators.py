# Logical Operators allow us to link multiple
# conditional statements together (or, and, not)

# Or =  At least one of the conditions must be True
temp = 92
rainy = True

if temp <= 63 or rainy:
    print("The outdoor event as moved to the atrium")
else:
    print("The outdoor event is still on schedule. ")

# And = Both conditions must be True
feel_like = 33
sunny_outside = True

if feel_like >= 74 and sunny_outside:
    print(f"It feels like {feel_like}, so were still cooking-out")
    print("& the sun is shining, no chance of rain ")
elif feel_like <= 50 and sunny_outside:
    print("Its a little cold out but the sun is still shining")
elif 50 <= feel_like <= 88 and sunny_outside:
    print("It feels like its going to be a great day")

# Not = This operator inverts the condition (not False, not True etc)
rainy = False
temperature = 90

if not rainy and temperature >= 88:
    print("It will be rather warm as a matter fact")
    print("I doubt it will even rain")