# Conditional Expressions is another method of creating
# if/else statements using one line of code

num = 5
a = 10
b = 12
# Essentially, print 'Positive' if num is greater than 2. Else print 'Negative'
print('Positive' if num > 2 else 'Negative')

# Print 'Even' if the number is divisible by 2 with no remainder (Even) or else print 'Odd'
numb = 22
result = print('Even' if numb % 2 == 0 else 'Odd')

max_num = a if a > b else b
print(max_num)