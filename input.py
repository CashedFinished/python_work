# input() = A Function that prompts the user to enter data.
#           Returns the entered data as a string.

user_name = input('What is your name ?: ')
# You can automatically convert user input from a string
#           into an integer by typecasting it.
age = int(input("How old are you ?: "))


if user_name:
    print(f"Oh, hello Mr. {user_name} !")
else:
    print("Your still haven't told me your name.")
