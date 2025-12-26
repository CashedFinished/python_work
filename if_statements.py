# An IF statement will execute code only if A condition is true
# ELSE it can execute some other

age = int(input("What is your age ? : "))

# This IF statement will verify if the user is 18 or over


# ELIF can be also used to test if a 2nd condition is met
# Only if the first condition isn't met

if age >= 18:
    print("Perfect !")
elif age < 18:
    print("So im talking to a child, please leave.")
if age >= 21:
    print("Drinks are $2 before 12am")
elif age <= 20 and age >= 18 :
    print("But we have to put an 'X' on your hand, so the bar staff knows.")

else:
    print("Please leave...")

name = input("What is your name: ")

if name == '':
    print('You have not told me your name:')
elif age <= 18 and name != '':
    print(f"Ok now {name}, its time to head on home. ")
else:
    print(f"Welcome {name},  We're glad to have you !.")