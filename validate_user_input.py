# Validating user input using string methods

user_name = input("Enter your username: ")


if len(user_name) <= 2:
    print(f"Your username must be at least 3 characters")
elif len(user_name) >= 3 and user_name.isalpha() and user_name.find(' ') == -1:
    print(f"Welcome Agent {user_name} !")
else:
    print("All conditions were not met")

