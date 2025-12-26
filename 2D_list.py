# Essentially a list, made up of other individual list


fruits = ['Apples', 'Oranges', 'Banana', 'Strawberries']
veggies = ['Celery', 'Cucumber', 'Cabbage', 'Asparagus']
poultry = ["Chicken", 'Steak', 'Ground-Beef', 'Turkey-Neck']

# As simple as adding my existing-list as elements in the grocery_list

grocery_list = [fruits, veggies, poultry]

# To retrieve one of the elements within the nested list, you'll need two indicies

print(grocery_list[2][1],"\n")

# You can make 2d list without having to label each list with a variable

groceries = [['Apples', 'Oranges', 'Banana', 'Strawberries'],
            ['Celery', 'Cucumber', 'Cabbage', 'Asparagus'],
            ["Chicken", 'Steak', 'Ground-Beef', 'Turkey-Neck']]

# A nested loop allows you to iterrate over every element within the 2D list

for items in groceries:
    for food in items:
        print(food, end=" | ")
    print("\n")