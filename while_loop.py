# While Loop = Execute some code WHILE a specific condition remains True

name = input("Enter your name: ")

# This if-statment checks to see if the user submitted anything into the prompt
if name == '':
    print("You didn't enter your name")

else:
    print(f"So you name is {name}? thats a unique name")

age = input("How old are you: ")

# You can use a WHILE Loop to continuously prompt the user to enter a 'Name'
# As long as the condition is True, the user will continuously get prompt
while age == '':
        print("You forgot to tell me your age.")
        age = input("How old are you: ") # If you don't re-prompt the user, you will have an infinite-loop
else:
    print(f"Oh my sister is {age} years old.")

food = input("What kind of Food do you normally eat ? (type 'q' to quit)")

while not food == 'q' or 'Q':
    print(f"So you like {food}, thats not a bad choice.")
    food = input("What other kinds of Food do you normally eat ? (type 'q' to quit)")
print("Thanks for letting me know.")

num = int(input("Enter a number between 1 - 10: "))




