foods = []
prices = []
total = 0


while True:
    food = input("What sorts of foods are you shopping for? ('q' to quit) : ")
    if food.lower() == 'q':
        break
    else:
        price = input(f"How much money does {food} cost? : ")
        foods.append(food)
        prices.append(price)
print("-------YOUR CART-------\n")

for food in foods:
    print(food, end=' | ')

# Concatenation/Calculation of the overall Total
for price in prices:
    total += float(price)
    print("")
print( f"Your total is : ${total} ")
