# Nested Loops = A loop within another loop (outer, inner)
#                outer loop:
#                        inner loop:

rows = int(input("enter the number of rows: "))

columns = int(input("enter the number of columns: "))

symbol = input("enter a symbol to use of columns: ")


for x in range(3):
    for y in range(1, 10):
        print(y, end="-")        # 'End' can be used to format the output
    print()


for x in range(rows):            # For every (#)'rows'
    for y in range(columns):     # Their will be (#) amount of 'columns' for each row
        print(symbol, end="")
    print()                      # Start on a new-line at the end of the nested loop