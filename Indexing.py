# Indexing - Accessing elements of a sequence using []
# Syntax = [Start: End : Step]

cc_number = "4491 0108 8923 7517 "

# The starting index number is inclusive
# while the ending indexing number is exclusive

last_digits = cc_number[15:]
print(f"Credit Card ending in : XXXX-XXXX-XXXX-{last_digits}")

# You can also reverse a string by indexing a negative number in the 'Step' field

print(f"The inverse credit card number is {cc_number[::-1]}")