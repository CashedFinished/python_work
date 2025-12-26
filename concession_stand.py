# Concession Stand Game
# A 'game' to test the use of dictionaries

menu = {"Hotdog": 3.67,
        "Water": 1.50 ,
        "Chips": 2.48 ,
        "Soda": 2.09,
        "French Fries": 4.21,
        "Chicken-Tenders": 7.33,
        "Funnel-Cake": 4.79,
        "Slushie": 2.93}

cart = []
total = 0

print("\n----------Menu----------\n")
for key , value in menu.items():
    print(f"{key} :  ${value:.2f}")
print("\n------------------------\n")

while True:
    food_wanted = input("What items would you like ?: ").title()
    if food_wanted == 'Q':
        break
    elif food_wanted in menu:
        cart.append(food_wanted)
        total += menu[food_wanted]
    else:
        print(f"'{food_wanted}' is not on the available.")
print("\n-----Receipt-----\n")
print(f"Your total is : ${total:.2f}")

