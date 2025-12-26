# Format Specifiers = {value: flags} format a value based on what flags are inserted

price1 = 3500.14159
price2 = -2370.65
price3 = 1200.34


# By passing the ".2f" flag,
# I can ensure that the values is displaying only 1 decimal places
print(f"Price 1 is ${price1:.1f}")
print(f"Price 2 is ${price2:.1f}")
print(f"Price 3 is ${price3:.1f}")

# You can choose how many spaces the content will take-up
# For example :10 will ensure your content takes-up 10 spaces in total

print(f"Price 1 is ${price1:10}") # Default Alignment
print(f"Price 2 is ${price2:<10}") # Left Aligned
print(f"Price 3 is ${price3:^10}") # Center Aligned

# You can format you content to be displayed with commas for high-digit numbers
# You can use multiple formats at once, as you can see decimal point precision

print(f"Price 1 is ${price1:,.2f}")
print(f"Price 2 is ${price2:,.2f}")
print(f"Price 3 is ${price3:,.2f}")