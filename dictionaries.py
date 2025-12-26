# Dictionary = a collection of {key:value} pairs
#              ordered and changeable. No duplicates.
from distutils.core import USAGE
from string import capwords

capitals = {"USA": "Washington DC",
           "India": "New Delhi",
           "China": "Beijing",
            "Russia": "Moscow"}


if capitals.get("Houston"):
    print("That capital exist within our record")
else:
    print("That record doesn't exist")

# It requires you to use both parenthesis () & curly-brackets {} to add to an existing dictionary
capitals.update({"Germany": "Berlin"})

#The pop method can be used to remove a key:value pair
capitals.pop("China")
print(capitals.get("China"))

# Removes all items in the dictionary
# capitals.clear()

# You can return all the keys (not the values) with a single method

keys = capitals.keys()

#print(keys)


for key in capitals.keys():
    print(key)


values = capitals.values()
for value in values:
    print(value)

items = capitals.items()
for keys, values in capitals.items():
    print(f"{keys}: {values}")